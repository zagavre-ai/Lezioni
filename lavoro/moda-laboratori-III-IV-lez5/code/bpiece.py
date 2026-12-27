import json,os,sys,re,subprocess
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
from eng import *
TXT={x['nome']:x['testo'] for x in json.load(open(W+'testi_old.json'))}
NEW=json.load(open('/tmp/claude-0/s/954032300264/scratchpad/voci_wt/scambio/moda-laboratori-III-IV-lez5/testi_voci.json'))
for x in NEW: TXT[x['nome']]=x['testo']
MISSING=set()
def vox(n):
    f=VOX+n+'_R2.wav' if os.path.exists(VOX+n+'_R2.wav') else VOX+n+'.wav'
    if os.path.exists(f): return f,dur(f),True
    MISSING.add(n); return None,len(TXT[n])/14.0+0.5,False
def split(t):
    if ': ' in t[:60]: a,b=t.split(': ',1); return a,b
    return '',t
def blue(name,outdir,label,title='',sub='',voices=(),jingle=None,lead=1.0,gap=0.5,coda=2.0,total=None,items_from=1,page=1,light=False,extra=None,single=False,heading_voice=None,fs=None,pre_items=None,itop=None,ttop=None):
    """voices: nomi; il primo (se heading_voice) è l'intestazione senza riga. jingle: (file,t)"""
    t=lead; aud=[]; items=[]; miss=[]
    seq=list(voices)
    for i,n in enumerate(seq):
        f,d,ok=vox(n)
        if not ok: miss.append(n)
        if f: aud.append((f,t,0,True))
        if not(heading_voice and i==0):
            lab,txt=split(TXT[n]); items.append({'lab':lab,'txt':txt,'t':round(t,3),'d':round(d,3),'n':n})
        t+=d+gap
    if pre_items: items=pre_items(items) if callable(pre_items) else items
    L=(t-gap+coda) if total is None else total
    if jingle: aud.append((jingle[0],jingle[1],0,False))
    d={'label':label,'title':title,'sub':sub,'items':items,'foot':f'{SUBJ_UP} · Pagina {page}','light':light,'single':single}
    if fs: d['fs']=fs
    if itop: d['itop']=itop
    if ttop: d['ttop']=ttop
    if extra: d.update(extra)
    html=open(W+'code/b.html').read().replace('/*DATA*/',json.dumps(d,ensure_ascii=False))
    hp=f'{outdir}/{name}.html';open(hp,'w').write(html)
    mv=f'{outdir}/{name}_muto.mp4';render_scene(hp,L,mv)
    wav=f'{outdir}/{name}.wav';mix_audio(aud,L,wav)
    fc='ffffff' if light else '0B1530'
    out=f'{outdir}/{name}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',mv,'-i',wav,'-vf',f'fade=t=in:st=0:d=0.3:color=0x{fc},fade=t=out:st={L-0.3:.3f}:d=0.3:color=0x{fc}','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-ar','48000','-shortest',out],check=True)
    os.remove(mv)
    json.dump({'L':L,'items':items,'miss':miss},open(f'{outdir}/{name}.json','w'),ensure_ascii=False)
    return out,L,miss
JT=K+'suoni/'
def titolo(k,od,page):
    return blue(f'T{k}',od,f'ARGOMENTO {k}','', '',jingle=(JT+'titolo.wav',0.2),total=4.0,page=page,extra={'big':TOP[k-1],'bigsize':100,'bigtop':330,'btop':300,'barw':520,'bigt':0.4},coda=0)
def quiz(k,od,page):
    return blue(f'Q{k}',od,'QUIZ','Mettiti alla prova',TOP[k-1],jingle=(JT+'quiz.wav',0.5),total=5.0,page=page,extra={'ttop':330,'stop':470,'btop':440,'ktop':250},coda=0)
def ripasso(k,od,page):
    v=[f'SC{k}_{i}' for i in range(1,8) if os.path.exists(VOX+f'SC{k}_{i}.wav')][:6]
    return blue(f'RIP{k}',od,'RIPASSO',TOP[k-1],'',voices=v,jingle=(JT+'repaso.wav',0.3),lead=3.8,gap=0.7,coda=2.2,page=page,extra={'itop':300,'ttop':140,'btop':262,'barw':300,'ktop':80},fs=42)
def approf(k,od,page):
    v=[f'AN{k}_{i}' for i in range(0,8)]
    # intestazione
    return blue(f'AN{k}',od,'APPROFONDIMENTO',split(TXT[f'AN{k}_0'])[1].rstrip('.'),' ',voices=v,lead=1.2,gap=0.45,coda=2.0,page=page,heading_voice=True,extra={'itop':290,'ktop':80,'stop':0,'btop':252,'barw':300,'ttop':130,'ipad':8,'ig':10},fs=38)

