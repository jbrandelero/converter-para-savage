#!/usr/bin/env python3
"""Simula ataques e duelos de Savage Worlds (Monte Carlo).
  python3 simular.py dano "2d8+2" --pa 2 --res 9 --arm 2          -> chance de Abalado e Ferimentos por acerto
  python3 simular.py duelo '{"n":"Duelista","lut":10,"dano":"d6+d8+4","pa":12,"ap":7,"res":7,"arm":0,"fer":3,"wc":1}' '{"n":"Guarda",...}'
Campos do duelo: lut dado de ataque; mod bonus; ap Aparar do proprio; res Resistencia total; arm Armadura incluida; fer Ferimentos; wc Carta Selvagem; atq ataques por turno; esp dado para sair de Abalado.
Alvo tipico: 3 a 5 acertos para derrubar um igual; mais de 65% de vitoria entre iguais pede ajuste."""
import argparse,json,random,re
R=random.random
def as_(d):
    t=0
    while 1:
        x=int(R()*d)+1;t+=x
        if x<d: return t
def rola(d,wc): return max(as_(d),as_(6)) if wc else as_(d)
def dano(s,amp=0):
    t=0
    for g,n,d,k in re.findall(r'([+-]?)(?:(\d*)d(\d+)|(\d+))',s.replace(' ','')):
        v=sum(as_(int(d)) for _ in range(int(n or 1))) if d else int(k);t+=-v if g=='-' else v
    return t+(as_(6) if amp else 0)
def fer(dn,pa,res,arm): m=dn-(res-min(arm,pa));return -1 if m<0 else m//4
def duelo(A,B,n=6000):
    v=[0,0];rod=0
    for _ in range(n):
        S=[{**{'mod':0,'ap':5,'arm':0,'pa':0,'fer':3,'wc':1,'atq':1,'esp':6},**x,'w':0,'ab':0} for x in(A,B)];o=[0,1]
        for r in range(1,40):
            random.shuffle(o);fim=0
            for i in o:
                a,d=S[i],S[1-i];p=min(a['w'],3) if a['wc'] else 0
                if a['ab']:
                    x=rola(a['esp'],a['wc'])-p;a['ab']=x<4
                    if x<4: continue
                for _ in range(a['atq']):
                    x=rola(a['lut'],a['wc'])+a['mod']-p-d['ap']
                    if x<0: continue
                    w=fer(dano(a['dano'],x>=4),a['pa'],d['res'],d['arm'])
                    if w<0: continue
                    if w==0 and d['ab']: w=1
                    d['w']+=w;d['ab']=1
                    if d['w']>(d['fer'] if d['wc'] else 0): v[i]+=1;rod+=r;fim=1;break
                if fim: break
            if fim: break
    t=max(1,sum(v));print(f"{A['n']} vence {v[0]/n:.0%} | {B['n']} vence {v[1]/n:.0%} | {rod/t:.1f} rodadas em media")
p=argparse.ArgumentParser();s=p.add_subparsers(dest='m',required=True);d=s.add_parser('dano');d.add_argument('d');d.add_argument('--pa',type=int,default=0);d.add_argument('--res',type=int,required=True);d.add_argument('--arm',type=int,default=0)
u=s.add_parser('duelo');u.add_argument('a');u.add_argument('b');X=p.parse_args()
if X.m=='dano':
    for amp in(0,1):
        w=[fer(dano(X.d,amp),X.pa,X.res,X.arm) for _ in range(40000)];print('com ampliacao' if amp else 'acerto simples','| nada',f'{sum(x<0 for x in w)/4e4:.0%}','| Abalado',f'{sum(x==0 for x in w)/4e4:.0%}','| 1+',f'{sum(x>0 for x in w)/4e4:.0%}','| 2+',f'{sum(x>1 for x in w)/4e4:.0%}')
else: duelo(json.loads(X.a),json.loads(X.b))
