#!/usr/bin/env python3
"""Confere as contas de um personagem Novato e dos Progressos.
Uso: python3 conferir_ficha.py ficha.json   (uma ficha ou uma lista)
{"nome":"X","atributos":{"Agilidade":8,...},"base_atributos":{"Força":6},   # base racial; o resto comeca em 4
 "pericias":{"Lutar":8,...},"base_pericias":{"Persuadir":6},"ligacoes":{"Usar a Força":"Espírito"},
 "complicacoes":["M","m","m"],"vantagens":3,"vantagens_gratis":1,"armadura":2,"tamanho":0,
 "progressos":[["E","Bloquear"],["A","Vigor"],["P","Lutar"],["P","Perceber","Atirar"]]}
Requisitos das Vantagens NAO sao conferidos aqui: leia cada um."""
import json,sys
AT=['Agilidade','Astúcia','Espírito','Força','Vigor'];NU=['Atletismo','Conhecimento Geral','Furtividade','Perceber','Persuadir']
LIG={'Atirar':'Agilidade','Atletismo':'Agilidade','Cavalgar':'Agilidade','Dirigir':'Agilidade','Furtividade':'Agilidade','Ladinagem':'Agilidade','Lutar':'Agilidade','Navegar':'Agilidade','Pilotar':'Agilidade','Fé':'Espírito','Foco':'Espírito','Intimidar':'Espírito','Performance':'Espírito','Persuadir':'Espírito'}
def um(f):
    a={x:f['atributos'].get(x,4) for x in AT};p=dict(f['pericias']);ba=f.get('base_atributos',{});bp={**{x:4 for x in NU},**f.get('base_pericias',{})};lg={**LIG,**f.get('ligacoes',{})};L=lambda n:lg.get(n,'Astúcia');er=[]
    ca=sum((a[x]-ba.get(x,4))//2 for x in AT);cp=0
    for n,v in p.items():
        for q in range(bp.get(n,2)+2,v+1,2): cp+=1 if q<=a[L(n)] else 2
    for n,v in bp.items(): p[n]=max(p.get(n,4),v)
    hp=sum({'M':2,'m':1}[x] for x in f['complicacoes']);use=min(4,hp);pg=2*(f['vantagens']-f.get('vantagens_gratis',0))
    g=pg+2*max(0,ca-5)+max(0,cp-12)
    if ca<5: er.append(f'sobram {5-ca} pontos de atributo')
    if cp<12: er.append(f'sobram {12-cp} pontos de pericia')
    if g!=use: er.append(f'Complicacoes dao {use}, gasto {g}')
    au=0
    for i,x in enumerate(f.get('progressos',[]),1):
        if x[0]=='A': au+=1;a[x[1]]+=2;er+= [f'progresso {i}: 2o atributo no mesmo Estagio'] if au>1 and i<=4 else []
        if x[0]=='P':
            for n in x[1:]:
                men=p.get(n,2)<a[L(n)]
                if len(x)==3 and not men: er.append(f'progresso {i}: {n} ja alcanca o atributo; custa o progresso inteiro')
                if len(x)==2 and men: er.append(f'progresso {i}: {n} e menor que o atributo; suba duas')
                p[n]=p.get(n,2)+2
    print(f['nome'],'| Aparar',2+p.get('Lutar',0)//2,'| Resistencia',2+a['Vigor']//2+f.get('tamanho',0)+f.get('armadura',0),'|','OK' if not er else '; '.join(er));return bool(er)
D=json.load(open(sys.argv[1]));sys.exit(any([um(f) for f in (D if isinstance(D,list) else [D])]))
