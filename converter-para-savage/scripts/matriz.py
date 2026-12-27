#!/usr/bin/env python3
"""Matriz de cobertura da migracao: cada item da fonte precisa de um destino.
  python3 matriz.py nova inventario.csv matriz.csv        (inventario: tipo,id,nome,fonte)
  python3 matriz.py marcar matriz.csv tipo id estado chave_destino [nota]
  python3 matriz.py conferir matriz.csv livro.json [...]
Estados: pendente, convertido, fundido (virou parte de outra entrada), coberto (o livro basico ja resolve), descartado (exige nota)."""
import csv,json,sys
from collections import Counter
C=['tipo','id','nome','fonte','estado','destino','nota'];EST={'pendente','convertido','fundido','coberto','descartado'}
le=lambda f:list(csv.DictReader(open(f,encoding='utf-8-sig')))
def grava(f,R):
    with open(f,'w',newline='',encoding='utf-8-sig') as h: w=csv.DictWriter(h,C);w.writeheader();w.writerows(R)
m=sys.argv[1] if len(sys.argv)>1 else ''
if m=='nova':
    R=[{**{c:'' for c in C},**{k:v for k,v in r.items() if k in C},'estado':'pendente'} for r in le(sys.argv[2])];u=Counter((r['tipo'],r['id']) for r in R)
    d=[k for k,n in u.items() if n>1];grava(sys.argv[3],R);print(len(R),'itens;','repetidos:',d[:10] if d else 'nenhum',dict(Counter(r['tipo'] for r in R)))
elif m=='marcar':
    f,t,i,e,k=sys.argv[2:7];assert e in EST,EST;R=le(f);n=0
    for r in R:
        if (r['tipo'],r['id'])==(t,i): r.update(estado=e,destino=k,nota=' '.join(sys.argv[7:]) or r['nota']);n+=1
    assert n,'item nao achado';grava(f,R)
elif m=='conferir':
    K={e['key'] for f in sys.argv[3:] for e in json.load(open(f))['entries']};R=le(sys.argv[2]);er=[]
    for r in R:
        if r['estado'] not in EST: er.append(('estado',r['tipo'],r['id'],r['estado']))
        if r['estado']=='pendente': er.append(('pendente',r['tipo'],r['id']))
        if r['estado'] in('convertido','fundido') and r['destino'] not in K: er.append(('destino inexistente',r['id'],r['destino']))
        if r['estado']=='descartado' and not r['nota']: er.append(('descartado sem nota',r['id']))
    print(dict(Counter(r['estado'] for r in R)));[print(*x) for x in er[:30]];print('FALHAS',len(er));sys.exit(bool(er))
else: print(__doc__)
