import json,os,re,math,sys,subprocess
sys.path.insert(0,'/home/user/w/b')
from eng import render_track,sh
W='/home/user/w/'; K='/home/user/Lezioni/kit/'
VOX=W+'vox/'           # le voci Kore della master: VOX/NOME.wav
OUT=W+'out/'
TV=json.load(open(W+'voci/testi_voci.json')) if os.path.exists(W+'voci/testi_voci.json') else []
TESTO={x['nome']:x['testo'] for x in TV}
FOOT='LABORATORI TECNOLOGICI ED ESERCITAZIONI'
def nwords(t): return len(re.findall(r"\w+",t))
def vdur(n):
    f=VOX+n+'.wav'
    if os.path.exists(f):
        return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    return nwords(TESTO.get(n,''))/2.6+0.6
def vreal(n): return os.path.exists(VOX+n+'.wav')
def vwords(n):
    """parole trascritte della voce (tempi veri) se c'è la trascrizione, altrimenti None"""
    f=VOX+n+'.words.json'
    return json.load(open(f)) if os.path.exists(f) else None
def sent_times(n,sents,start=0.0):
    """istante d'inizio di ogni frase 'sents' (la cui unione = testo voce) dentro la voce n: tempi veri se trascritta, altrimenti proporzionali"""
    d=vdur(n); wc=[nwords(s) for s in sents]; tot=sum(wc); ws=vwords(n); out=[];acc=0
    for k,s in enumerate(sents):
        if ws:
            i=min(len(ws)-1,round(acc*len(ws)/tot)); out.append(start+ws[i][0])
        else: out.append(start+0.15+acc/tot*(d-0.3))
        acc+=wc[k]
    return out
def split_sents(t): return [x.strip() for x in re.split(r'(?<=[.?!])\s+',t) if x.strip()]
def gain(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r)
    return -16-float(m[-1]) if m else 0
def mix(events,dur,out):
    """events: [(file,start_s,gain_db)] -> wav mono 48k lunga dur"""
    if not events:
        sh(f"ffmpeg -v error -y -f lavfi -i anullsrc=r=48000:cl=mono -t {dur:.4f} {out}"); return
    ins=''.join(f"-i '{f}' " for f,_,_ in events)
    fl=';'.join(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,volume={g}dB,afade=t=in:d=0.03,adelay={int(s*1000)}|{int(s*1000)}[a{i}]" for i,(f,s,g) in enumerate(events))
    fl+=';'+''.join(f'[a{i}]' for i in range(len(events)))+f"amix=inputs={len(events)}:normalize=0:dropout_transition=0,apad=whole_dur={dur:.4f},atrim=0:{dur:.4f},alimiter=limit=0.89[o]"
    sh(f"ffmpeg -v error -y {ins} -filter_complex \"{fl}\" -map '[o]' -ar 48000 -ac 1 {out}")
def vox_ev(n,start):
    f=VOX+n+'.wav'
    return [(f,start,gain(f))] if os.path.exists(f) else []
J=lambda n:K+'suoni/'+n+'.wav'
def finish(pid,dur,wav,extra_fade=True):
    """video = traccia con dissolvenza di 0.4 s agli estremi (blu scuro)"""
    track=OUT+pid+'_t.mp4'; vid=OUT+pid+'.mp4'
    sh(f"ffmpeg -v error -y -i {track} -vf \"fade=t=in:st=0:d=0.4,fade=t=out:st={dur-0.4:.3f}:d=0.4\" -c:v libx264 -preset veryfast -crf 18 -r 30 -pix_fmt yuv420p {vid}")
    os.remove(track)
def scene(pid,D,dur,events,audio,evt):
    D['foot']=FOOT; os.makedirs(OUT,exist_ok=True)
    h=open(W+'b/scheda.html').read().replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';')
    html=OUT+pid+'.html'; open(html,'w').write(h)
    dur=math.ceil(dur*30)/30
    render_track(html,evt,dur,OUT+pid+'_t.mp4',W+'tmp_'+pid)
    mix(audio,dur,OUT+pid+'.wav'); finish(pid,dur,OUT+pid+'.wav')
    json.dump({'id':pid,'dur':dur,'D':{k:v for k,v in D.items() if k!='foot'}},open(OUT+pid+'.json','w'),ensure_ascii=False)
    return dur
# ---------------------------------------------------------------- tipi
def titolo(pid,title):
    dur=4.6; return scene(pid,{'kind':'titolo','title':title,'tag':''},dur,[],[(J('titolo'),0.4,-6)],[0.3,0.4,0.9,1.5])
def linee(pid,tag,title,voce,lines=None,lead=0.9,coda=1.5,jingle=None,img=None,imgw=560,fs=44,w=1740):
    t=TESTO[voce]; lines=lines or split_sents(t); d=vdur(voce)
    st=sent_times(voce,lines,lead)
    steps=[[a,(st[i+1] if i+1<len(st) else lead+d)+0.1] for i,a in enumerate(st)]
    dur=lead+d+coda
    au=vox_ev(voce,lead)+([(J(jingle),0.2,-6)] if jingle else [])
    D={'kind':'linee','tag':tag,'title':title,'lines':lines,'steps':steps,'img':img,'imgw':imgw,'imgT':[0.4,0],'fs':fs,'w':w}
    return scene(pid,D,dur,au,au,[0]+[s[0] for s in steps])
def pillola(pid,tema,voce):
    return linee(pid,'RIPASSIAMO',tema,voce,jingle='repaso')
