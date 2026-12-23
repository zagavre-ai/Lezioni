import os,subprocess,sys,re,json
sys.path.insert(0,'/work/build')
from contenuti import VOCI
REAL='/home/user/voci/scambio/moda-ideazione-III-IV-lez16/vox'
PH='/work/vox_ph'
def durata_stimata(t): return max(1.5,len(t.split())/2.55+0.6)
def vox(nome):
    p=f'{REAL}/{nome}.wav'
    if os.path.exists(p): return p,True
    os.makedirs(PH,exist_ok=True); q=f'{PH}/{nome}.wav'
    if not os.path.exists(q):
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{durata_stimata(VOCI[nome]):.2f}',q],check=True)
    return q,False
def dur(nome):
    p,_=vox(nome); return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def frasi(testo): return [s.strip() for s in re.split(r'(?<=[.?!])\s+',testo) if s.strip()]
def tempi_frasi(nome):
    """istanti di inizio di ogni frase nella voce: con la voce vera dalla trascrizione, altrimenti in proporzione ai caratteri"""
    t=VOCI[nome]; fr=frasi(t); d=dur(nome); tot=sum(len(x)+8 for x in fr); acc=0; res=[]
    for x in fr: res.append(round(d*acc/tot,3)); acc+=len(x)+8
    # voce vera: usa i tempi delle parole se disponibili (json accanto al wav)
    p,real=vox(nome); j=p.replace('.wav','.parole.json')
    if real and os.path.exists(j):
        W=json.load(open(j)); n=sum(len(x.split()) for x in fr); idx=0;res=[]
        for x in fr:
            k=min(len(W)-1,int(round(idx*len(W)/n))); res.append(round(W[k],3)); idx+=len(x.split())
    return res,d
