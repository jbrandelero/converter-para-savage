#!/usr/bin/env python3
"""Procura no PDF o comeco e o fim de cada texto dos livros, para pegar descricao perdida na diagramacao.
Uso: python3 texto_ausente.py livro.pdf livro1.json [...]   Quebra de coluna gera alguns falsos positivos: confira olhando."""
import json,re,subprocess,sys
n=lambda s:re.sub(r'[\s\-‐\u00ad–]+','',s).lower();T=n(subprocess.run(['pdftotext',sys.argv[1],'-'],capture_output=True,text=True).stdout);m=[];t=0
for f in sys.argv[2:]:
    for e in json.load(open(f))['entries']:
        d=(e.get('description') or {}).get('pt-BR','') or ((e.get('fields') or {}).get('notes') or {}).get('pt-BR','')
        d=re.sub(r'(?:REQUISITO|Requisito): [^.\n]*\.','',d).strip()
        if len(d)<40: continue
        t+=1
        fr=[x for x in re.split(r'[.\n:]\s*',d) if len(x)>18]
        if fr and not any(n(x[:22]) in T or n(x[-22:]) in T for x in fr): m.append(e['key'])
print(f'{t} textos, {len(m)} sem nenhum trecho no PDF');[print('  ',k) for k in m[:40]]
