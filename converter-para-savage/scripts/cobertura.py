#!/usr/bin/env python3
"""Confere se o cenario tem TODAS as listas do SWADE e se cada lista esta jogavel.
  python3 cobertura.py livro.json [...] [--core swade-core.json] [--dispensas dispensas.json] [--soma-raca 2]
dispensas.json: {"weapon/firearm":"mundo sem polvora: ver Besta e Funda"}   chave = tipo/categoria (ou so o tipo) e o motivo.
FALTA = lista vazia e sem motivo. ERRO = entrada que a mesa nao consegue usar. AVISO = olhe e decida."""
import argparse,json,re,sys
from collections import Counter,defaultdict
p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('livros',nargs='+');p.add_argument('--core');p.add_argument('--dispensas');p.add_argument('--soma-raca',type=float,default=2);A=p.parse_args()
# (tipo, categoria, minimo para um cenario completo)
LISTAS=[('ancestry',None,4),('hindrance',None,6),('edge','background',4),('edge','arcane-background',1),('edge','combat',5),('edge','leadership',1),('edge','power',3),('edge','professional',5),('edge','social',2),('edge','weird',2),('edge','legendary',2),
('power',None,12),('weapon','melee',8),('weapon','ranged',4),('weapon','firearm',6),('weapon','special',4),('armor',None,5),('armor','shield',2),
('gear','adventuring',12),('gear','clothing',2),('gear','food',2),('gear','ammunition',2),('gear','electronics',2),('gear','surveillance',2),('gear','firearm-accessories',2),('gear','defense',1),('gear','animals-and-tack',2),('gear','ground',4),('gear','air',2),('gear','watercraft',2),
('bestiary',None,20),('rule','setting',3),('rule','gm',3),('rule','character-creation',1)]
E=[e for f in A.livros for e in json.load(open(f))['entries']];D=json.load(open(A.dispensas)) if A.dispensas else {}
K={}
if A.core:K={e['key']:e for e in json.load(open(A.core))['entries']}
pt=lambda v:v.get('pt-BR') or next(iter(v.values()),'') if isinstance(v,dict) else (v or '')
C=Counter((e['type'],e.get('category')) for e in E);T=Counter(e['type'] for e in E);falta=[];av=[];er=[]
print(f"{'lista':32}{'tem':>5}{'meta':>6}")
for t,c,m in LISTAS:
    n=C[t,c] if c else T[t];nome=f'{t}/{c}' if c else t;mot=D.get(nome) or D.get(t);print(f'{nome:32}{n:>5}{m:>6}  '+('ok' if n>=m else f'dispensada: {mot}' if mot else 'FALTA' if not n else 'abaixo da meta'))
    if not n and not mot:falta.append(nome)
    elif n<m and not mot:av.append(f'{nome}: {n} de {m}; complete ou registre o motivo')
OB={'weapon':['damage','cost'],'armor':['cost'],'power':['pp','range','duration'],'bestiary':['wildCard','attributes','skills','pace','parry','toughness','specialAbilities'],'ancestry':['traits']}
die=lambda s,n:(lambda m:int(m[1]) if m else 0)(re.search(re.escape(n)+r'\s*d(\d+)',s))
def media(s):
    if re.search('For',s):return None
    return sum((-1 if g=='-' else 1)*(int(n or 1)*(int(d)+1)/2*1.15 if d else int(k)) for g,n,d,k in re.findall(r'([+-]?)(?:(\d*)d(\d+)|(\d+))',s.replace(' ','')))
