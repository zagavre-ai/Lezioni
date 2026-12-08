import json,os,re,subprocess,sys,shutil
sys.path.insert(0,'.');sys.path.insert(0,'blu')
from kore import *
import schede_mie as D
from playwright.sync_api import sync_playwright
import slides as S
JM=K+'suoni/'
OUT='out'
def enc(args,out,n): subprocess.run(['ffmpeg','-y','-v','error']+args+['-frames:v',str(n),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-pix_fmt','yuv420p','-an',out],check=True)
def seq(states,dur,out):
    """states [(png,t0)] -> mp4 video"""
    L=[]
    for i,(p,t) in enumerate(states):
        t1=states[i+1][1] if i+1<len(states) else dur; L.append(f"file '{os.path.abspath(p)}'\nduration {max(1/30,t1-t):.4f}")
    L.append(f"file '{os.path.abspath(states[-1][0])}'")
    open(out+'.txt','w').write('\n'.join(L)); n=int(round(dur*30))
    enc(['-f','concat','-safe','0','-i',out+'.txt','-vf','fps=30,format=yuv420p'],out,n)
def dark(spec,out,fps=30):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome')[0],args=['--no-sandbox','--allow-file-access-from-files'])
        pg=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
        tmp=out+'_f'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
        html='<!doctype html><meta charset=utf-8><style>%s</style><body>%s'%(D.CSS,D.BODY); open(tmp+'/p.html','w').write(html)
        pg.goto('file://'+os.path.abspath(tmp+'/p.html')); pg.evaluate("document.fonts.ready"); pg.add_script_tag(content=D.JS); pg.evaluate("(s)=>init(s)",spec)
        N=int(round(spec['dur']*fps))
        for n in range(N):
            pg.evaluate("([t,f])=>draw(t,f)",[n/fps,n]); pg.screenshot(path='%s/%05d.jpg'%(tmp,n+1),type='jpeg',quality=93)
        b.close()
    enc(['-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p'],out,int(round(spec['dur']*30)))
    shutil.rmtree(tmp)
def fin(nome,vid,total,voci=(),jingle=()):
    audio(f'{OUT}/{nome}.wav',total,voci,jingle); 
    if vid!=f'{OUT}/{nome}_v.mp4': shutil.move(vid,f'{OUT}/{nome}_v.mp4')
    return nome
done=lambda n: os.path.exists(f'{OUT}/{n}.wav') and os.path.exists(f'{OUT}/{n}_v.mp4') and os.path.exists(f'{OUT}/{n}.ok')
def ok(n): open(f'{OUT}/{n}.ok','w').write('1')
def righe(t):
    if len(t)<=16: return [t],150,600
    w=t.split(); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); m=max(len(a),len(b))
        if best is None or m<best[0]: best=(m,[a,b])
    m=best[0]; fs=128 if m<=17 else (108 if m<=21 else 92)
    return best[1],fs,720
# ---------------- pezzi ----------------
def sigla(nome,src):
    if done(nome): return
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-an','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-g','60','-pix_fmt','yuv420p',f'{OUT}/{nome}_v.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-vn','-ac','2','-ar','48000','-c:a','pcm_s16le',f'{OUT}/{nome}.wav'],check=True); ok(nome)
def benvenuto():
    n='BENVENUTO'
    if done(n): return
    d=0.8+dur_voce(n)+1.5; tf=tempi_frasi(n,0.8,dur_voce(n))
    st=[('sl/cover_0.png',0.0)]
    # frasi: 0 benvenuta,1 tre argomenti,2 primo,3 secondo,4 terzo,5 buono studio
    for k,i in ((1,2),(2,3),(3,4)): st.append((f'sl/cover_{k}.png',tf[i][0]))
    st.append(('sl/cover_None.png',tf[5][0]))
    seq(st,d,f'{OUT}/{n}_t.mp4'); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,0.8)]); ok(n)
def titolo(i):
    n=f'T{i}'
    if done(n): return
    d=max(3.8,0.8+dur_voce(n)+1.2); l,fs,ly=righe(ARGS[i-1]); ex=['Enrico IV · Richelieu · Mazzarino','Spagna · Italia · Masaniello','Praga · Rocroi · Vestfalia'][i-1]
    dark(dict(type='title',num=f'{i:02d}',total=3,lines=l,ex=ex,fs=fs,lineY=ly,dur=d),f'{OUT}/{n}_t.mp4'); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,0.8)],[(JM+'titolo.wav',0,0.9)]); ok(n)
APP={'A1':("La paulette",None),'A2':("La politica di Richelieu",'img/richelieu.jpg'),'A3':("La rivolta di Masaniello",None),'A4':("La guerra in quattro fasi",'img/mappa.jpg')}
def approf(a):
    if done(a): return
    big,img=APP[a]; dv=dur_voce(a); d=1.0+dv+1.0; tf=tempi_frasi(a,1.0,dv)
    caps=[c for c in tf if not c[2].lower().startswith('approfondimento')]
    sp=dict(type='scena',kicker='Approfondimento',big=big,caps=caps,dur=d,cfs=36,cy=430,tfs=100)
    if img: sp['img']='file://'+os.path.abspath(img); sp['fit']='cover' if a=='A2' else 'contain'; sp['pos']='50% 18%'
    dark(sp,f'{OUT}/{a}_t.mp4',fps=15); fin(a,f'{OUT}/{a}_t.mp4',d,[(a,1.0)],[(JM+'titolo.wav',0,0.5)]); ok(a)
