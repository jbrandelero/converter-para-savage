"""Diagramador em 2 colunas: le as alturas medidas pelo Typst e decide pagina, coluna e posicao de cada cartao.
Cartao nunca quebra ao meio; titulo gruda no conteudo; folga vai para o pe da coluna, nao para o meio."""
import json,typst,sys
# QP: capitulo com faixa mais alta que isto sempre abre pagina nova
QP=250;H=739.0;CW=243.07;X2=507.4-CW
MOV={'mon','race'}   # cartoes que podem trocar de ordem para encher colunas
class At:
    def __init__(s,v):
        s.h,s.g,s.s,s.r,ar,s.c=v;s.im=ar>0;s.lo=s.hi=s.h
        if s.im: m=CW/ar;s.h=min(139,m);s.lo=min(80,m);s.hi=min(240,m)
        s.up=0 if s.r else min(s.g*.5,3.4);s.dn=0 if s.r else s.g*.25
        if s.c in MOV or s.c=='rule': s.up=17
        if s.c=='tedge': s.up=7
class U:pass
def units(A):
    B=[]
    for n,a in enumerate(A):
        if a.c or not B: B.append([a.c,[]])
        B[-1][1].append(n)
    L=[];run=0;glue=None;prev=None;curto=sum(a.h+a.g for a in A)<1000
    for k,ix in B:
        nat=sum(A[i].h+A[i].g for i in ix);brk=nat>(300 if k=='opts' else 90 if curto and k in('rule','textb') else 420) and k in('opts','rule','group','textb')
        if k=='sect': glue=ix;continue
        parts=[ix]
        if brk:
            parts=[[]]
            for i in ix:
                parts[-1].append(i)
                if not A[i].s and i!=ix[-1]: parts.append([])
            # evita viuvas: junta 2 no comeco e 2 no fim
            while len(parts)>3 and len(parts[0])<3: parts[0]+=parts.pop(1)
            if len(parts)>2: z=parts.pop();parts[-1]+=z
        for q,p in enumerate(parts):
            u=U();u.k=k;u.ix=(glue or [])+p if q==0 else p;u.mov=k in MOV and not glue;glue=None if q==0 else glue
            u.force=q>0 or(k=='opts' and prev in('arch','opts') );u.pen=(6 if k=='opts' else .6) if q else 0
            Z=[A[i] for i in u.ix];u.g=Z[0].g;u.h=sum(a.h for a in Z)+sum(a.g for a in Z[1:])
            u.grow=sum(a.hi-a.h for a in Z)+sum(a.up for a in Z[1:]);u.shr=sum(a.h-a.lo for a in Z)+sum(a.dn for a in Z[1:]);u.up=Z[0].up;u.dn=Z[0].dn
            if u.h-u.shr>H: print('GRANDE',k,round(u.h))
            L.append(u)
        prev=k
    for i,u in enumerate(L): u.run=L[i-1].run if i and (u.k==L[i-1].k or u.k=='opts' and u.force or L[i-1].k=='opts' and L[i-1].force and u.k=='arch') and u.mov|u.force and (L[i-1].mov or L[i-1].force) else i
    return L
