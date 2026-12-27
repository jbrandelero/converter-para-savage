#!/usr/bin/env python3
"""Mede se um combate de grupo e rapido e furioso (Monte Carlo, com Benes, Absorcao e Agrupar).
  python3 encontro.py encontro.json [-n 1500]
  python3 encontro.py --exemplo          imprime um encontro de referencia (4 Novatos, 8 Extras e 1 lider)
Formato: {"nome":"...","herois":[{...}],"rivais":[{...}]}. Cada combatente:
  n nome | qtd quantos | wc 1 Carta Selvagem, 0 Extra | lut dado de ataque | mod bonus no ataque | dist 1 se ataca a distancia (Dificuldade 4)
  ap Aparar | dano "d8+d8" ou "2d6+1" | pa | res Resistencia TOTAL | arm Armadura incluida | vig dado de Vigor | esp dado de Espirito
  fer Ferimentos que aguenta (padrao 3 para Carta Selvagem, 0 para Extra; Resiliente 1) | atq ataques por turno | benes | extra rolagens a mais por turno que a regra nova cobra
  selvagem 1 se usa Ataque Selvagem sempre (+2 para acertar e no dano, e quem o ataca corpo a corpo ou a distancia ganha +2)
Os avisos comparam com um encontro do livro basico, simulado junto. A simulacao nao usa tatica, entao dura mais que na mesa:
a referencia da perto de 9 rodadas aqui. Olhe a proporcao, e nao o numero de rodadas.
Nao cobre: posicao, cobertura, poderes de controle, Desafios, Vantagens com gatilho. Serve para comparar, nao para prever."""
import argparse,json,random,re,sys
from statistics import median
R=random.random
EX={"nome":"Referencia: 4 Novatos x 8 Extras + lider","herois":[{"n":"Heroi","qtd":4,"wc":1,"lut":8,"ap":6,"dano":"d8+d8","res":7,"arm":2,"vig":6,"esp":6,"benes":3}],
"rivais":[{"n":"Capanga","qtd":8,"wc":0,"lut":6,"ap":5,"dano":"d6+d6","res":6,"arm":1,"vig":6,"esp":6},{"n":"Lider","qtd":1,"wc":1,"lut":10,"ap":7,"dano":"d8+d8","res":8,"arm":2,"vig":8,"esp":8,"benes":3}]}
PAD=dict(qtd=1,wc=0,lut=6,mod=0,dist=0,ap=5,dano="2d6",pa=0,res=5,arm=0,vig=6,esp=6,atq=1,benes=0,extra=0,selvagem=0)
def as_(d):
    t=0
    while 1:
        x=int(R()*d)+1;t+=x
        if x<d:return t
def rola(d,wc):return max(as_(d),as_(6)) if wc else as_(d)
def le(s):
    p=[(-1 if g=='-' else 1,int(n or 1),int(d)) if d else (-1 if g=='-' else 1,int(k),0) for g,n,d,k in re.findall(r'([+-]?)(?:(\d*)d(\d+)|(\d+))',s.replace(' ',''))]
    if not p:sys.exit(f'dano ilegivel: {s}')
    return p
def dano(p,amp):return sum(g*(sum(as_(d) for _ in range(n)) if d else n) for g,n,d in p)+(as_(6) if amp else 0)
def monta(L,lado):
    o=[]
    for c in L:
        x={**PAD,**c}
        ruim=set(c)-set(PAD)-{'n','fer'}
        if ruim:sys.exit(f"campo desconhecido em {c.get('n')}: {', '.join(sorted(ruim))}")
        x['fer']=c.get('fer',3 if x['wc'] else 0);x['p']=le(x['dano']);x['lado']=lado
        o+=[{**x,'w':0,'ab':0,'b':x['benes'],'fora':0} for _ in range(x['qtd'])]
    return o