def mappa(k):
    n=f'M{k}'
    if done(n): return
    M=MP.MAPS[n]; dv=dur_voce(n); a0=0.8; ch=M['chunks']
    # tempi per chunk ∝ parole
    wc=[len(c[0].split()) for c in ch]; tot=sum(wc); al=f'{VOX}/{n}.al.json'
    if os.path.exists(al):
        P=json.load(open(al)); W=P['words']; idx=0; ts=[]
        for w in wc: ts.append(a0+W[min(idx,len(W)-1)][0]); idx+=w
    else:
        t=a0; ts=[]
        for w in wc: ts.append(t); t+=dv*w/tot
    end_voce=a0+dv; d=end_voce+0.4+4.0
    st=[('mp/%s_%d.png'%(n,0),0.0)]+[('mp/%s_%d.png'%(n,j),ts[j]) for j in range(1,len(ch))]+[('mp/%s_fin.png'%n,end_voce+0.2)]
    seq(st,d,f'{OUT}/{n}_t.mp4'); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,a0)],[(JM+'titolo.wav',end_voce+0.2,0.5)]); ok(n)
def pillola(k):
    n=f'R{k}'
    if done(n): return
    dv=dur_voce(n); d=0.9+dv+0.8; tf=tempi_frasi(n,0.9,dv)
    caps=[c for c in tf if not c[2].lower().startswith('ripasso')]
    tit=ARGS[k-1]; tfs=84 if len(tit)<=30 else max(52,int(84*30/len(tit)))
    dark(dict(type='repaso',kicker='Pillola di storia',big='RIPASSO',topic=tit,caps=caps,tfs=tfs,dur=d),f'{OUT}/{n}_t.mp4',fps=15); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,0.9)],[(JM+'repaso.wav',0,0.9)]); ok(n)
def quiz(k,verifica=False):
    n='VER' if verifica else f'Q{k}'; vn='VER' if verifica else 'QV'
    if done(n): return
    d=1.8+dur_voce(vn)+1.2
    if verifica: sp=dict(type='quiz',act='Verifica',topic='di sbarramento',tfs=84,pts="10 domande · per concludere almeno l'80%",dur=d)
    else:
        t=ARGS[k-1]; sp=dict(type='quiz',act=f'Quiz {k}',topic=t,tfs=84 if len(t)<=22 else max(54,int(84*22/len(t))),pts="5 domande · per continuare almeno l'80%",dur=d)
    dark(sp,f'{OUT}/{n}_t.mp4'); fin(n,f'{OUT}/{n}_t.mp4',d,[(vn,1.8)],[(JM+'quiz.wav',0.5,1.0)]); ok(n)
def spiegone():
    n='SPIEGONE'
    if done(n): return
    dv=dur_voce(n); d=1.0+dv+1.0; tf=tempi_frasi(n,1.0,dv)
    caps=[c for c in tf if not c[2].lower().startswith('ripasso')]
    # immagini: mappa M1, poi Richelieu, poi Mazzarino per frase
    ab='file://'+os.path.abspath('mp/M1_fin.png'); ri='file://'+os.path.abspath('img/richelieu.jpg'); ma='file://'+os.path.abspath('img/mazzarino.jpg')
    idx={'r':next((i for i,c in enumerate(caps) if 'Richelieu' in c[2]),3),'m':next((i for i,c in enumerate(caps) if 'Mazzarino' in c[2]),len(caps)-1)}
    imgs=[[0,ab],[caps[idx['r']][0],ri],[caps[idx['m']][0],ma]]
    dark(dict(type='scena',kicker='Ripasso della parte precedente',big='La Francia nel Seicento',caps=caps,imgs=imgs,fit='contain',dur=d,cfs=32,cy=430,tfs=84),f'{OUT}/{n}_t.mp4',fps=15)
    fin(n,f'{OUT}/{n}_t.mp4',d,[(n,1.0)],[(JM+'repaso.wav',0,0.7)]); ok(n)
def glossario():
    n='GLOSSARIO'
    if done(n): return
    dv=dur_voce(n); d=1.0+dv+1.0; tf=tempi_frasi(n,1.0,dv)
    caps=[]
    for a,b,t in tf:
        if ':' in t: tm,df=t.split(':',1); caps.append([a,b,tm.strip(),df.strip()])
    dark(dict(type='glossa',caps=caps,dur=d),f'{OUT}/{n}_t.mp4',fps=15); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,1.0)],[(JM+'repaso.wav',0,0.7)]); ok(n)
def ripfin():
    n='RF'
    if done(n): return
    dv=dur_voce(n); d=1.0+dv+1.0; tf=tempi_frasi(n,1.0,dv); caps=[c for c in tf if not c[2].lower().startswith('ripasso finale')]
    dark(dict(type='scena',kicker='Storia III',big='Ripasso finale',caps=caps,dur=d,cfs=38,cy=430,tfs=110),f'{OUT}/{n}_t.mp4',fps=15); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,1.0)],[(JM+'repaso.wav',0,0.7)]); ok(n)
