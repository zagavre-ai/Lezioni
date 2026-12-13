import sys,os,json,subprocess
sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from dispensa import *
C='/work/consegna'; os.makedirs('/work/disp',exist_ok=True)
def estrai(V,t,out):
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-q:v','2',out],check=True)
with Br() as br:
    for P,N in (('P1',1),('P2',2)):
        tl=json.load(open(f'/work/parte_{P}.timeline.json')); pp=pagine_parte(P,tl,br)
        V=f'{C}/Chimica_Lez7_Parte{N}_1080p.mp4'; imgs=['/work/cover_dispensa.png'];testi=[MAT+'. Fibre sintetiche.']
        for k,(tx,t) in enumerate(pp):
            o=f'/work/disp/{P}_{k:03d}.jpg'; estrai(V,t,o); imgs.append(o); testi.append(tx)
        pdf(imgs,testi,None,f'{C}/Dispensa_Chimica_Lez7_Parte{N}.pdf'); print(P,len(pp),'pagine')
M=json.load(open('/home/user/Lezioni/lavoro/lez07/mappe.json'))
def nodi_testo(n):
    t=n['t']
    def f(x):
        if isinstance(x,str): return x
        if isinstance(x,dict): return ' '.join(f(c) for c in x['cols'])
        return ' '.join(f(y[1]) if isinstance(y,list) and len(y)==2 and y[0] in 'si' else f(y) for y in x)
    return f(t)
imgs=['/work/cover_mappe.png']+[f'/work/mappa{m["id"]}.png' for m in M]
testi=['MAPPE. '+MAT+'. Fibre sintetiche.']+[m['domanda']+'. '+'. '.join(nodi_testo(n) for n in m['nodi']) for m in M]
pdf(imgs,testi,None,f'{C}/Mappe_moda-chimica-III-IV-lez07.pdf')