def quiz(pid,k,n,q,opts,right,tagname='QUIZ',dur=9.0,long=False):
    # opzioni già in ordine di visualizzazione; right = indice giusto
    tag=f'{tagname} · domanda {k} di {n}'
    T={'q':0.6,'o':[1.2,1.7,2.2],'rev':dur-3.0}
    longq=len(q)>110; fs=46 if longq else 56
    ofs=34 if max(len(o) for o in opts)>140 else 40
    D={'kind':'quiz','tag':'METTITI ALLA PROVA','tag2':tag,'q':q,'qfs':fs,'opts':opts,'ofs':ofs,'right':right,'T':T,'otop':380 if longq else 430,'oh':200}
    if dur<=9.5: au=[(J('quiz'),0.5,-4),(J('repaso'),dur-5.2,-8),(J('trans'),dur-3.0,-8)]
    else:
        au=[(J('quiz'),0.5,-4)]; t=3.5; k=0
        while t<dur-3.0-0.5: au.append((J('repaso' if k%2==0 else 'titolo'),t,-10)); t+=3.0; k+=1
        au.append((J('trans'),dur-3.0,-8))
    return scene(pid,D,dur,au,au,[0,T['q'],*T['o'],T['rev']])
if __name__=='__main__':
    pass

# ------------------------------------------------------------ altre schede
def titolo_n(pid,title,dur=3.6,jingle='titolo'):
    return scene(pid,{'kind':'titolo','title':title,'tag':''},dur,[],[(J(jingle),0.3,-6)],[0.3,0.4,0.9,1.5])
def glossario(pid,voce='GLOSSARIO'):
    s=split_sents(TESTO[voce]); lines=[]
    for x in s[1:]:
        a,b=x.split(':',1); lines.append('<b style="font-family:FigB;color:#FFE600">'+a+'</b>: '+b.strip())
    d=vdur(voce); st=sent_times(voce,s,0.9)[1:]
    steps=[[a,(st[i+1] if i+1<len(st) else 0.9+d)+0.1] for i,a in enumerate(st)]
    D={'kind':'glossario','tag':'GLOSSARIO','title':'Le parole della lezione','lines':lines,'steps':steps}
    au=vox_ev(voce,0.9)+[(J('repaso'),0.2,-6)]
    return scene(pid,D,0.9+d+1.5,au,au,[0]+[x[0] for x in steps])
def compiti(pid,voce='COMPITI'):
    s=split_sents(TESTO[voce]); d=vdur(voce); st=sent_times(voce,s,0.9)
    cards=[("Che cos'è il confezionamento industriale e quali sono le principali fasi che portano dalla ricezione delle sagome alla realizzazione del capo finito?",[0]),
     ("Come vengono classificati i punti di cucitura e le cuciture? Descrivi le principali classi e le loro funzioni.",[1,2]),
     ("Quali sono le caratteristiche e le funzioni delle impunture, delle cerniere, dei passanti e dei fascioni (cinture) nel confezionamento di un capo?",[3]),
     ("Perché la scheda del ciclo di confezione è importante nella produzione industriale e quali elementi contribuiscono a garantire una confezione di qualità?",[4]),
     ("Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.",[5])]
    steps=[]
    for txt,ix in cards:
        a=st[ix[0]]; nx=ix[-1]+1; b=st[nx] if nx<len(st) else 0.9+d; steps.append([a,b+0.1])
    D={'kind':'compiti','tag':'COMPITI','lines':[c[0] for c in cards],'steps':steps,'h':170,'fs':38}
    au=vox_ev(voce,0.9)
    return scene(pid,D,0.9+d+1.8,au,au,[0]+[x[0] for x in steps])
def spiegone(pid,voce='SPIEGONE',maps=None,pages=None):
    s=split_sents(TESTO[voce]); d=vdur(voce); st=sent_times(voce,s,0.9)
    # pagine: (titolo, indici frasi, mappa)
    P=[];ends=[]
    for ti,(title,ix,img) in enumerate(pages):
        a=st[ix[0]]; nx=ix[-1]+1; b=st[nx] if nx<len(st) else 0.9+d+0.3
        lines=[s[i] for i in ix]; steps=[[st[i],(st[i+1] if i+1<len(st) else 0.9+d)+0.1] for i in ix]
        P.append({'title':title,'lines':lines,'steps':steps,'t0':a-0.3 if ti else 0,'t1':b,'img':img,'fs':36})
    D={'kind':'multi','tag':'RIPASSO DELLA PARTE PRECEDENTE','pages':P}
    au=vox_ev(voce,0.9)
    return scene(pid,D,0.9+d+1.5,au,au,[0]+[x[0] for p in P for x in p['steps']]+[p['t0'] for p in P])
def verifica(pid_prefix,voce='VERIFICA'):
    V=json.load(open(W+'dati/verifica_finale.json'))['domande']; out=[]
    out.append(linee(pid_prefix+'_intro','VERIFICA DI SBARRAMENTO','Verifica finale',voce,jingle='quiz'))
    for k,q in enumerate(V):
        wrong=q['sbagliate'][:2]; pos=(k*2+1)%3; opts=wrong[:pos]+[q['corretta']]+wrong[pos:]
        L=max(len(o) for o in opts)+len(q['domanda'])
        dur=11.0 if L<260 else (15.0 if L<520 else 19.0)
        out.append(quiz(f'{pid_prefix}_{k+1:02d}',k+1,len(V),q['domanda'],opts,pos,tagname='VERIFICA FINALE',dur=dur,long=True))
    return out
