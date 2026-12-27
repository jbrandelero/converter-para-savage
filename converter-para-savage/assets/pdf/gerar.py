#!/usr/bin/env python3
"""Livros JSON (esquema SavageTools) -> PDF diagramado em duas colunas.
Uso: python3 gerar.py config.json   (rode dentro de uma COPIA desta pasta; precisa de `pip install typst numpy pillow` e poppler-utils)
Veja config-exemplo.json. Cada capitulo escolhe entradas por arquivo, tipo, categoria e tag."""
import json,re,sys,subprocess,os,random,unicodedata
import typst
q=lambda s:json.dumps(str(s),ensure_ascii=False)
nk=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
RK={'novice':'Novato','seasoned':'Experiente','veteran':'Veterano','heroic':'Heroico','legendary':'Lendário'}
L=lambda e,f='description':(e.get(f) or {}).get('pt-BR','') if isinstance(e.get(f),dict) else ''
N=lambda e:e['name'].get('pt-BR') or e['name'].get('en');F=lambda e:e.get('fields') or {}
loc=lambda v:v.get('pt-BR','') if isinstance(v,dict) else str(v or '')
def cap(s): return s[:1].upper()+s[1:]
def rt(t):
    """paragrafos; 'ROTULO: texto' vira rotulo colorido, com maiuscula depois dele"""
    o=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        m=re.match(r"^((?:\d+\. )?[A-ZÀ-Ý][A-ZÀ-Ý0-9 !?'’,\-+:/]{2,60}(?: \([^)]{1,40}\))?):\s*(.*)$",l)
        o.append(f'({q(m[1])},{q(cap(m[2]))})' if m else f'("",{q(l)})')
    return '('+','.join(o)+',)' if o else '(("",""),)'
def corta(s):
    """tira o 'Requisito: X.' do meio do texto para a linha propria"""
    m=re.search(r'(?:^|(?<=[.\n] )|(?<=\n))(?:Requisito|REQUISITO): ([^.\n]+)\.\s*',s)
    return ((s[:m.start()]+s[m.end():]).strip(),cap(m[1])) if m else (s,'')
def img(e): return 'none' if not (e.get('_img') and os.path.exists(e['_img'])) else q(e['_img'])
def cartao(e,cap_):
    t=e['type'];f=F(e)
    if t in('rule','ancestry','skill'): return 'rule',f"A,{q(N(e))},{rt(L(e))}"+(',ti:false' if nk(N(e))==nk(cap_) else '')
    if t=='edge':
        r=L(e,'requirements').split(', ',1);r=r[1] if len(r)>1 and r[0] in RK.values() else '' if r[0] in RK.values() else L(e,'requirements')
        return 'edge',f"A,{q(N(e))},\"\",{q(L(e))},rk:{q(RK.get(e.get('rank'),''))},rq:{q(r)}"
    if t=='hindrance': d,x=corta(L(e));return 'edge',f"A,{q(N(e))},{q({'minor':'Menor','major':'Maior','minor/major':'Menor ou Maior'}.get(e.get('category'),''))},{q(d.replace(chr(10),' '))},rq:{q(x)}"
    if t=='power': return 'edge',f"A,{q(N(e))},{q(' · '.join(x for x in(loc(f.get('pp'))+' PP',loc(f.get('range')),loc(f.get('duration'))) if x.strip(' PP')))},{q(L(e).replace(chr(10),' '))},rk:{q(RK.get(e.get('rank'),''))}"
    if t=='bestiary':
        ab=[l.split(': ',1) for l in loc(f.get('specialAbilities')).split('\n') if ': ' in l]
        return 'mon',f"A,{img(e)},{q(N(e))},{q(L(e,'summary'))},{'true' if f.get('wildCard') else 'false'},{q(f.get('danger','–'))},{q(loc(f.get('attributes')))},{q(loc(f.get('skills')))},{q(f.get('pace','6'))},{q(f.get('parry','2'))},{q(f.get('toughness','5'))},({','.join('('+q(a)+','+q(b)+')' for a,b in ab)}{',' if ab else ''})"
    n,x=corta(loc(f.get('notes')) or L(e));RO=(('Dano','damage'),('PA','ap'),('Dist.','range'),('CdT','rof'),('Armadura','armor'),('Aparar','parry'),('For','minStr'),('Tam','size'),('Man','handling'),('km/h','topSpeed'),('Res','toughness'),('Trip','crew'))
    m=' · '.join(f'{a} {loc(f[k])}' for a,k in RO if f.get(k) not in(None,'','--'));m+=(' · ' if m and f.get('cost') else '')+(f"{loc(f['cost'])} créditos" if re.match(r'^[\d.]+$',loc(f.get('cost'))) else loc(f.get('cost')))
    return 'gear',f"A,{img(e)},{q(N(e))},{q(m)},{q(n)},rk:{q(RK.get(f.get('rank'),''))},rq:{q(x)}"
