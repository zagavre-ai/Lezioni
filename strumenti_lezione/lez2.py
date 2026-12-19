from lezione import *
LEAD=0.7;TAIL=0.5
PAGENUM={k:i+2 for i,k in enumerate(['S2a','S2b','S3a','S3b','S4a','S4b','S5a','S5b','S6a','S6b','S7a','S7b'])}
_pages={}
def page(key,lit=None):
    k=(key,lit)
    if k not in _pages:
        s=S[key];im,lay=slide_base(s['t'],s['cards'],PAGENUM[key],s['k'],lit=lit);_pages[k]=(save(im,f'{key}_{lit}'),lay)
    return _pages[k][0]
def litlayer(key,i):
    p=f'{IMG}/{key}_L{i}.png'
    if not os.path.exists(p):
        s=S[key];_,lay=slide_base(s['t'],s['cards'],PAGENUM[key],s['k']);card_layer(s['t'],s['cards'],i,lay).save(p)
    return p
GPROF=None
def gprof():
    global GPROF
    if GPROF is None:
        tot=B+'/pz/_tutto.wav'
        if not os.path.exists(tot):
            names=[n for n in ATOMI];[pulisci(n) for n in names];open(B+'/pz/l.txt','w').write(''.join(f"file '{B}/pz/{n}.wav'\n" for n in names))
            run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'/pz/l.txt','-c','copy',tot])
        GPROF=gain(tot)
    return GPROF
def pulisci(n):
    o=f'{B}/pz/{n}.wav'
    if not os.path.exists(o):
        run(['ffmpeg','-v','error','-y','-i',f'{B}/pz/{n}_raw.wav','-af','highpass=f=80,afftdn=nr=8:nf=-40,aresample=48000','-c:a','pcm_s16le',o])
    return o
def prof(nome,pages,lits,notes=(),dim_end=None):
    """pages: [(src,key)] ; lits: [(src,key,i)] ; notes: [(src,src_end,testo)]"""
    pd=PDUR(nome);dur=LEAD+pd+TAIL;pulisci(nome)
    tp=[(LEAD+ptime(nome,s),k) for s,k in pages];tp[0]=(0.0,tp[0][1])
    layers=[]
    ends=[tp[i+1][0] for i in range(len(tp)-1)]+[dur]
    for i,(t,k) in enumerate(tp[1:],1):layers.append(L(page(k),t-0.2,ends[i],fi=0.35))
    for j,(s,k,i) in enumerate(lits):
        t=LEAD+ptime(nome,s)
        # fine: prossimo evento sulla stessa pagina o cambio pagina
        tend=dur
        for pt,pk in tp:
            if pt>t+0.01 and pk!=k:tend=min(tend,pt-0.0);break
        for (s2,k2,i2) in lits[j+1:]:
            if k2==k:tend=min(tend,LEAD+ptime(nome,s2)); break
        layers.append(L(litlayer(k,i),t-0.1,tend,fi=0.25))
    for (a,b,txt) in notes:
        im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((72,925,1362,990),16,fill=NOTTE);d.text((104,936),txt,font=F('bold',34),fill=BIANCO)
        layers.append(L(save(im,'nota_'+re.sub(r'\W','',txt)[:12]),LEAD+ptime(nome,a),LEAD+ptime(nome,b),fi=0.3,fo=0.3))
    aud=[dict(path=SUONI+'trans.wav',t0=0,db=-9,af=',afade=t=out:st=0.25:d=0.6'),dict(path=pulisci(nome),t0=LEAD,db=gprof())]
    pref=nome_pref(nome)
    render_scene(pref,dur,base=page(pages[0][1]),layers=layers,cam=f'{B}/pz/{nome}_cam.mp4',cam_lead=LEAD,audios=aud,dip='white',fin=0.45,fout=0.35)
    aggiungi(nome,pref,dur)
def vaud(nome,t0,db=None):
    p,_=voce(nome);return dict(path=p,t0=t0,db=gain(p) if db is None else db)
def titolo_scena(n):
    im=blue_title(n,ARG[n-1]);pref=nome_pref(f'TIT{n}')
    render_scene(pref,3.4,bgvideo=BG,layers=[L(save(im,f'tit{n}'),0.25,fi=0.5)],audios=[dict(path=SUONI+'titolo.wav',t0=0.3,db=-4)],dip=(11,21,48) and '0x0B1530',fin=0.4,fout=0.4)
    aggiungi(f'T{n}',pref,3.4)
# ---- approfondimento (fondo bianco, righe che entrano con la voce) ----
def approf(n,titolo,rows):
    nome=f'A{n}_APPROF';fr,d=frasi_tempi(nome);dur=1.0+d+1.2
    base=Image.new('RGBA',(W,H),(255,255,255,255));bd=ImageDraw.Draw(base);logo(base,64,36,210)
    bd.text((CX,138),'APPROFONDIMENTO',font=F('xbold',28),fill=BLU)
    ty=178
    for ln in wrap_rich(bd,titolo,72,1700,('titolo','titolo')):
        bd.text((CX,ty),' '.join(w for w,_,_ in ln),font=F('titolo',72),fill=NOTTE);ty+=84
    bd.rectangle((CX,ty+4,CX+110,ty+10),fill=NOTTE);bd.line((CX,1018,1848,1018),fill=(226,231,240),width=2)
    bd.text((CX,1034),'PSICOLOGIA',font=F('xbold',22),fill=BLU)
    nr=len(rows);avail=1000-(ty+50);rh=min(150,avail//nr-18);y=ty+50;layers=[]
    for k,(chip,txt,si) in enumerate(rows):
        im=Image.new('RGBA',(W,H),(0,0,0,0));shadow(im,(CX,y,1848,y+rh),r=22,blur=18,alpha=45);dd=ImageDraw.Draw(im)
        dd.rounded_rectangle((CX,y,1848,y+rh),22,fill=(255,255,255),outline=(214,221,233),width=2)
        cw=int(tw(dd,chip,F('titolo',44)))+60;dd.rounded_rectangle((CX+22,y+rh//2-42,CX+22+cw,y+rh//2+42),16,fill=GIALLO)
        dd.text((CX+22+30,y+rh//2-28),chip,font=F('titolo',44),fill=NOTTE)
        ls=wrap_rich(dd,txt,38,1848-(CX+22+cw+40)-30)
        draw_rich(dd,CX+22+cw+40,y+rh//2-len(ls)*26,ls,52,NOTTE)
        t0=1.0+fr_t(fr,si,nome)
        layers.append(L(save(im,f'ap{n}_{k}'),t0,fi=0.4,up=34));y+=rh+18
    pref=nome_pref(f'AP{n}')
    aud=[dict(path=SUONI+'trans.wav',t0=0,db=-9,af=',afade=t=out:st=0.25:d=0.6'),vaud(nome,1.0)]
    render_scene(pref,dur,base=save(base,f'apbase{n}'),layers=layers,audios=aud,dip='white')
    aggiungi(f'AP{n}',pref,dur)
def fr_t(fr_tempi,si,nome):
    return fr_tempi[0][si] if isinstance(fr_tempi,tuple) else fr_tempi[si]
