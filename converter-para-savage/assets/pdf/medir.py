"""Le o PDF pronto: colunas desequilibradas e paginas curtas."""
import sys,subprocess,glob,os
import numpy as np
from PIL import Image
# por pagina: fundo ocupado (0..1) de cada coluna
def meas(f='livro.pdf'):
    for x in glob.glob('/tmp/medpg-*'): os.remove(x)
    subprocess.run(['pdftoppm','-r','30','-gray',f,'/tmp/medpg'],stderr=subprocess.DEVNULL)
    R=[]
    for p in sorted(glob.glob('/tmp/medpg-*')):
        a=np.array(Image.open(p));h,w=a.shape;a=a[int(h*.04):int(h*.935)]
        r=[]
        for c in (a[:,int(w*.05):int(w*.48)],a[:,int(w*.52):int(w*.95)]):
            y=np.where((c<215).any(1))[0];r.append(round((y[-1]+1)/len(a),2) if len(y) else 0)
        R.append(r)
    return R
if __name__=='__main__':
    R=meas();b=[(i+1,*r) for i,r in enumerate(R) if abs(r[0]-r[1])>.12];s=[(i+1,*r) for i,r in enumerate(R) if max(r)<.6]
    print(len(R),'pgs; desequilibradas',len(b),b,'\ncurtas',len(s),s)
