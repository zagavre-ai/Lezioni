from lez2 import *
import openpyxl
def da_video(out,src,db=0,dur=None):
    d=dur or dur_of(src);N=int(round(d*30))
    run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-frames:v',str(N),'-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-x264-params','scenecut=0','-an',out+'.mp4','-map','0:a?','-af',f'aresample=48000,aformat=channel_layouts=mono,volume={db}dB,apad=whole_dur={N/30:.3f},atrim=0:{N/30:.3f}','-c:a','pcm_s16le','-ar','48000','-ac','1',out+'.wav'])
    return N/30
def sigla_iniziale():
    pref=nome_pref('SIGLA');d=da_video(pref,'/tmp/claude-0/w/sigla.mp4');aggiungi('SIGLA',pref,d)
def cover_anim():
    nome='COP';p,_=voce(nome);d=dur_of(p);dur=0.8+d+1.2
    im=Image.new('RGBA',(W,H),(0,0,0,0));dr=ImageDraw.Draw(im);logo(im,64,40,260,'bianco')
    dr.text((160,250),'PSICOLOGIA · VIDEOLEZIONE',font=F('xbold',40),fill=GIALLO);y=320
    for ln in titolo_wrap(dr,TITOLO,118,1600):
        dr.text((160,y),' '.join(w for w,_,_ in ln),font=F('titolo',118),fill=BIANCO);y+=134
    dr.rectangle((160,y+10,380,y+20),fill=GIALLO)
    # card argomenti (voce: ogni argomento compare quando viene nominato)
    items=[a for a in ARG]
    y0=y+70;layers=[L(save(im,'cop_a'),0.2,fi=0.6)]
    txt=TESTI[nome];keys=['introduzione alla','la nascita','il ruolo persuasivo','consumismo, sostenibilità']
    for i,it in enumerate(items):
        k=txt.lower().find(keys[i]);t0=0.8+d*k/len(txt)-0.2
        li=Image.new('RGBA',(W,H),(0,0,0,0));dl=ImageDraw.Draw(li)
        yy=y0+i*72;dl.rounded_rectangle((160,yy,1700,yy+62),16,fill=(255,255,255,235));dl.ellipse((182,yy+19,206,yy+43),fill=GIALLO,outline=NOTTE,width=2)
        dl.text((230,yy+9),it,font=F('semi',40),fill=NOTTE);layers.append(L(save(li,f'cop_i{i}'),t0,fi=0.4,up=30))
    pref=nome_pref('COP')
    render_scene(pref,dur,bgvideo=BG,layers=layers,audios=[dict(path=SUONI+'titolo.wav',t0=0.2,db=-6),vaud(nome,0.8)],dip='0x0B1530')
    aggiungi('COP',pref,dur)
def intro():
    nome='INTRO';pulisci(nome)
    cards=[{'t':'**Argomenti**\n• '+'\n• '.join(ARG)}]
    s0,lay=slide_base(TITOLO,cards,1,['Psicologia ambientale','Società dei consumi','Sostenibilità'],lit=None)
    base=save(s0,'cover_base')
    # righe evidenziate
    d=ImageDraw.Draw(Image.new('RGBA',(10,10)));y,h,lines,nl=lay[0];layers=[]
    pd=PDUR(nome);dur=LEAD+pd+TAIL
    seq=[(trova(45,60,'profondolegame') or 49,0),(trova(55,66,'dinamiche') or 57,1),(73.0,0)]
    ev=[(LEAD+ptime(nome,t),i) for t,i in seq]
    for k,(t,i) in enumerate(ev):
        te=ev[k+1][0] if k+1<len(ev) else dur
        im=Image.new('RGBA',(W,H),(0,0,0,0));dd=ImageDraw.Draw(im)
        ly=y+28+58*(i+1)  # riga: dopo l'intestazione
        dd.rounded_rectangle((CX+60,ly-4,CX+CW-30,ly+54),12,fill=(255,230,0,150));layers.append(L(save(im,f'cov_h{k}'),t,te,fi=0.3))
    aud=[dict(path=SUONI+'trans.wav',t0=0,db=-9,af=',afade=t=out:st=0.25:d=0.6'),dict(path=pulisci(nome),t0=LEAD,db=gprof())]
    pref=nome_pref(nome)
    render_scene(pref,dur,base=base,layers=layers,cam=f'{B}/pz/{nome}_cam.mp4',cam_lead=LEAD,audios=aud,fin=0.5)
    aggiungi(nome,pref,dur)
