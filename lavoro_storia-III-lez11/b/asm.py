#!/usr/bin/env python3
# Montaggio della lezione: pezzi -> work/seg/*.mkv -> lista -> codifica finale (finale_a_pezzi.py)
import os,sys,json,math,subprocess,re,glob,shutil
sys.path.insert(0,'/home/user/w/b')
import numpy as np
import piano,gfx,gfx2,gfxA,cuts,align
W='/home/user/w';WK=W+'/work';SEG=WK+'/seg';PNG=WK+'/png';PH=WK+'/ph';VOX=WK+'/vox'
KIT='/home/user/Lezioni/kit'
for d in (SEG,PNG,PH,VOX,WK+'/vp'): os.makedirs(d,exist_ok=True)
FPS=30
def sh(c,**k): return subprocess.run(c,capture_output=True,text=True,**k)
def ffm(a):
    r=subprocess.run(['ffmpeg','-nostats','-v','error','-y']+a,capture_output=True,text=True)
    if r.returncode: raise SystemExit('ffmpeg: '+r.stderr[-1500:]+'\n'+' '.join(a)[:600])
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def qd(t): return math.ceil(t*FPS-1e-6)/FPS
FORCE=set(os.environ.get('FORCE','').split(','))
# ---------------------------------------------------------------- PNG
def render(items,transparent=False):
    """items: {nome: html} -> PNG in WK/png; rende solo i mancanti"""
    L=[]
    for n,h in items.items():
        p=f'{PNG}/{n}.png'
        if os.path.exists(p) and n not in FORCE and 'png' not in FORCE: continue
        if transparent: h=h.replace('</style>','html,body{background:transparent!important}</style>',1)
        open(f'{PNG}/{n}.html','w').write(h); L.append(dict(html=f'{PNG}/{n}.html',png=p,transparent=transparent))
    if L:
        json.dump(L,open(f'{PNG}/_l.json','w')); r=subprocess.run(['node',W+'/b/render.js',f'{PNG}/_l.json'],capture_output=True,text=True)
        if r.returncode: raise SystemExit(r.stderr)
        for l in r.stdout.splitlines():
            if 'fs=' in l and int(re.search(r'fs=(\d+)',l).group(1))<38: print('ATTENZIONE font',l)