def mapfin():
    n='MF'
    if done(n): return
    dv=dur_voce(n); a0=0.8; tf=tempi_frasi(n,a0,dv); d=max(a0+dv+0.4,tf[-1][0]+4.0)+0.1
    st=[('mp/M1_fin.png',0.0),('mp/M2_fin.png',tf[3][0]),('mp/M3_fin.png',tf[4][0])]
    seq(st,d,f'{OUT}/{n}_t.mp4'); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,a0)],[(JM+'titolo.wav',0,0.6)]); ok(n)
COMP=[("1) In che modo Enrico IV di Borbone e successivamente il Cardinale Richelieu consolidarono il potere della monarchia francese nella prima metà del Seicento, con particolare riferimento alla tassa della paulette, al controllo della nobiltà e alla questione degli ugonotti?"),
("2) Quali furono le cause e le conseguenze delle rivolte della Fronda durante la reggenza del Cardinale Mazzarino, e in che modo si distinsero la Fronda parlamentare e la Fronda dei principi?"),
("3) Quali fattori economici, sociali e politici determinarono la profonda crisi della Spagna e dei suoi domini italiani (Ducato di Milano e Regno di Napoli) nel corso del Seicento?"),
("4) Quali furono le cause religiose e politiche della Guerra dei trent'anni, le sue quattro fasi principali e le conseguenze religiose, politiche e geopolitiche sancite dalle paci di Vestfalia nel 1648?")]
def compiti_intro():
    n='CI'
    if done(n): return
    d=3.5; dark(dict(type='repaso',kicker='Per te',big='COMPITI',topic='da svolgere e consegnare',tfs=70,caps=[],dur=d),f'{OUT}/{n}_t.mp4',fps=15); fin(n,f'{OUT}/{n}_t.mp4',d,[],[(JM+'titolo.wav',0.2,1.0)]); ok(n)
def compiti():
    n='COMPITI'
    if done(n): return
    dv=dur_voce(n); a0=0.8; d=a0+dv+1.2; tf=tempi_frasi(n,a0,dv)
    # frasi: 0 'Compiti.', poi (k-esimo compito., testo) x4, ultima = invito
    marks=[(i,c) for i,c in enumerate(tf) if re.match(r'(Primo|Secondo|Terzo|Quarto) compito\.',c[2])]
    jobs=[];st=[]
    for k in range(4):
        h='<div class=ttl style="top:196px">Compito %d</div><div class=bar style="top:290px"></div>'%(k+1)
        body=''.join('<div class="card%s" style="font-size:44px"><i></i>%s</div>'%(' on' if j==k else '',S.html.escape(c)) for j,c in enumerate(COMP) if j==k)
        h2=S.frame('Compiti',PAGC,False)+h+'<div class=cards style="top:330px;width:1700px">%s</div>'%body
        jobs.append((h2,f'mp/C_{k}.png'))
    fin_h=S.frame('Compiti',PAGC,False)+'<div class=ttl style="top:196px">Svolgi i compiti</div><div class=bar style="top:290px"></div><div class=cards style="top:330px;width:1700px"><div class="card on" style="font-size:46px"><i></i>Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.</div></div>'
    jobs.append((fin_h,'mp/C_fin.png')); jobs.append((S.frame('Compiti',PAGC,False)+'<div class=ttl style="top:196px">Compiti</div>','mp/C_0i.png'))
    S.render_states(jobs)
    st=[('mp/C_0i.png',0.0)]
    for k,(i,c) in enumerate(marks): st.append((f'mp/C_{k}.png',c[0]))
    st.append(('mp/C_fin.png',tf[-1][0]))
    seq(st,d,f'{OUT}/{n}_t.mp4'); fin(n,f'{OUT}/{n}_t.mp4',d,[(n,a0)],[]); ok(n)
PAGC=25
if __name__=='__main__':
    which=sys.argv[1:]
    F=dict(benvenuto=benvenuto,T1=lambda:titolo(1),T2=lambda:titolo(2),T3=lambda:titolo(3),A1=lambda:approf('A1'),A2=lambda:approf('A2'),A3=lambda:approf('A3'),A4=lambda:approf('A4'),
           M1=lambda:mappa(1),M2=lambda:mappa(2),M3=lambda:mappa(3),R1=lambda:pillola(1),R2=lambda:pillola(2),R3=lambda:pillola(3),Q1=lambda:quiz(1),Q2=lambda:quiz(2),Q3=lambda:quiz(3),VER=lambda:quiz(0,True),
           SPIEGONE=spiegone,GLOSSARIO=glossario,RF=ripfin,MF=mapfin,CI=compiti_intro,COMPITI=compiti,
           SIG=lambda:sigla('SIG',K+'sigle/Sigla_Storia_15s.mp4'),SIGF=lambda:sigla('SIGF',K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4'))
    for w in which: F[w](); print('fatto',w,flush=True)