W=7
def flow(A,R,L=None,beam=40):
    L=L or units(A);n=len(L);tot=[0]*(n+1)
    def options(st,Hh):
        """st=(primeiro livre, colocados alem dele, forcado)"""
        f0,ex,fc=st;o=[]
        def rec(seq,nat,gr,sh,f,ex,fc,disp):
            if seq: o.append((seq,nat,gr,sh,(f,ex,fc),disp))
            if f>=n and fc is None: return
            if fc is not None: C=[fc]
            else:
                C=[f];
                if L[f].mov:
                    k=f+1;c=0
                    while k<n and L[k].run==L[f].run and c<W:
                        if k not in ex and L[k].mov: C.append(k);c+=1
                        k+=1
            for c in C:
                u=L[c]
                if fc is None and seq and c<seq[-1] and u.mov and L[seq[-1]].run==u.run: continue   # ordem dentro da coluna
                N=nat+(u.g if seq else 0)+u.h;S=sh+(u.dn if seq else 0)+u.shr
                if N-S>Hh: continue
                e2=set(ex);f2=f
                e2.add(c)
                while f2 in e2: e2.discard(f2);f2+=1
                nx=c+1 if c+1<n and L[c+1].force and c+1 not in ex else None
                pen=disp+(.05*sum(1 for q in range(f,c) if q not in ex and L[q].mov) if c!=f else 0)+(u.pen if not seq else 0)
                rec(seq+(c,),N,gr+(u.up if seq else 0)+u.grow,S,f2,frozenset(e2),nx,pen)
        rec((),0,0,0,f0,ex,fc,0)
        return o
    def cst(o,Hh):
        _,nat,gr,sh,_,d=o
        if nat>Hh: return d+.5*((nat-Hh)/max(sh,1))
        s=max(0,Hh-nat-gr);return d+(s/H*16)**2+(.8 if s>40 else 0)+.4*min(1,(Hh-nat)/max(gr,1))
    HT=sum(u.h+u.g for u in L)
    def done(st): return st[0]>=n and st[2] is None
    memo={}
    def opt(st,Hh):
        if (st,Hh) not in memo:
            o=options(st,Hh);b={}
            for x in o:                                  # melhor sequencia por estado final
                k=x[4]
                if k not in b or x[5]<b[k][5]: b[k]=x
            memo[st,Hh]=list(b.values())
        return memo[st,Hh]
    best=(1e18,None);B=[(0,0,(0,frozenset(),None),())];Hh=R;first=True
    while B:
        N={}
        for c0,used,st,pg in B:
            O=opt(st,Hh)
            for a in O:
                if done(a[4]):
                    k=c0+(a[1]/H*14)**2*1.5+3+a[5]+(9 if pg and a[1]<130 else 0)
                    if k<best[0]: best=(k,pg+((a,None,'fim'),))
            # esquerda i, direita j
            La=sorted(O,key=lambda a:cst(a,Hh))[:22]+[a for a in O if L[-1] and n-a[4][0]<12]
            seen=set()
            for a in La:
                if id(a) in seen or done(a[4]): continue
                seen.add(id(a));ka=cst(a,Hh)
                P2=opt(a[4],Hh)
                for d in P2:
                    if done(d[4]):
                        T=min(Hh,max(a[1],d[1]));k=c0+a[5]+d[5]+(9 if pg and T<130 else 0)
                        for x in(a,d): s=max(0,T-x[1]-x[2]);k+=(s/H*18)**2+(.8 if s>12 else 0)+.4*min(1,max(0,T-x[1])/max(x[2],1))+(.5*(x[1]-T)/max(x[3],1) if x[1]>T else 0)
                        if k<best[0]: best=(k,pg+((a,d,'fim'),))
                for d in sorted(P2,key=lambda x:cst(x,Hh))[:10]:
                    if done(d[4]): continue
                    k=c0+ka+cst(d,Hh)
                    u2=used+a[1]+d[1]
                    if d[4] not in N or k<N[d[4]][0]: N[d[4]]=(k,u2,d[4],pg+((a,d,'pag'),))
        B=sorted((x for x in N.values() if x[0]<best[0]),key=lambda x:x[0]+2.2*(HT-x[1])/H)[:beam];Hh=H
    return best,L