PILL={1:["La psicologia ambientale studia le relazioni tra le persone e i contesti in cui vivono.","**Le radici storiche:** Humboldt, già nel 1808, parla di un’intima connessione tra la natura e la vita interiore dell’uomo.","**Origini teoriche:** la Gestalt e il cognitivismo.","**Primi studi (1958):** Proshansky e Ittelson analizzano gli spazi ospedalieri.","**Ambiti:** promozione della salute, urbanistica, spazi di lavoro e spazi scolastici."],
2:["La società dei consumi si afferma nella seconda metà del Novecento, nei paesi occidentali.","Ogni individuo acquista beni e servizi per soddisfare i propri bisogni.","**I fattori del boom:** crescita economica, urbanizzazione e aumento della produttività industriale.","**Dalle necessità al superfluo:** le campagne pubblicitarie mirate spingono verso l’acquisto di beni non strettamente necessari."],
3:["**Le origini:** negli anni Trenta, negli Stati Uniti, la pubblicità decolla come risposta alla crisi del 1929.","**La tecnica dello spot:** brevi messaggi di pochi secondi.","**Il modello europeo:** televisione pubblica gestita dallo Stato.","**Carosello:** lo spazio della televisione italiana che univa lo spettacolo alla comunicazione commerciale.","I meccanismi di persuasione creano falsi bisogni; le scelte dei consumatori possono essere passive oppure attive e responsabili."],
4:["Il modello classico si basa sullo sfruttamento indiscriminato delle risorse e sulla produzione di rifiuti.","**Sviluppo sostenibile:** soddisfa i bisogni attuali senza compromettere le generazioni future.","**Economia circolare:** riduce gli sprechi reinserendo gli scarti nei cicli produttivi.","**Le quattro R:** riduzione, riutilizzo, riciclo, recupero."]}
def lista_scena(nome_s,voce_n,label,sub,items,jingle,sentence_offset=1,sz=42,y0=330,tail=0.6):
    fr,d=frasi_tempi(voce_n);dur=1.0+d+tail
    for sz in (sz,40,38,36,34):
        base,lits,yend=lista(label,sub,items,sz=sz,y0=y0)
        if yend<=1000:break
    layers=[L(save(base,nome_s+'_b'),0.2,fi=0.5)]
    for i,li in enumerate(lits):
        t0=1.0+fr[min(sentence_offset+i,len(fr)-1)];t1=(1.0+fr[sentence_offset+i+1]) if sentence_offset+i+1<len(fr) else None
        layers.append(L(save(li,f'{nome_s}_l{i}'),t0,t1,fi=0.3))
    p,_=voce(voce_n);aud=[dict(path=SUONI+jingle,t0=0.1,db=-5),dict(path=p,t0=1.0,db=gain(p))]
    pref=nome_pref(nome_s);render_scene(pref,dur,bgvideo=BG,layers=layers,audios=aud,dip='0x0B1530')
    return pref,dur
def pillola(n):
    pref,dur=lista_scena(f'P{n}',f'P{n}','RIPASSO',ARG[n-1],PILL[n],'repaso.wav',y0=(285 if n==3 else 330));aggiungi(f'P{n}',pref,dur)
def quiz(n):
    im=blue_head('QUIZ',ARG[n-1]);d=ImageDraw.Draw(im)
    d.text((160,520),'5 domande',font=F('titolo',150),fill=BIANCO);d.text((160,720),'Per continuare serve almeno l’80% di risposte corrette.',font=F('semi',48),fill=(220,230,250))
    pref=nome_pref(f'Q{n}');dur=2.9
    render_scene(pref,dur,bgvideo=BG,layers=[L(save(im,f'quiz{n}'),0.0,fi=0.4)],audios=[dict(path=SUONI+'quiz.wav',t0=0.5,db=-3)],dip='0x0B1530',fin=0.4,fout=0.3)
    aggiungi(f'Q{n}',pref,dur)
