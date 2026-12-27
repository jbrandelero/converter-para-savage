"""Confere o plano: nenhum cartao faltando, repetido ou sobreposto."""
import json
M=json.load(open('medidas.json'));P=json.load(open('plano.json'));err=0
for m in M:
    b,j,tb,bh,A=m;tb=tb;pos={}
    for pg,L in enumerate(P[b]):
        for t,jj,n,x,y,h in L:
            if jj==j and t not in('b','arte','artc'): assert tb or n not in pos,('dup',b,j,n);pos[n]=(pg,x,y)
    if len(pos)!=len(A): print('FALTA',b,j,len(A)-len(pos));err+=1
sob=0
for b,B in enumerate(P):
    for pg,L in enumerate(B):
        bx=[]
        for t,j,n,x,y,h in L:
            m=next(q for q in M if q[0]==b and q[1]==j);H=m[3] if t=='b' else h if t in('arte','artc') else (h if m[4][n][4] else m[4][n][0]);W=507 if t in('b','arte') or m[2] else 243
            bx.append((x,y,x+W,y+H,t,j,n))
        for i,a in enumerate(bx):

            for c in bx[i+1:]:
                if a[0]<c[2]-1 and c[0]<a[2]-1 and a[1]<c[3]-1 and c[1]<a[3]-1: sob+=1;print('SOBREPOE',b,pg,a,c) if sob<5 else 0
print('faltas',err,'sobrepostos',sob)
