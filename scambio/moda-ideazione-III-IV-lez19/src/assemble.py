import json,sys,os,subprocess,re
from scenes import *
T={x['nome']:x['testo'] for x in json.load(open('/work/voci/testi_voci.json'))}
Q=json.load(open('/work/voci/quiz_argomenti.json'))
ARGT={1:"Il costume arabo-islamico",2:"Il costume cinese",3:"Il costume giapponese"}
GL=json.load(open('/work/voci/glossario.json'))
SIGLA='/work/gonna/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'
SIGFIN='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
SC=B+'/sc'; os.makedirs(SC,exist_ok=True)
FORCE=set(sys.argv[1:])
def ok(n): return os.path.exists(f'{SC}/{n}.mp4') and n not in FORCE and 'ALL' not in FORCE
def build(n,res,bg='blue',pag=None):
    if ok(n): return dur(f'{SC}/{n}.mp4')
    h,steps,D,aud=res
    if pag is not None: h=h.replace('{PAG}',str(pag))
    lst=render_html(h,D,steps,n,transparent=(bg=='blue'))
    mux(lst,D,aud,f'{SC}/{n}.mp4',bg=bg_blue() if bg=='blue' else None)
    print('scena',n,round(D,1),flush=True); return D
def norm_enc(src,n):
    """sigle: ricodifica 1920x1080 30fps stereo 48k con dissolvenze"""
    o=f'{SC}/{n}.mp4'
    if ok(n): return dur(o)
    d=dur(src)
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f'scale=1920:1080,fps=30,format=yuv420p,fade=t=in:d=0.3,fade=t=out:st={d-0.3:.3f}:d=0.3','-af','aresample=48000,pan=stereo|c0=c0|c1=c0','-c:v','libx264','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k','-ar','48000',o],check=True)
    return d
SEQ=[]  # (nome, durata, tipo)
def add(n,d,tipo): SEQ.append((n,d,tipo))
PAG=dict(A1a=1,A1b=8,A2a=19,A2b=25,A3a=44,A3b=56)
# --- sigla + cover ---
add('SIGLA',norm_enc(SIGLA,'SIGLA'),'sigla')
add('COVER',build('COVER',cover('Il costume extraeuropeo',[ARGT[1],ARGT[2],ARGT[3]],'BENVENUTO',T['BENVENUTO'])),'kore')
# intro prof sopra la copertina (senza riquadro all'inizio: compare quando parla)
pdur=dur(f'{B}/pz/intro.wav')
if not ok('INTRO'):
    h,steps,D,aud=cover('Il costume extraeuropeo',[ARGT[1],ARGT[2],ARGT[3]],None,None,prof=True)
    D=pdur
    lst=render_html(h,D,[],'INTRO',transparent=True,extra_wins=[(0.15,0.6)])
    mux(lst,D,[],f'{SC}/INTRO_s.mp4',bg=bg_blue(),fade=False)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{SC}/INTRO_s.mp4','-i',f'{B}/pz/intro_c.mp4','-loop','1','-i',f'{B}/mask280.png','-i',f'{B}/pz/intro.wav',
     '-filter_complex',f"[1:v]format=rgba,fade=t=in:st=0.15:d=0.4:alpha=1[c];[2:v]format=gray[m];[c][m]alphamerge=shortest=1[cm];[0:v][cm]overlay=1510:120:shortest=1,format=yuv420p,fade=t=in:st=0:d=0.3,fade=t=out:st={D-0.3:.3f}:d=0.3[V];[3:a]aresample=48000,pan=stereo|c0=c0|c1=c0[A]",
     '-map','[V]','-map','[A]','-c:v','libx264','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k','-ar','48000','-shortest',f'{SC}/INTRO.mp4'],check=True)
add('INTRO',dur(f'{SC}/INTRO.mp4'),'prof')
page=[17]  # pagina successiva dopo A1 (mappa=17)
def pag_next(): 
    page[0]+=1; return page[0]-1
