import sys,os,glob,json,shutil,hashlib,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
TAG='alb-alimentazione-III-IV-lez05'
DST=sys.argv[1]   # cartella scambio/<tag> del worktree revisione
os.makedirs(DST,exist_ok=True)
def sha(f):
    h=hashlib.sha256()
    with open(f,'rb') as i:
        for b in iter(lambda:i.read(1<<20),b''): h.update(b)
    return h.hexdigest()
for p in (1,2):
    nm='Scienza_alimentazione_Lez5_Parte%d_1080p'%p
    v=OUT+nm+'.mp4'
    for old in glob.glob(DST+'/'+nm+'.mp4.parte_*'): os.remove(old)
    sh(['split','-b','90M','-d','-a','2',v,DST+'/'+nm+'.mp4.parte_'])
    parts=sorted(glob.glob(DST+'/'+nm+'.mp4.parte_*'))
    open(DST+'/'+nm+'.mp4.sha256','w').write(''.join('%s  %s\n'%(sha(f),os.path.basename(f)) for f in parts))
    open(DST+'/'+nm+'.mp4.sha256_intero','w').write('%s  %s.mp4\n'%(sha(v),nm))
    for src,dn in ((OUT+nm+'.vtt',nm+'.vtt'),(OUT+'timeline_Parte%d.json'%p,'timeline_Parte%d.json'%p),(OUT+'scheda_pubblicazione_Parte%d.json'%p,'scheda_pubblicazione_Parte%d.json'%p),
        (OUT+'ctl%s/controllo_rapido_%s.json'%('' if p==2 else '1',nm),'controllo_rapido_%s.json'%nm),(OUT+'ctl%s/foglio_fotogrammi_%s.jpg'%('' if p==2 else '1',nm),'foglio_fotogrammi_%s.jpg'%nm)):
        shutil.copy(src,DST+'/'+dn)
for f in (OUT+'Dispensa_Scienza_e_cultura_dell_alimentazione_Origine_animale.pdf',OUT+'Mappe_Scienza_e_cultura_dell_alimentazione_Origine_animale.pdf',HERE+'/compiti.json',HERE+'/verifica.json',HERE+'/quiz_argomenti.json',HERE+'/tabella_tagli.json'):
    shutil.copy(f,DST+'/'+os.path.basename(f))
print('ok')