ORD=['Primo','Secondo','Terzo','Quarto','Quinto','Sesto','Settimo','Ottavo','Nono','Decimo','Undicesimo']
def cover(part,od):
    ks=range(1,8) if part==1 else range(8,12)
    n=f'INTRO_P{part}'; f,d,ok=vox(n)
    t0=1.2
    items=[{'lab':'','txt':f'{i+1}. {TOP[k-1]}','t':round(t0+d*(0.30+0.62*i/max(1,len(ks)-1)),2),'d':1.5} for i,k in enumerate(ks)]
    L=t0+d+2.5
    aud=[(f,t0,0,True)] if f else []
    hp=f'{od}/COV{part}.html'
    dd={'label':SUBJ_UP,'title':TITLE,'sub':'Tecnico Sistema Moda · III e IV anno','items':items,'foot':f'{SUBJ_UP} · Pagina 1','light':True,'itop':430,'ttop':150,'tsize':140,'stop':330,'btop':320,'barw':260,'fs':34,'ipad':8,'ig':10}
    if part==2: dd['sub']='Tecnico Sistema Moda · III e IV anno · seconda parte'
    open(hp,'w').write(open(W+'code/b.html').read().replace('/*DATA*/',json.dumps(dd,ensure_ascii=False)))
    mv=f'{od}/COV{part}_muto.mp4';render_scene(hp,L,mv);wav=f'{od}/COV{part}.wav';mix_audio(aud,L,wav)
    out=f'{od}/COV{part}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',mv,'-i',wav,'-vf',f'fade=t=in:st=0:d=0.3:color=white,fade=t=out:st={L-0.3:.3f}:d=0.3:color=white','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-ar','48000','-shortest',out],check=True)
    os.remove(mv);return out,L,([] if ok else [n])
def glossario(part,od,page):
    v=[f'GL1_{i}' for i in range(0,10)] if part==1 else [f'GL2_{i}' for i in range(0,5)]
    return blue(f'GLO{part}',od,'GLOSSARIO','Le parole chiave','',voices=v,jingle=(JT+'repaso.wav',0.3),lead=3.8,gap=0.6,coda=2.2,page=page,heading_voice=True,extra={'itop':250,'ttop':140,'btop':262,'barw':300,'ktop':80,'ipad':7,'ig':8},fs=32 if part==1 else 40)
def ripfinale(part,od,page):
    v=[f'RF1_{i}' for i in range(0,8)] if part==1 else ['RF2_0']+[f'RF1_{i}' for i in range(8,12)]
    return blue(f'RIE{part}',od,'RIPASSO FINALE','Gli argomenti della lezione' if part==1 else 'Gli argomenti di questa parte','',voices=v,lead=1.2,gap=0.5,coda=2.2,page=page,heading_voice=True,extra={'itop':300,'ttop':140,'btop':262,'barw':300,'ktop':80},fs=42)
def spiegone(od,page):
    v=['RPR2_0']
    for k in range(1,8): v+= [f'RPR2_{k}',f'R{k}']
    def merge(items):
        out=[]
        for i in range(0,len(items),2):
            a,b=items[i],items[i+1]
            it={'lab':TOP[i//2],'txt':b['txt'].replace('Ripassiamo: ',''),'t':a['t'],'d':a['d']+0.5+b['d']}
            MI={0:1,1:2,5:3}   # argomento (indice) -> mappa da mostrare
            if i//2 in MI: it['img']=W+f'mappe/mappa{MI[i//2]}.png'
            out.append(it)
        return out
    return blue('RCP',od,'RIPASSO DELLA PARTE PRECEDENTE','Che cosa abbiamo visto','',voices=v,jingle=(JT+'repaso.wav',0.3),lead=3.8,gap=0.5,coda=2.0,page=page,heading_voice=True,single=True,pre_items=merge,extra={'itop':330,'ttop':140,'btop':262,'barw':300,'ktop':80},fs=44)
def fine(part,od,page):
    n='FIN_P1' if part==1 else 'FIN1'
    return blue(f'FIN{part}',od,'FINE','', '',voices=[n],jingle=(JT+'finale.wav',0.0),lead=1.2,coda=2.0,page=page,heading_voice=True,extra={'big':'Fine della prima parte' if part==1 else 'Fine della lezione','bigsize':100,'bigtop':380,'btop':340,'barw':420})
def verifica(od,page):
    return blue('VER',od,'VERIFICA FINALE','Verifica di sbarramento',"Per continuare serve almeno l'80% di risposte giuste",voices=['VER'],jingle=(JT+'quiz.wav',0.5),lead=2.6,coda=2.0,page=page,heading_voice=True,extra={'ttop':330,'stop':470,'btop':440,'ktop':250,'tsize':96})