# ---------------------------------------------------------------- fondo scuro animato
def bg_dark():
    f=WK+'/bg_dark.mkv'
    if os.path.exists(f): return f
    w,h=480,270; yy,xx=np.mgrid[0:h,0:w]; N=600
    blobs=[(0.25,0.3,0.55,(40,90,180)),(0.75,0.7,0.6,(30,60,150)),(0.55,0.15,0.4,(70,110,200))]
    p=subprocess.Popen(['ffmpeg','-nostats','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=1920:1080:flags=bicubic','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
    base=np.array([11,21,48],float)
    for i in range(N):
        a=2*math.pi*i/N; img=np.tile(base,(h,w,1))
        for k,(bx,by,r,c) in enumerate(blobs):
            cx=(bx+0.12*math.sin(a*(k+1)+k))*w; cy=(by+0.14*math.cos(a*(k+1)*1.0+2*k))*h
            d=((xx-cx)/(r*w*0.5))**2+((yy-cy)/(r*h*0.7))**2; g=np.exp(-d*1.4)*0.55
            img+=g[...,None]*np.array(c,float)*0.55
        p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); return f
def mask():
    from PIL import Image,ImageDraw
    f=WK+'/mask.png'
    if not os.path.exists(f):
        m=Image.new('L',(412*4,308*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,412*4-1,308*4-1),radius=18*4,fill=255); m.resize((412,308),Image.LANCZOS).save(f)
    return f
# ---------------------------------------------------------------- audio
def kore(name):
    """voce Kore normalizzata a -16 LUFS, 48 kHz stereo, dissolvenze 30 ms. Se manca: silenzio segnaposto."""
    src=f'{VOX}/{name}.wav'; out=f'{WK}/vp/{name}.wav'
    if os.path.exists(src):
        if not os.path.exists(out) or os.path.getmtime(out)<os.path.getmtime(src) or name in FORCE:
            d=dur(src)
            ffm(['-i',src,'-af',f'loudnorm=I=-16:TP=-1.5:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.035','-ar','48000','-ac','2',out])
        return out,True
    v=[x for x in json.load(open(W+'/pub/testi_voci.json')) if x['nome']==name][0]
    d=len(v['testo'].split())/2.4; out=f'{PH}/{name}.wav'
    if not os.path.exists(out): ffm(['-f','lavfi','-i',f'anullsrc=r=48000:cl=stereo','-t',f'{d:.2f}',out])
    return out,False
def testo(name): return [x for x in json.load(open(W+'/pub/testi_voci.json')) if x['nome']==name][0]['testo']
def mix(parts,total,out):
    """parts: [(wav, offset_s, gain_db)] -> wav stereo 48k lungo esattamente total"""
    a=[];fc=[]
    for i,(p,o,g) in enumerate(parts):
        a+=['-i',p]; fc.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(o*1000)}|{int(o*1000)},volume={g}dB[a{i}]')
    fc.append(''.join(f'[a{i}]' for i in range(len(parts)))+f'amix=inputs={len(parts)}:normalize=0:duration=longest,apad,atrim=0:{total:.4f}[o]')
    ffm(a+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','-ac','2',out])
    return out
JT=KIT+'/suoni/'
# ---------------------------------------------------------------- composizione
def states_video(states,total,name,bg=False):
    """video denso 30 fps dagli stati (una immagine per tratto), con il fondo scuro animato se bg"""
    out=f'{SEG}/{name}_st.mkv'; parts=[]; B=bg_dark() if bg else None
    for i,(p,t) in enumerate(states):
        t1=states[i+1][1] if i+1<len(states) else total; d=max(round((t1-t)*FPS),1)/FPS
        f=f'{SEG}/{name}_st{i}.mkv'
        if bg:
            ffm(['-ss',f'{t%20:.3f}','-stream_loop','-1','-i',B,'-loop','1','-framerate','30','-t',f'{d:.4f}','-i',p,'-filter_complex','[0:v]fps=30,format=yuv420p[b];[1:v]format=rgba[s];[b][s]overlay=0:0:shortest=1,format=yuv420p[v]','-map','[v]','-t',f'{d:.4f}','-c:v','libx264','-preset','ultrafast','-crf','12','-r','30',f])
        else:
            ffm(['-loop','1','-framerate','30','-t',f'{d:.4f}','-i',p,'-vf','format=yuv420p','-c:v','libx264','-preset','ultrafast','-crf','12','-r','30',f])
        parts.append(f)
    open(f'{SEG}/{name}_st.txt','w').write(''.join(f"file '{f}'\n" for f in parts))
    ffm(['-f','concat','-safe','0','-i',f'{SEG}/{name}_st.txt','-c','copy',out])
    for f in parts: os.remove(f)
    return out
def lastframe(seg,out):
    ffm(['-sseof','-0.12','-i',seg,'-frames:v','1','-update','1',out])
def compose(name,states,total,audio,cam=None,bg=False,prev=None,rgba=False):
    out=f'{SEG}/{name}.mkv'
    if os.path.exists(out) and name not in FORCE: return out
    total=qd(total); sv=states_video(states,total,name,bg)
    inp=['-i',sv]; n=1; fc=[]; cur='[0:v]'
    if cam:
        inp+=['-i',cam,'-loop','1','-framerate','30','-t',f'{total:.3f}','-i',mask()]; ci=n; mi=n+1; n+=2
        fc.append(f'[{ci}:v]format=rgba[c];[{mi}:v]format=gray[m];[c][m]alphamerge[cm];{cur}[cm]overlay=1428:148:shortest=1[cc]'); cur='[cc]'
    if prev:
        inp+=['-loop','1','-framerate','30','-t','0.4','-i',prev]; pi=n; n+=1
        fc.append(f'[{pi}:v]format=rgba,fade=t=out:st=0:d=0.3:alpha=1[pv];{cur}format=rgba[mm];[mm][pv]overlay=0:0:eof_action=pass[pp]'); cur='[pp]'
    inp+=['-i',audio]; ai=n
    fc.append(f'{cur}format=yuv420p[v]')
    ffm(inp+['-filter_complex',';'.join(fc),'-map','[v]','-map',f'{ai}:a','-t',f'{total:.4f}','-r','30','-c:v','libx264','-preset','ultrafast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',out])
    os.remove(sv)
    return out
TL=[]   # (nome, file, durata)
def registra(name,f):
    d=dur(f); TL.append((name,f,d)); lastframe(f,f'{SEG}/{name}_last.png'); return f'{SEG}/{name}_last.png'
PREV=[None]
def finisci(name,f): PREV[0]=registra(name,f)
# ---------------------------------------------------------------- pezzi
def seg_kit(name,mp4):
    out=f'{SEG}/{name}.mkv'
    if not os.path.exists(out) or name in FORCE:
        vf='fps=30,format=yuv420p'; inp=['-i',mp4]; extra=[]
        if PREV[0]:
            inp+=['-loop','1','-framerate','30','-t','0.4','-i',PREV[0]]
            fc=f'[0:v]fps=30,format=rgba[s];[1:v]format=rgba,fade=t=out:st=0:d=0.3:alpha=1[p];[s][p]overlay=0:0:eof_action=pass,format=yuv420p[v]'
            ffm(inp+['-filter_complex',fc,'-map','[v]','-map','0:a','-c:v','libx264','-preset','ultrafast','-crf','14','-c:a','pcm_s16le','-ar','48000','-ac','2',out])
        else:
            ffm(inp+['-vf',vf,'-c:v','libx264','-preset','ultrafast','-crf','14','-c:a','pcm_s16le','-ar','48000','-ac','2',out])
    finisci(name,out)
def clip_docente(p):
    n,arg,a,b,sl=[x for x in piano.PEZZI if x[0]==p][0]; iv=cuts.tutti_cache()[p]; out=f'{WK}/cl_{p}.mkv'
    if not os.path.exists(out) or p in FORCE:
        parts=[]
        for i,(x,y) in enumerate(iv):
            f=f'{WK}/cl_{p}_{i}.mkv'; d=y-x
            ffm(['-ss',f'{x:.4f}','-i',WK+'/cam.mp4','-ss',f'{x:.4f}','-i',WK+'/doc.wav','-t',f'{d:.4f}','-map','0:v','-map','1:a','-af',f'afade=t=in:d=0.012,afade=t=out:st={max(0,d-0.012):.4f}:d=0.012','-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','2',f])
            parts.append(f)
        open(f'{WK}/cl_{p}.txt','w').write(''.join(f"file '{f}'\n" for f in parts))
        ffm(['-f','concat','-safe','0','-i',f'{WK}/cl_{p}.txt','-c','copy',out])
        for f in parts: os.remove(f)
    return out,iv
def seg_docente(p):
    n,arg,a,b,sl=[x for x in piano.PEZZI if x[0]==p][0]
    cl,iv=clip_docente(p); d=dur(cl); items={};states=[]
    for sid,t0,t1 in sl:
        if sid=='cover':
            items['cover_light']=gfx2.cover(False); states.append((f'{PNG}/cover_light.png',0.0)); continue
        tit,keys,tt,kw=piano.SL[sid]
        for st in ['x']+list(range(len(keys))):
            h=open(f'{W}/b/png/{sid}_{st}.html').read(); items[f'{sid}_{st}']=h
    render(items)
    for sid,t0,t1 in sl:
        if sid=='cover': continue
        tit,keys,tt,kw=piano.SL[sid]; s0=cuts.mappa_t(iv,t0) if states else 0.0
        states.append((f'{PNG}/{sid}_x.png',0.0 if not states else s0))
        for i,on in enumerate(tt):
            if t0<=on<t1: states.append((f'{PNG}/{sid}_{i}.png',cuts.mappa_t(iv,on)))
    states.sort(key=lambda x:x[1])
    # istantaneo duplicato
    ded=[]
    for s in states:
        if ded and abs(ded[-1][1]-s[1])<1/FPS: ded[-1]=s
        else: ded.append(s)
    au=mix([(cl,0,0),(JT+'trans.wav',0,0)],d,f'{SEG}/{p}.wav') if False else None
    # audio: voce del docente (dal clip) + trans
    ffm(['-i',cl,'-vn','-ac','2','-ar','48000',f'{SEG}/{p}_voce.wav'])
    mix([(f'{SEG}/{p}_voce.wav',0,0),(JT+'trans.wav',0,0)],d,f'{SEG}/{p}.wav')
    out=compose(p,ded,d,f'{SEG}/{p}.wav',cam=cl,prev=PREV[0])
    finisci(p,out)

def finalize(name,states,total,parts,bg=True,rgba=True):
    total=qd(total); au=mix(parts,total,f'{SEG}/{name}.wav')
    states=sorted(states,key=lambda x:x[1]); ded=[]
    for p_,t in states:
        if ded and abs(ded[-1][1]-t)<1/FPS: ded[-1]=(p_,t)
        else: ded.append((p_,t))
    ded[0]=(ded[0][0],0.0)
    out=compose(name,ded,total,au,bg=bg,prev=PREV[0],rgba=rgba)
    finisci(name,out)
def vdur(v): return dur(kore(v)[0])
def S(name): return f'{PNG}/{name}.png'
# ----- schermi (cifre) per pillole e ripassi finali
SCH={
'R1':["Alla fine del Trecento l'Italia supera pestilenze e carestie.","Nasce una grande fiducia nelle capacità umane: l'uomo al centro.","Si supera il sapere tradizionale delle istituzioni ecclesiastiche.","Gli intellettuali coniano il termine Medioevo, cioè «età di mezzo».","La cultura laica nasce in Italia: borghesia mercantile e capitali."],
'R2':["La pace di Lodi (1454) garantisce circa cinquant'anni di stabilità.","Il mecenatismo: i signori finanziano letterati, scienziati e artisti.","Le humanae litterae: discipline classiche incentrate sull'uomo.","Pico della Mirandola: l'uomo è artefice del proprio destino.","La filologia: scienza del controllo critico dei testi antichi.","Lorenzo Valla dimostra che la Donazione di Costantino è un falso."],
'R3':["Il Rinascimento (XV e XVI secolo) è il culmine dell'Umanesimo.","L'artista diventa un intellettuale riconosciuto.","La prospettiva usa regole matematiche e geometriche per rappresentare lo spazio.","Le città ideali, come Pienza: ordine, simmetria, funzionalità.","Copernico: il Sole al centro. Vesalio: osservazione diretta del corpo umano.","Machiavelli, Il Principe (1513): la politica si slega dalla morale religiosa."],
'R4':["La cultura circola in università, corti e accademie.","Gutenberg: i caratteri mobili permettono migliaia di copie.","Aldo Manuzio, a Venezia, inventa il libro tascabile.","La cultura diventa più laica e indipendente dai dogmi religiosi.","Donne di cultura e di potere: Isotta Nogarola, Sofonisba Anguissola, Isabella d'Este.","Per la maggior parte delle donne: inferiorità e sottomissione."],
'RF1':["L'Italia supera la crisi del Trecento e nasce la fiducia nelle capacità umane.","Si coniano il termine Medioevo e l'idea di una rinascita, con una cultura laica che parte dall'Italia."],
'RF2':["La pace di Lodi e il mecenatismo sostengono la cultura.","Humanae litterae e Pico della Mirandola: l'uomo al centro.","La filologia di Petrarca, Bracciolini e Valla ritorna alle fonti originali."],
'RF3':["L'artista diventa intellettuale e nasce la prospettiva.","Nascono le città ideali.","Copernico, Vesalio e Machiavelli rinnovano la scienza e la politica."],
'RF4':["Università, corti e accademie diffondono il sapere.","Gutenberg e Aldo Manuzio rivoluzionano il libro.","Le donne di cultura e di potere restano eccezioni in una condizione di inferiorità."],
}
GLOS=[("Umanesimo","Movimento culturale che mette al centro dell'universo l'essere umano e la natura."),
("Rinascimento","Movimento del XV e XVI secolo, il culmine dell'Umanesimo."),
("Humanae litterae","Discipline classiche incentrate sull'uomo: letteratura, grammatica, retorica, storia, filosofia."),
("Filologia","La scienza del controllo critico dei testi."),
("Mecenatismo","I signori finanziano letterati, scienziati e artisti per celebrare la propria grandezza."),
("Prospettiva","Regole matematiche e geometriche per rappresentare lo spazio tridimensionale."),
("Modello geocentrico","La Terra è al centro dell'universo."),
("Modello eliocentrico","La Terra ruota intorno al Sole."),
("Caratteri mobili","Tecnica di stampa che permette di produrre migliaia di copie."),
("Donazione di Costantino","Documento usato dalla Chiesa per il potere temporale, dimostrato falso da Lorenzo Valla.")]
COMPITI=["Spiega in quale contesto storico, economico e politico si sviluppano l'Umanesimo e il Rinascimento in Italia tra il XIV e il XV secolo, soffermandoti sul ruolo della borghesia mercantile, della pace di Lodi (1454) e del fenomeno del mecenatismo nelle corti signorili.",
"Analizza la nuova visione antropocentrica dell'Umanesimo attraverso lo studio delle humanae litterae e il pensiero di Pico della Mirandola, illustrando poi la nascita e il metodo della filologia (con particolare riferimento a Petrarca, Bracciolini e alla dimostrazione di Lorenzo Valla sulla Donazione di Costantino).",
"Illustra le principali innovazioni introdotte nel Rinascimento in ambito artistico, scientifico e politico, soffermandoti sulla tecnica della prospettiva e sul nuovo ruolo dell'artista, sulle scoperte di Copernico e Vesalio e sulla fondazione del pensiero politico moderno operata da Niccolò Machiavelli.",
"Descrivi i fattori che favoriscono la diffusione della cultura rinascimentale, spiegando l'impatto dell'invenzione della stampa a caratteri mobili di Gutenberg e del mercato editoriale di Aldo Manuzio, e analizza infine la condizione femminile dell'epoca confrontando le figure d'élite nelle corti con la realtà della maggioranza delle donne."]
def sent(t,colon=False):
    return [s.strip() for s in re.split(r'(?<=[.!?:])\s+' if colon else r'(?<=[.!?])\s+',t) if s.strip()]
# ----- costruttori dei pezzi
def b_cover():
    vd=vdur('BENVENUTO'); vo=0.9; sn=sent(testo('BENVENUTO'))
    anc=["Il primo: una","Il secondo: l'Umanesimo,","Il terzo: il Rinascimento,","Il quarto: la diffusione"]
    st=align.starts('BENVENUTO',anc); items={f'cover_d{k}':gfx2.cover(True,k) for k in range(5)}; render(items,True)
    states=[(S('cover_d0'),0)]+[(S(f'cover_d{k+1}'),vo+max(0,st[k])) for k in range(4)]
    finalize('COVER_VOCE',states,vo+vd+1.0,[(kore('BENVENUTO')[0],vo,0),(JT+'trans.wav',0,0)])
def b_titolo(n):
    v=f'T{n}'; vd=vdur(v); t=piano.ARG[n-1][1]; render({f'T{n}':gfx2.titolo(n,t)},True)
    finalize(f'T{n}',[(S(f'T{n}'),0)],max(2.72,0.6+vd)+0.5,[(JT+'titolo.wav',0,0),(kore(v)[0],0.6,0)])
def b_approf(n):
    v=f'A{n}'; vd=vdur(v); sn=sent(testo(v)); st=align.starts(v,sn,vd)
    items={f'A{n}_{k}':gfxA.A(n,k) for k in range(len(sn))}; render(items,True); vo=0.8
    states=[(S(f'A{n}_0'),0)]+[(S(f'A{n}_{k}'),vo+st[k]) for k in range(1,len(sn))]
    finalize(f'A{n}',states,vo+vd+1.0,[(kore(v)[0],vo,0),(JT+'trans.wav',0,0)])
def b_ripasso(n):
    v=f'R{n}'; vd=vdur(v); sn=sent(testo(v)); lines=SCH[v]; st=align.starts(v,sn[1:],vd); tit=piano.ARG[n-1][1]; vo=1.2
    items={f'R{n}_{k}':gfx2.righe(f'RIPASSO · ARGOMENTO {n}',tit,lines,None if k<0 else k) for k in range(-1,len(lines))}
    items={('R%d_x'%n if k.endswith('_-1') else k):h for k,h in items.items()}; render(items,True)
    states=[(S(f'R{n}_x'),0)]+[(S(f'R{n}_{k}'),vo+st[k]) for k in range(len(lines))]
    finalize(f'R{n}',states,vo+vd+1.0,[(JT+'repaso.wav',0,0),(kore(v)[0],vo,0)])
def b_quiz(n):
    v=f'QV{n}'; vd=vdur(v); t=piano.ARG[n-1][1]; render({f'Q{n}':gfx2.quiz(n,t)},True); vo=3.9
    finalize(f'Q{n}',[(S(f'Q{n}'),0)],vo+vd+0.7,[(JT+'quiz.wav',0.5,0),(kore(v)[0],vo,0)])
def b_glossario():
    v='GLOSSARIO'; vd=vdur(v); st=align.starts(v,[t for t,d in GLOS],vd); vo=0.8
    items={f'G_{k}':gfx2.glossario(GLOS,k) for k in range(-1,len(GLOS))}; items['G_x']=items.pop('G_-1'); render(items,True)
    states=[(S('G_x'),0)]+[(S(f'G_{k}'),vo+st[k]) for k in range(len(GLOS))]
    finalize('GLOSSARIO',states,vo+vd+1.2,[(kore(v)[0],vo,0),(JT+'trans.wav',0,0)])
def b_rf0():
    vd=vdur('RF0'); render({'RF0':gfx2.semplice('RIPASSO','Ripasso finale')},True)
    finalize('RF0',[(S('RF0'),0)],0.8+vd+0.6,[(kore('RF0')[0],0.8,0),(JT+'trans.wav',0,0)])
def b_rf(n):
    v=f'RF{n}'; vd=vdur(v); sn=sent(testo(v),True); lines=SCH[v]; vo=0.7
    # frasi che aprono le righe = le ultime len(lines) frasi
    st=align.starts(v,sn[-len(lines):],vd); tit=piano.ARG[n-1][1]
    items={f'RF{n}_{k}':gfx2.righe(f'RIPASSO FINALE · ARGOMENTO {n}',tit,lines,k,top=330,fs=48) for k in range(len(lines))}; items[f'RF{n}_x']=gfx2.righe(f'RIPASSO FINALE · ARGOMENTO {n}',tit,lines,None,fs=48); render(items,True)
    states=[(S(f'RF{n}_x'),0)]+[(S(f'RF{n}_{k}'),vo+st[k]) for k in range(len(lines))]
    finalize(f'RF{n}',states,vo+vd+1.0,[(kore(v)[0],vo,0),(JT+'trans.wav',0,0)])
def b_mappa():
    v='MF'; vd=vdur(v); vo=0.8
    anc=["Che cosa sono","nell'Umanesimo, dalla fine","che riscopre i","e trova in essi","nel Rinascimento, dal","che vede un","in particolare pittura","si diffonde grazie","inventata da Gutenberg","che stampa la"]
    st=align.starts(v,anc,vd); st[0]=min(st[0],0.0)+0.0
    items={f'MF_{k}':gfx2.mappa(k) for k in range(1,11)}; items['MF_fine']=gfx2.mappa(10,True); render(items,False)
    states=[(S(f'MF_{k+1}'),vo+(0 if k==0 else st[k])) for k in range(10)]
    # lo stato acceso dell'ultimo nodo dura fino alla fine della voce; poi mappa intera ferma 4 s
    states.append((S('MF_fine'),vo+vd+0.3))
    finalize('MF',states,vo+vd+0.3+4.0,[(kore(v)[0],vo,0),(JT+'trans.wav',0,0)],bg=False,rgba=False)
def b_ver():
    v='VER'; vd=vdur(v); render({'VER':gfx2.semplice('VERIFICA DI SBARRAMENTO','Verifica finale','Dieci domande · per continuare serve almeno l\'80%')},True)
    finalize('VER',[(S('VER'),0)],3.9+vd+0.7,[(JT+'quiz.wav',0.5,0),(kore(v)[0],3.9,0)])
def b_compiti_intro():
    render({'CI':gfx2.semplice('STORIA','Compiti')},True)
    ffm(['-i',JT+'finale.wav','-af','afade=t=out:st=2.7:d=0.8','-t','3.5','-ar','48000','-ac','2',f'{SEG}/ci_j.wav'])
    finalize('COMPITI_INTRO',[(S('CI'),0)],3.5,[(f'{SEG}/ci_j.wav',0,0)])
def b_compiti():
    v='COMPITI'; vd=vdur(v); vo=0.6
    st=align.starts(v,["Primo compito. Spiega","Secondo compito. Analizza","Terzo compito. Illustra","Quarto compito. Descrivi","Svolgi i compiti qui"],vd)
    items={f'CP_{k}':gfx2.compiti(COMPITI,k) for k in range(4)}; items['CP_f']=gfx2.compiti(COMPITI,0,True); render(items,True)
    states=[(S('CP_0'),0)]+[(S(f'CP_{k}'),vo+st[k]) for k in range(1,4)]+[(S('CP_f'),vo+st[4])]
    finalize('COMPITI',states,vo+vd+1.5,[(kore(v)[0],vo,0),(JT+'trans.wav',0,0)])
def main():
    cuts.tutti_cache()
    seg_kit('SIGLA',KIT+'/sigle/Sigla_Storia_15s.mp4')
    b_cover(); seg_docente('P0')
    arg_pieces={1:['P1a','A','P1b'],2:['P2a','A','P2b'],3:['P3a','A','P3b'],4:['P4a','A','P4b']}
    for n in (1,2,3,4):
        b_titolo(n)
        for p in arg_pieces[n]:
            if p=='A': b_approf(n)
            else: seg_docente(p)
        b_ripasso(n); b_quiz(n)
    b_glossario(); b_rf0()
    for n in (1,2,3,4): b_rf(n)
    b_mappa(); b_ver()
    seg_kit('SIGLA_FINALE',KIT+'/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
    b_compiti_intro(); b_compiti()
    t=0;tl=[]
    for n,f,d in TL: tl.append([n,round(t,3),round(d,3)]); t+=d
    json.dump(tl,open(WK+'/timeline_Parte1.json','w'),indent=1)
    open(WK+'/lista.txt','w').write(''.join(f"file '{f}'\n" for n,f,d in TL))
    print('totale',round(t,1),'s',round(t/60,2),'min')
    for n,s,d in tl: print(f'{n:14s} {int(s//60)}:{s%60:05.2f} {d:6.1f}')
if __name__=='__main__': main()
