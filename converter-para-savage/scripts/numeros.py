#!/usr/bin/env python3
"""Le o swade-core.json da pessoa e escreve as tabelas de numeros que o conversor usa como regua.
  python3 numeros.py swade-core.json [-o numeros-do-core.md]
O resultado sai do livro da pessoa: fica na pasta do projeto dela, e nunca e distribuido com a skill."""
import argparse,json,re
from collections import defaultdict
p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('core');p.add_argument('-o',default='numeros-do-core.md');A=p.parse_args()
E=json.load(open(A.core,encoding='utf-8'))['entries'];pt=lambda v:(v.get('pt-BR') or next(iter(v.values()),'')) if isinstance(v,dict) else str(v if v is not None else '')
F=lambda e:e.get('fields') or {};out=['# Numeros do livro basico','','Uso particular. Gerado do livro da pessoa por `numeros.py`. Encaixe o item novo ao lado do equivalente.']
def tab(tit,cab,L):
    if L:out.extend(['',f'## {tit}','','| '+' | '.join(cab)+' |','|'+'---|'*len(cab)]+['| '+' | '.join(str(c).replace('|','/').replace('\n',' ') for c in l)+' |' for l in L])
def custo(s):
    m=re.match(r'[\d.,]+',s);return float(m[0].replace('.','').replace(',','.'))*(1000 if 'K' in s else 1e6 if 'M' in s else 1) if m and re.search(r'\d',m[0]) else 0
G=defaultdict(list)
for e in E:G[e['type'],e.get('category')].append(e)
C=[('damage','Dano'),('ap','PA'),('range','Alcance'),('rof','CdT'),('shots','Tiros'),('minStr','For Min'),('cost','Custo')]
for (t,c),L in G.items():
    L=sorted(L,key=lambda e:custo(pt(F(e).get('cost'))))
    if t=='weapon':tab(f'Armas: {c}',['Nome']+[n for _,n in C],[[pt(e['name'])]+[pt(F(e).get(k)) for k,_ in C] for e in L])
    if t=='armor':
        K=[('armor','Armadura'),('parry','Aparar'),('cover','Cobertura'),('minStr','For Min'),('cost','Custo')];tab(f'Protecao: {c}',['Nome']+[n for _,n in K],[[pt(e['name'])]+[pt(F(e).get(k)) for k,_ in K] for e in L])
    if t=='gear' and any('handling' in F(e) for e in L):
        K=[('size','Tamanho'),('handling','Manobra'),('topSpeed','Velocidade'),('toughness','Resistencia'),('crew','Tripulacao'),('cost','Custo')];tab(f'Veiculos: {c}',['Nome']+[n for _,n in K],[[pt(e['name'])]+[pt(F(e).get(k)) for k,_ in K] for e in L])
R=[]
for e in G['rule','ancestry-ability']:
    m=re.match(r'Valor ([^.]+)\.',pt(e.get('description')));R.append([pt(e['name']),m[1] if m else 'veja a entrada'])
tab('Tracos raciais e valor',['Traco','Valor'],R)
R=[]
for e in G['edge','arcane-background']:
    d=pt(e.get('description'));g=lambda r:(re.search(r+r': ([^.]+)\.',d) or ['','?'])[1];R.append([pt(e['name']),g('PERÍCIA ARCANA'),g('PODERES INICIAIS'),g('PONTOS DE PODER')])
tab('Antecedentes Arcanos',['Nome','Pericia','Poderes','PP'],R)
o=['novice','seasoned','veteran','heroic','legendary'];tab('Poderes',['Poder','Chave','Estagio','PP','Distancia','Duracao'],[[pt(e['name']),e['key'],e.get('rank'),pt(F(e).get('pp')),pt(F(e).get('range')),pt(F(e).get('duration'))] for e in sorted(G['power',None],key=lambda e:(o.index(e['rank']) if e.get('rank') in o else 9,pt(e['name'])))])
K=[('parry','Aparar'),('toughness','Resistencia'),('pace','Movimentacao')];tab('Bestiario',['Criatura','Carta Selvagem']+[n for _,n in K],[[pt(e['name']),'sim' if F(e).get('wildCard') else '']+[pt(F(e).get(k)) for k,_ in K] for e in E if e['type']=='bestiary'])
open(A.o,'w',encoding='utf-8').write('\n'.join(out)+'\n');print(f'{A.o}: {sum(l.startswith("## ") for l in out)} tabelas, {len(out)} linhas')