# ---- mappa ----
COL={'pesca':(255,218,196),'celeste':(200,228,250),'paglierino':(255,244,190),'menta':(205,238,214),'lilla':(228,216,248)}
BOX=[ # chiave,x,y,w,h,colore,testo,voce
 ('B1',600,215,720,120,'pesca','PSICOLOGIA AMBIENTALE','M1'),
 ('B2',500,390,920,180,'celeste','Nata già nell’800\nIntima connessione tra uomo e natura','M2'),
 ('B3',460,625,1000,110,'paglierino','Può essere applicata a diversi ambiti:','M3'),
 ('B4',40,800,590,150,'menta','Promozione della salute','M4'),
 ('B5',665,800,590,150,'menta','Organizzazione urbanistica','M5'),
 ('B6',1290,800,590,150,'menta','Spazi di lavoro/scolastici','M6')]
ARR=[('A1',960,340,960,386),('A2',960,575,960,621)]
MAPTITLE='Che cos’è la psicologia ambientale e dove si applica?'
def mappa_png(box=None,lit=False,arrow=None,base=False):
    im=Image.new('RGBA',(W,H),(255,255,255,255) if base else (0,0,0,0));d=ImageDraw.Draw(im)
    if base:
        logo(im,64,36,200)
        y=60
        for ln in wrap_rich(d,MAPTITLE,54,1250,('titolo','titolo')):
            d.text((300,y) if False else (64,y+70),' '.join(w for w,_,_ in ln),font=F('titolo',54),fill=NOTTE);y+=64
        lx,ly=1420,30;d.rounded_rectangle((lx-20,ly-10,1895,ly+232),14,fill=(250,251,254),outline=(214,221,233),width=2)
        for i,(k,lab) in enumerate([('pesca','Concetto centrale'),('celeste','Date e sequenze'),('paglierino','Parole chiave'),('menta','Esempi e opere'),('lilla','Conseguenze')]):
            yy=ly+i*44;d.rounded_rectangle((lx,yy,lx+54,yy+32),8,fill=COL[k],outline=NOTTE,width=3);d.text((lx+70,yy-2),lab,font=F('bold',30),fill=NOTTE)
    if box:
        k,x,y,w,h,c,t,_=[b for b in BOX if b[0]==box][0]
        fill=GIALLO if lit else COL[c]
        d.rounded_rectangle((x,y,x+w,y+h),18,fill=fill,outline=NOTTE if lit else tuple(int(v*0.55) for v in COL[c]),width=6)
        ls=t.split('\n');sz=44 if len(ls)==1 and len(t)<28 else 38
        tot=len(ls)*int(sz*1.3);yy=y+(h-tot)//2
        for l in ls:
            f=F('titolo' if False else 'bold',sz);d.text((x+(w-tw(d,l,f))/2,yy),l,font=f,fill=NOTTE);yy+=int(sz*1.3)
    if arrow:
        _,x0,y0,x1,y1=[a for a in ARR if a[0]==arrow][0]
        d.line((x0,y0,x1,y1-14),fill=NOTTE,width=7);d.polygon([(x1,y1),(x1-16,y1-24),(x1+16,y1-24)],fill=NOTTE)
    return im
def mappa(nome_s,finale=False):
    ds={b[7]:dur_of(voce(b[7])[0]) for b in BOX}
    t=1.2;steps=[]
    for k,x,y,w,h,c,tx,v in BOX:
        arr={'B2':'A1','B3':'A2'}.get(k)
        if arr:t+=0.5
        steps.append((k,arr,t,ds[v],v));t+=ds[v]+0.6
    dur=t+4.0
    layers=[]
    for k,arr,t0,dv,v in steps:
        if arr:layers.append(L(save(mappa_png(arrow=arr),f'm_{arr}'),t0-0.5,fi=0.4))
        layers.append(L(save(mappa_png(box=k),f'm_{k}'),t0-0.1,fi=0.4))
        layers.append(L(save(mappa_png(box=k,lit=True),f'm_{k}_lit'),t0-0.05,t0+dv+0.15,fi=0.15,fo=0.25))
    aud=[dict(path=SUONI+'trans.wav',t0=0,db=-9,af=',afade=t=out:st=0.25:d=0.6'),dict(path=SUONI+'repaso.wav',t0=steps[-1][2]+steps[-1][3]+0.6+0.8,db=-8)]+[vaud(v,t0) for k,arr,t0,dv,v in steps]
    pref=nome_pref(nome_s);render_scene(pref,dur,base=save(mappa_png(base=True),'m_base'),layers=layers,audios=aud,dip='white')
    aggiungi(nome_s,pref,dur)
