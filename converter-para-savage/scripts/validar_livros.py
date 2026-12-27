#!/usr/bin/env python3
"""Valida livros JSON do SavageTools.
Uso: python3 validar_livros.py --core swade-core.json --esquema book.schema.json livro1.json [livro2.json ...]
Confere: esquema do app, vocabulario fechado (type/category), chaves e ids repetidos, valores vazios, referencias quebradas,
dependencias em `requires`, estagio impossivel, ciclos de requisito. Sai com codigo 1 se houver ERRO."""
import argparse,json,re,sys
from collections import defaultdict,Counter
a=argparse.ArgumentParser();a.add_argument('--core',required=True);a.add_argument('--esquema');a.add_argument('livros',nargs='+');A=a.parse_args()
core=json.load(open(A.core));voc=defaultdict(set)
for e in core['entries']: voc[e['type']].add(e.get('category'))
K={e['key']:(core.get('id','swade-core'),e) for e in core['entries']};ids={e.get('id') for e in core['entries']};err=[];av=[];L=[]
val=None
if A.esquema:
    try:
        import jsonschema;val=jsonschema.Draft7Validator(json.load(open(A.esquema)))
    except ImportError: av.append('jsonschema nao instalado: esquema do app nao conferido')
for f in A.livros:
    d=json.load(open(f));L.append(d);lid=d.get('id') or f;loc=set()
    if val:
        for m,n in Counter(re.sub(r'\d+','N','/'.join(map(str,x.absolute_path)))+' '+x.message[:110] for x in val.iter_errors(d)).most_common(6): err.append(f'{lid}: esquema {m} (x{n})')
    for e in d['entries']:
        k=e.get('key')
        if not k: err.append(f"{lid}: entrada sem key: {e.get('name')}");continue
        if k in K: err.append(f'{lid}: chave repetida {k} (ja em {K[k][0]})')
        if e.get('id') in loc: err.append(f"{lid}: id repetido {e['id']}")
        loc.add(e.get('id'));K[k]=(lid,e)
        if e['type'] not in voc: err.append(f'{k}: tipo fora do vocabulario: {e["type"]}')
        elif e.get('category') not in voc[e['type']]: err.append(f'{k}: categoria fora do vocabulario: {e.get("category")} (use tags)')
        def nul(v,p):
            if v is None or v=='': err.append(f'{k}: vazio em {p}')
            elif isinstance(v,dict): [nul(x,f'{p}.{y}') for y,x in v.items()]
        nul(e,'')
REQ={d['id']:set(d.get('requires',[])) for d in L if d.get('id')}
def deps(b,s=()): return {b}|{y for x in REQ.get(b,()) if x not in s for y in deps(x,s+(b,))}
RK=['novice','seasoned','veteran','heroic','legendary'];chave=re.compile(r'^[a-z][a-z-]*:[a-z0-9][a-z0-9-]*$')
def refs(v):
    if isinstance(v,str): return [v] if chave.match(v) else []
    if isinstance(v,dict): return [y for x in v.values() for y in refs(x)]
    if isinstance(v,list): return [y for x in v for y in refs(x)]
    return []
pref={k.split(':')[0] for k in K};dep={}
for d in L:
    b=d.get('id');ok=deps(b)
    for e in d['entries']:
        for r in set(refs(e.get('fields',{}))):
            if r.split(':')[0] not in pref: continue
            if r not in K: err.append(f"{e['key']}: referencia inexistente {r}")
            elif K[r][0] not in ok: err.append(f"{e['key']}: usa {r}, de {K[r][0]}, que nao esta em requires de {b}")
        rk=e.get('rank')
        if e['type']=='edge' and rk in RK:
            for r in (e.get('fields') or {}).get('req',[]):
                c=[RK.index(K[x][1]['rank']) for x in r.get('edge',[]) if x in K and K[x][1].get('rank') in RK]
                if c and min(c)>RK.index(rk): err.append(f"{e['key']}: {rk}, mas exige Vantagem de estagio maior")
                if len(r.get('edge',[]))==1: dep.setdefault(e['key'],[]).append(r['edge'][0])
def ciclo(k,s):
    if k in s: err.append(f'ciclo de requisito: {" > ".join(s+(k,))}');return
    for x in dep.get(k,()): ciclo(x,s+(k,))
for k in dep: ciclo(k,())
for x in av: print('AVISO',x)
for x in err[:80]: print('ERRO',x)
print(f'{len(L)} livros, {sum(len(d["entries"]) for d in L)} entradas, ERROS {len(err)}');sys.exit(bool(err))