PIL_P={1:18,2:43,3:59}; MAP_P={1:17,2:42,3:58}
INS_IMG={1:'IMG_A1_KAFTAN',2:'IMG_A2_FUTOU',3:'IMG_A3_KIMONO'}
IMGDIR=B+'/img'
def img_path(n):
    for e in ('png','jpg'):
        p=f'{IMGDIR}/{n}.{e}'
        if os.path.exists(p): return p
    # segnaposto neutro
    p=f'{IMGDIR}/{n}_ph.png'
    if not os.path.exists(p):
        os.makedirs(IMGDIR,exist_ok=True)
        from PIL import Image; Image.new('RGB',(1200,1200),'#F4F6FA').save(p)
    return p
def argomento(k):
    add(f'TIT{k}',build(f'TIT{k}',titolo(k,ARGT[k],f'TIT{k}',T[f'TIT{k}'])),'kore')
    add(f'A{k}a',dur(f'{B}/pz/A{k}a_blk.mp4'),'prof')
    # approfondimento + ritorno
    n=f'INS{k}'
    if not ok(n):
        h,steps,D,aud=insert('APPROFONDIMENTO',f'A{k}_APPROF',T[f'A{k}_APPROF'],img_path(INS_IMG[k]))
        dr=voce('RITORNO',T['RITORNO']); aud=aud+[(f'{VOX}/RITORNO.wav',D-0.3,1.0)]; D=D+dr+1.9
        build(n,(h,steps,D,aud),'white',pag=None)
    add(n,dur(f'{SC}/{n}.mp4'),'kore')
    add(f'A{k}b',dur(f'{B}/pz/A{k}b_blk.mp4'),'prof')
    # mappa
    vk=[f'M{k}_C']+[f'M{k}_B{i}' for i in range(1,6)]
    he=[]
    for v in vk[1:]:
        t=T[v]; first=t.split('.')[0]+'.'
        if v in PLACEHOLDER or not os.path.exists(f'{VOX}/{v}.wav') : he.append(max(0.8,len(first.split())/2.6))
        else:
            from align import inizio_frase
            tt,_=inizio_frase(v,t.split('. ',1)[1],0) if '. ' in t else (None,None)
            he.append(tt if tt else max(0.8,len(first.split())/2.6))
    add(f'MAP{k}',build(f'MAP{k}',mappa(f'M{k}',vk,[T[v] for v in vk],he,MAP_P[k]),'white'),'kore')
    pv=[f'PIL{k}_{i}' for i in range(1,6)]
    add(f'PIL{k}',build(f'PIL{k}',righe('RIPASSO',f'Ripasso: {ARGT[k]}',[T[v] for v in pv],pv,[T[v] for v in pv],'repaso',foot=True),'blue',pag=PIL_P[k]),'kore')
    add(f'Q{k}',build(f'Q{k}',quiz_scheda('QUIZ',"5 domande · per continuare serve almeno l'80%")),'kore')
for k in (1,2,3): argomento(k)
# --- fine ---
for p in range(3):
    vs=[f'GLOS_{i:02d}' for i in range(p*5+1,p*5+6)]
    lines=[f"{GL[i-1][0]}: {GL[i-1][1]}" for i in range(p*5+1,p*5+6)]
    add(f'GLOS{p+1}',build(f'GLOS{p+1}',righe('GLOSSARIO',f'Glossario ({p+1} di 3)',lines,vs,[T[v] for v in vs],'repaso' if p==0 else None,foot=True,tsize=64,lsize=38),'blue',pag=60+p),'kore')
for k in (1,2,3):
    add(f'RIP{k}',build(f'RIP{k}',ripasso(f'Ripasso finale · {ARGT[k]}',f'RIP_{k}',T[f'RIP_{k}'])),'kore')