nomes=defaultdict(list)
for e in E:
    k,t,f=e['key'],e['type'],e.get('fields') or {};nomes[t,e.get('category'),pt(e['name']).lower()].append(k)
    for c in OB.get(t,[]) if e.get('category')!='modifier' else []:
        if f.get(c) in(None,'',[]):er.append(f'{k}: sem fields.{c}')
    if t=="gear" and e.get('category') in('ground','air','watercraft'):
        for c in('size','handling','topSpeed','toughness','crew'):
            if f.get(c) in(None,''):er.append(f'{k}: veiculo sem fields.{c}')
    if t in('edge','hindrance','power','ancestry','rule') and len(pt(e.get('description')))<40:er.append(f'{k}: descricao vazia ou curta demais para usar')
    if t=='edge':
        if not e.get('rank'):er.append(f'{k}: Vantagem sem rank')
        if not pt(e.get('requirements')):er.append(f'{k}: Vantagem sem requirements')
    if t=='power' and e.get('category')!='modifier':
        if not f.get('base'):av.append(f'{k}: poder sem fields.base (qual poder do livro basico?)')
        elif K and f['base'] not in K:er.append(f"{k}: base inexistente {f['base']}")
    if t=='ancestry' and f.get('traits'):
        s=sum(x.get('value') or 0 for x in f['traits'])
        if s!=A.soma_raca:er.append(f'{k}: tracos somam {s:+g}, esperado {A.soma_raca:+g}')
        if len(f['traits'])>6:av.append(f"{k}: {len(f['traits'])} tracos; enxugue para os marcantes")
        neg=sum(1 for x in f['traits'] if (x.get('value') or 0)<0)
        if neg>2:av.append(f'{k}: {neg} penalidades empilhadas')
    if t=='bestiary':
        s=pt(f.get('skills'))+' ';a=pt(f.get('attributes'));L,V=die(s,'Lutar'),die(a,'Vigor');ap=re.match(r'\s*(\d+)',str(f.get('parry','')));re_=re.match(r'\s*(\d+)(?:\s*\((\d+)\))?',str(f.get('toughness','')))
        if ap and L and abs(int(ap[1])-(2+L//2))>3:av.append(f'{k}: Aparar {ap[1]} longe de {2+L//2} (Lutar d{L})')
        if ap and not L and int(ap[1])!=2:av.append(f'{k}: Aparar {ap[1]} sem a pericia Lutar (seria 2)')
        if re_ and V:
            tm=re.search(r'Tamanho ([+-]?\d+)',pt(f.get('specialAbilities')));b=2+V//2+(int(tm[1]) if tm else 0)+int(re_[2] or 0)+(2 if re.search('Morto-Vivo',pt(f.get('specialAbilities'))) else 0)
            if abs(int(re_[1])-b)>1:av.append(f'{k}: Resistencia {re_[1]}, a conta da {b} (Vigor, Tamanho, Armadura)')
        if not f.get('wildCard') and re_ and int(re_[1])-int(re_[2] or 0)>=12 and not re.search(r'Tamanho \+?([4-9]|1\d)',pt(f.get('specialAbilities'))):av.append(f'{k}: Extra com Resistencia {re_[1]} trava o combate')
    if t=='weapon':
        m=media(pt(f.get('damage')) if isinstance(f.get('damage'),dict) else str(f.get('damage','')))
        if m and m>16 and e.get('category')!='special':av.append(f"{k}: dano medio {m:.0f}, acima de toda arma pessoal do livro basico")
        if e.get('category')!='special' and not f.get('minStr'):av.append(f'{k}: arma sem Forca Minima')
b=[e for e in E if e['type']=='bestiary']
if b:
    x=sum(1 for e in b if (e.get('fields') or {}).get('wildCard'))
    if x/len(b)>.5:av.append(f'bestiario: {x} de {len(b)} sao Cartas Selvagens; combate rapido pede maioria de Extras')
r=Counter(e.get('rank') for e in E if e['type']=='edge')
if sum(r.values())>=20:
    if r['novice']/sum(r.values())<.3:av.append('Vantagens: menos de 30% sao de Novato; o jogador comeca sem opcao')
    for q in('seasoned','veteran','heroic'):
        if not r[q]:av.append(f'Vantagens: nenhuma de estagio {q}')
for (t,c,n),l in nomes.items():
    if len(l)>1:av.append(f'{t}: "{n}" repetido em {", ".join(l)}')
for f in A.livros:
    d=json.load(open(f));s=(d.get('publisher') or '').lower()
    if 'uso particular' not in s:er.append(f"{d.get('id')}: publisher precisa dizer \"Uso particular. Nao distribuir.\"")
for n,l in(('FALTA',falta),('ERRO',er),('AVISO',av)):
    for x in l[:40]:print(n,x)
    if len(l)>40:print(n,f'... e mais {len(l)-40}')
print(f'{len(E)} entradas | FALTAS {len(falta)} | ERROS {len(er)} | AVISOS {len(av)}');sys.exit(bool(falta or er))
