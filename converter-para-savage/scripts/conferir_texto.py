#!/usr/bin/env python3
"""Acha texto fora do padrao nos livros. Uso: python3 conferir_texto.py livro.json [...]   (so aponta; quem decide e o revisor)"""
import json,re,sys
from collections import defaultdict
R={'uma vez por sessao (custe um Bene ou use "por encontro")':r'(?i)\b(?:uma|\d+|duas|três) vez(?:es)? por sess[aã]o',
'requisito fora do padrao (use "Requisito: X.")':r'(?:(?<=^)|(?<=[.:] )|(?<=\n))(?:Exige|EXIGE|Requer|Requisitos:|REQUISITOS)\b[^.\n]{0,50}',
'sobra de ingles':r'\b(?:the|with|your|you|when|damage|saving throw|feet|until|each creature|level)\b',
'termo de d20':r'(?i)\b(?:classe de armadura|CA \d+|CD \d+|bônus de proficiência|vantagem na rolagem|teste de resistência|pontos de vida|d20)\b',
'residuo':r'\{\w+\}|\bNone\b|\bnull\b|  +|,\.|\.\.(?!\.)|\(\)',
'bonus acima de +4':r'(?<![\w/])\+(?:[5-9]|1\d) (?:em|no|na|nas|nos)\b[^.\n]{0,40}'}
H=defaultdict(list)
def anda(v,k,pt):
    if isinstance(v,dict): [anda(x,k,y=='pt-BR' or pt and y!='en') for y,x in v.items() if y not in('en','image','key','id','tags')]
    elif isinstance(v,list): [anda(x,k,pt) for x in v]
    elif isinstance(v,str) and pt:
        for n,r in R.items():
            for m in re.finditer(r,v): H[n].append((k,v[max(0,m.start()-15):m.end()+25].replace('\n',' ')))
for f in sys.argv[1:]:
    for e in json.load(open(f))['entries']: anda({x:e[x] for x in e if x not in('key','id','tags','image')},e['key'],False)
for n,l in H.items():
    print(f'\n## {n}: {len(l)}');[print('  ',k,'|',t) for k,t in l[:12]]
if not H: print('nada fora do padrao')