def luta(H,V,teto=30):
    T=[dict(x) for x in H+V];rol=0
    vivos=[len(H),len(V)]
    for r in range(1,teto+1):
        random.shuffle(T)
        for a in T:
            if a['fora']:continue
            pen=min(a['w'],3) if a['wc'] else 0
            rol+=a['extra']
            if a['ab']:
                rol+=1
                if rola(a['esp'],a['wc'])-pen>=4:a['ab']=0
                elif a['b']>1:a['b']-=1;a['ab']=0
                else:continue
            for _ in range(a['atq']):
                al=[d for d in T if d['lado']!=a['lado'] and not d['fora']]
                if not al:break
                d=max(al,key=lambda x:(x['ab']*2+R()*2.5))
                ag=0 if a['dist'] else min(4,max(0,round(vivos[a['lado']]/vivos[d['lado']])-1))
                x=rola(a['lut'],a['wc'])+a['mod']+ag+2*a['selvagem']+2*d['selvagem']-pen-(4 if a['dist'] else d['ap']);rol+=1
                if x<0:continue
                m=dano(a['p'],x>=4)+2*a['selvagem']-(d['res']-min(d['arm'],a['pa']));rol+=1
                if m<0:continue
                w=m//4
                if w==0 and d['ab']:w=1
                if w and d['wc'] and d['b']>0:
                    d['b']-=1;rol+=1;s=rola(d['vig'],1)-min(d['w'],3);k=(1+(s-4)//4) if s>=4 else 0
                    if k>=w:d['ab']=0;continue
                    w-=k
                d['ab']=1;d['w']+=w
                if d['w']>d['fer']:d['fora']=1;vivos[d['lado']]-=1
            if not vivos[0] or not vivos[1]:return r,rol,vivos[0]>0,len(H)-vivos[0]
    return teto,rol,None,len(H)-vivos[0]
def mede(E,n):
    H,V=monta(E['herois'],0),monta(E['rivais'],1);S=[luta(H,V) for _ in range(n)]
    r=sorted(s[0] for s in S);return dict(med=median(r),p90=r[int(.9*n)],rr=sum(s[1]/s[0] for s in S)/n/(len(H)+len(V)),tot=sum(s[1] for s in S)/n,vit=sum(s[2] is True for s in S)/n,fora=sum(s[3] for s in S)/n,emp=sum(s[2] is None for s in S)/n)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('arquivo',nargs='?');p.add_argument('-n',type=int,default=1500);p.add_argument('--exemplo',action='store_true');A=p.parse_args()
    if A.exemplo:print(json.dumps(EX,ensure_ascii=False,indent=1));sys.exit()
    if not A.arquivo:p.error('informe o arquivo ou use --exemplo')
    D=json.load(open(A.arquivo));ref=mede(EX,A.n);ruim=0
    print(f"{'':44}rodadas  p90  rolagens  vitoria  herois fora")
    for nome,m in [('(livro basico) '+EX['nome'],ref)]+[(E.get('nome','?'),mede(E,A.n)) for E in (D if isinstance(D,list) else [D])]:
        print(f"{nome[:43]:44}{m['med']:>5}{m['p90']:>7}{m['tot']:>9.0f}{m['vit']:>9.0%}{m['fora']:>11.1f}")
        if m is ref:continue
        av=[]
        q=lambda c:m[c]/ref[c]
        if q('med')>1.35:av.append(f"LENTO: {q('med'):.1f}x as rodadas da referencia; baixe Resistencia/Armadura ou suba dano")
        if q('p90')>1.4:av.append(f"ARRASTA: os piores casos duram {q('p90'):.1f}x a referencia")
        if q('tot')>1.5:av.append(f"PESADO: {q('tot'):.1f}x as rolagens da referencia; corte rolagem da regra nova ou reduza o numero de rivais")
        if m['med']<3:av.append('CURTO: acaba antes de todos agirem; suba Resistencia ou de Resiliente a alguns')
        if m['emp']>.02:av.append(f"TRAVA: {m['emp']:.0%} nao acabam em 30 rodadas")
        for x in av:print('   !',x)
        ruim|=bool(av)
    sys.exit(ruim)