def put(pg,A,j,idx,x,y,T):
    Z=[A[i] for i in idx];nat=Z[0].h+sum(a.g+a.h for a in Z[1:]);d=T-nat
    ig=sum(a.hi-a.h for a in Z);ish=sum(a.h-a.lo for a in Z);gg=sum(a.up for a in Z[1:]);gs=sum(a.dn for a in Z[1:]);rest=0
    if d>=0:
        t=min(1,d/(ig+gg)) if ig+gg else 0;fi=lambda a:a.h+(a.hi-a.h)*t;rest=d-t*(ig+gg)
        ns=[a for a in Z[1:] if a.c];ex=min(rest/len(ns),7) if ns else 0;rest-=ex*len(ns)
        fg=lambda a:a.g+a.up*t+(ex if a.c else 0)
    else: t=min(1,-d/(ish+gs)) if ish+gs else 0;fi=lambda a:a.h-(a.h-a.lo)*t;fg=lambda a:a.g-a.dn*t
    for q,(n,a) in enumerate(zip(idx,Z)):
        if q: y+=fg(a)
        h=fi(a);pg.append(['a',j,n,x,round(y,2),round(h,2)]);y+=h
    return y,max(0,rest)
def run(B):
    P=[[]];y=0;vaz=[];sob=[];J=0
    def new():
        nonlocal y
        vaz.append((len(P),H-y))
        if H-y>95: P[-1].append(['arte',J,0,0,round(y+26,2),round(H-y-26,2)])
        P.append([]);y=0
    def col(A,j,o,L,x,y0,T):
        e,r=put(P[-1],A,j,[i for u in o[0] for i in L[u].ix],x,y0,T)
        if r>12: sob.append((len(P),round(r)))
        if r>130: P[-1].append(['artc',j,0,x,round(e+16,2),round(r-16,2)])
    for j,tb,bh,R in B:
        J=max(0,j-1);A=[At(v) for v in R];gal=tb and A[0].h>60
        if tb:
            need=bh+12+sum(a.h for a in A[:5])
            if y and y+24+need>H: new()
            if y: y+=24
            P[-1].append(['b',j,0,0,y,0]);y+=bh+12
            for n,a in enumerate(A):
                J=j
                if n and y+a.h>H:
                    new()
                    if not gal: P[-1].append(['a',j,0,0,0,0]);y=A[0].h
                P[-1].append(['a',j,n,0,round(y,2),0]);y+=a.h
            continue
        L=units(A);f2,_=flow(A,H-bh-13,L);top=y+24+bh+13;f1=(1e18,None)
        if y and H-top>=85 and bh<=QP: f1,_=flow(A,H-top,L)
        if not y or bh>QP or f1[0]>f2[0]+((H-y)/H*7)**2+.5:
            if y: new()
            f1=f2;top=bh+13
        if not f1[1]: print('SEM SAIDA',j,bh,[(u.k,round(u.h)) for u in L][:9],flush=True)
        P[-1].append(['b',j,0,0,round(top-bh-13,2),0]);y0=top
        for a,d,k in f1[1]:
            J=j
            if k=='fim':
                if not d and len(a[0])*1: print('COLUNA UNICA pg',len(P),'cap',j,round(a[1]),[L[q].k for q in a[0]])
                T=min(H-y0,max(a[1],d[1] if d else 0));col(A,j,a,L,0,y0,T)
                if d: col(A,j,d,L,X2,y0,T)
                elif T>150: P[-1].append(['artc',j,0,X2,round(y0,2),round(T,2)])
                y=y0+T
            else: col(A,j,a,L,0,y0,H-y0);col(A,j,d,L,X2,y0,H-y0);y=H;new();y0=0
    if H-y>95: P[-1].append(['arte',j,0,0,round(y+26,2),round(H-y-26,2)])
    vaz.append((len(P),H-y));return P,vaz,sob
if __name__=='__main__':
    M=[json.loads(json.dumps(m['value'])) for m in json.loads(typst.query('livro.typ','<med>',font_paths=['fonts'],sys_inputs={'modo':'medir'}))]
    json.dump(M,open('medidas.json','w'));out=[]
    for b in range(max(m[0] for m in M)+1):
        P,v,s=run([m[1:] for m in M if m[0]==b]);out.append(P);print(b+1,len(P),'pgs; vazios>95pt',[(p_,round(q)) for p_,q in v if q>95],flush=True)
    json.dump(out,open('plano.json','w'))