# mappa finale
MAPS['MF']=dict(titolo="Il costume extraeuropeo: la mappa della lezione",centro="Il costume extraeuropeo",rami=[
 dict(h="Costume arabo-islamico",k='m',pos='b',x=60,w=600,c=["Storia e civiltà","Caratteristiche dell'abbigliamento","Abbigliamento femminile","Gerarchia sociale","Armature"]),
 dict(h="Costume cinese",k='p',pos='b',x=690,w=540,c=["Storia e civiltà","Tecniche tessili","Abbigliamento maschile e di corte","Abbigliamento femminile","Simboli imperiali"]),
 dict(h="Costume giapponese",k='d',pos='b',x=1260,w=600,c=["Storia e civiltà","Tecniche tessili","Struttura del kimono","Tipologie e ceti sociali","Accessori"])])
if not ok('MAPF'):
    r=mappa('MF',['MAPFIN'],[T['MAPFIN']],[1.0,1.0,1.0],64)
    dv=voce('MAPFIN',T['MAPFIN']); s=1.0; 
    # passi: centro + 3 rami in proporzione
    fr=[0,0.3,0.55,0.78]; steps=[[round(s+dv*f,2),round(dv*(0.25),2)] for f in fr]; D=s+dv+4.0
    h=r[0]
    # il JS usa S[i+1] per i rami e HE[i]
    h=h.replace('const POS=','const POS=').replace('HE=[1.0, 1.0, 1.0]','HE=[0.9,0.9,0.9]')
    build('MAPF',(h,steps,D,[(f'{VOX}/MAPFIN.wav',s,1.0)]),'white',pag=None)
    # 2 rami mancanti (MF ha 3 rami => S[1..3]) ok
add('MAPF',dur(f'{SC}/MAPF.mp4'),'kore')
add('Q4',build('Q4',verifica('VERIFICA',T['VERIFICA'])),'kore')
add('SIGFIN',norm_enc(SIGFIN,'SIGFIN'),'sigla')
add('CINTRO',build('CINTRO',intro_compiti()),'kore')
# compiti: tempi da ASR della voce COMPITI
TASKS=["Quali erano le caratteristiche principali dell'abbigliamento tradizionale islamico (esteso dal Marocco all'India), e in che modo la qualità dei materiali e l'uso del kaftan o del turbante (turban) definivano lo status sociale e la copertura del corpo?",
"Quali elementi strutturali e cerimoniali componevano l'abito ufficiale di corte cinese chiamato Chao-Fu durante la dinastia Song, e quale ruolo simbolico rivestiva il copricapo Fu Tou per i funzionari?",
"In che modo la società giapponese del periodo Edo strutturò l'uso e la classificazione dell'abito tradizionale per eccellenza, il kimono, e quali differenze intercorrevano tra i vari modelli di furisode e l'uchikake?",
"Quali tecniche di decorazione tessile (come l'orimono, le diverse tipologie di tintura a riserva e la complessa tecnica yuzen-zome) caratterizzavano la produzione artigianale giapponese?",
"Quali differenze strutturali venivano evidenziate nell'analisi comparativa delle armature storiche tra il modello islamico (flessibile, in maglia di ferro o ottone rinforzato da piastre) e il modello rigido occidentale dei secoli XIV e XV?"]
FINALE="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
dv=voce('COMPITI',T['COMPITI'])
marks=['Primo compito','Secondo compito','Terzo compito','Quarto compito','Quinto compito','Svolgi i compiti']
if 'COMPITI' in PLACEHOLDER: tt=[ (len(T['COMPITI'])*0+i*dv/6.0) for i in range(6)]+[dv]
else:
    from align import inizio_frase
    tt=[];da=0
    for m_ in marks:
        t_,j=inizio_frase('COMPITI',m_,da); tt.append(t_ if t_ is not None else (tt[-1] if tt else 0)+dv/6); da=(j or da)+1
    tt.append(dv)
add('COMPITI',build('COMPITI',compiti('COMPITI',T['COMPITI'],TASKS,FINALE,tt)),'kore')
json.dump(dict(SEQ=SEQ,PLACEHOLDER=sorted(PLACEHOLDER)),open(B+'/seq.json','w'),indent=1)
print('totale',round(sum(d for _,d,_ in SEQ)/60,1),'min; segnaposto:',len(PLACEHOLDER))