def main(cfg):
    C=json.load(open(cfg));base=os.path.dirname(os.path.abspath(cfg));dados={};marcas={}
    def livro(a):
        if a not in dados: dados[a]=json.load(open(os.path.join(base,a)))['entries']
        return dados[a]
    o=['#import "tpl.typ": *'];usados=set();tot=set()
    o.append('#let INFO = (titulo:%s,sub:%s,autor:%s,aviso:%s,capa:%s,creditos:(%s,))'%(q(C['titulo']),q(C.get('sub','')),q(C.get('autor','')),q(C.get('aviso','')),q(C['capa']) if C.get('capa') else 'none',','.join(map(q,C.get('creditos',['Uso particular. Não distribuir.'])))))
    for n,b in enumerate(C['livros']):
        o.append(f"#let bk{n} = {{ let A = rgb({q(b['cor'])})\n(p: abre(A,{n+1},{q(b['titulo'])},{q(b.get('sub',''))},img:{q(b['capa']) if b.get('capa') else 'none'}), A: A, t: {q(b['titulo'])}, S: (")
        for c in b['capitulos']:
            E=[];ar=c['arquivo'] if isinstance(c['arquivo'],list) else [c['arquivo']]
            for a in ar:
                for e in livro(a):
                    tot.add((a,e['key']));tg=set(e.get('tags',[]))
                    if 'tipo' in c and e['type'] not in(c['tipo'] if isinstance(c['tipo'],list) else [c['tipo']]): continue
                    if 'categoria' in c and e.get('category')!=c['categoria']: continue
                    if 'tag' in c and c['tag'] not in tg or 'sem_tag' in c and c['sem_tag'] in tg: continue
                    if 'chaves' in c and e['key'] not in c['chaves']: continue
                    E.append(e);usados.add((a,e['key']))
            if c.get('ordem','nome')=='nome': E.sort(key=lambda e:nk(N(e)))
            if not E: print('CAPITULO VAZIO',c['titulo']);continue
            o.append(f"(b: band(A,{q(c['titulo'])},{q(c.get('sub',''))}), tb: false, at: (");sec=None
            for e in E:
                if c.get('secao_por'):
                    s=next((v for t,v in c['secao_por'].items() if t in e.get('tags',[]) or t==e.get('category')),None)
                    if s and s!=sec: sec=s;o.append(f'  ..card(sect(A,{q(s)}),"sect"),')
                k,a=cartao(e,c['titulo']);o.append(f'  ..card({k}({a}),"{k}"),')
                if F(e).get(C.get('campo_marca','')): marcas[N(e)]=loc(F(e)[C['campo_marca']]) if not isinstance(F(e)[C['campo_marca']],list) else ' · '.join(F(e)[C['campo_marca']]).upper()
            o.append(')),')
        o.append(')) }')
    o.append('#let books = ('+','.join(f'bk{n}' for n in range(len(C['livros'])))+',)')
    open('corpo.typ','w').write('\n'.join(o));open('marcas.typ','w').write('#let ERAS = ('+(','.join(f'{q(k)}: {q(v)}' for k,v in marcas.items()) or ':')+')')
    open('cur.json','w').write('{}');fora=tot-usados
    if fora: print('FORA DO PDF',len(fora),'entradas, ex.:',[k for _,k in sorted(fora)[:6]])
    subprocess.run([sys.executable,'plano.py'],check=True)
    if C.get('curiosidades'): curiosidades(json.load(open(os.path.join(base,C['curiosidades']))))
    typst.compile('livro.typ',output='livro.pdf',font_paths=['fonts'],sys_inputs={'modo':'final'})
    subprocess.run([sys.executable,'verificar.py']);subprocess.run([sys.executable,'medir.py'])
def curiosidades(T):
    """T: [[titulo, texto], ...]. Preenche vaos maiores, sem repetir."""
    P=json.load(open('plano.json'));random.seed(7);T=T[:];random.shuffle(T);alt=lambda t,w,z:z*1.55+(len(t[1])*z*.47//w+1)*z*1.32;R={}
    V=sorted(((a[5],i,a) for i,b in enumerate(P) for pg in b for a in pg if a[0].startswith('art')),key=lambda x:-x[0])
    for h,i,a in V:
        cols=1 if a[0]=='artc' else 2;w=219 if cols==1 else 231;hd=h>=92;z=10.5 if h<300 else 12;c=[]
        for _ in range(cols):
            s=0;l=[];disp=h-(45 if hd else 12)
            for t in T[:]:
                x=alt(t,w,z)+(18 if l else 0)
                if s+x<=disp: s+=x;l.append(t);T.remove(t)
            c.append(l)
        if all(c): R[f'{i}-{a[0]}-{a[1]}-{round(a[4])}-{round(a[3])}']={'z':z,'c':c,'hd':hd}
        else: T+=[t for l in c for t in l]
    json.dump(R,open('cur.json','w'),ensure_ascii=False);print('vaos',len(V),'preenchidos',len(R),'curiosidades livres',len(T))
if __name__=='__main__': main(sys.argv[1])
