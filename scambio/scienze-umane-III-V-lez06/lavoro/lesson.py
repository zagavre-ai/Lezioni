import sys, os, json, bisect, subprocess
sys.path.insert(0,'/home/user/work/build')
from common import *
from engine import *
from design import *
from content import *
VOX='/home/user/work/vox'
SEGS=json.load(open('/home/user/work/tr/lez.json'))
TXT={v['nome']:v['testo'] for v in json.load(open('/home/user/work/build/testi_voci.json'))}
SND='/home/user/work/snd/'
LEAD=0.9; TAIL=0.4
_J={}
def jingle(n):
    if n not in _J: _J[n]=load_wav(SND+n+'.wav')
    return _J[n]
class Voice:
    def __init__(s,name):
        s.name=name; s.text=TXT[name]; p=f'{VOX}/{name}.wav'
        s.real=os.path.exists(p)
        if s.real:
            x=load_wav(p); 
            # taglia silenzi di testa/coda e normalizza
            a=np.abs(x).max(1); idx=np.where(a>0.01)[0]
            if len(idx): x=x[max(idx[0]-int(.03*SR),0):idx[-1]+int(.05*SR)]
            pk=np.abs(x).max(); x=x/pk*0.7 if pk>0 else x
            s.x=fade(x,0.03,0.04); s.dur=len(x)/SR
        else:
            s.dur=len(s.text.split())/2.4+0.4; s.x=np.zeros((int(s.dur*SR),2),np.float32)
        s._w=None
    def words(s):
        if s._w is None:
            f=f'{WORK}/asr_{s.name}.json'
            if not os.path.exists(f) and s.real:
                import trascrivi_vox; trascrivi_vox.run(f'{VOX}/{s.name}.wav',f)
            s._w=json.load(open(f)) if os.path.exists(f) else None
        return s._w
    def at(s,snippet):
        """tempo (s) nella voce dell'inizio di snippet"""
        tw_=s.text.split(); sn=snippet.split()
        # indice parola nel testo
        norm=lambda w:re.sub(r'\W','',w.lower())
        tn=[norm(w) for w in tw_]; sn_=[norm(w) for w in sn]
        idx=0
        for i in range(len(tn)-len(sn_)+1):
            if tn[i:i+len(sn_)]==sn_: idx=i;break
        else: raise ValueError((s.name,snippet))
        w=s.words() if s.real else None
        if w:
            k=min(int(round(idx*len(w)/len(tn))),len(w)-1)
            # affina cercando la parola vicina
            for dk in (0,1,-1,2,-2,3,-3):
                j=k+dk
                if 0<=j<len(w) and norm(w[j][1])==sn_[0]: k=j;break
            return max(w[k][0]-0.15,0)
        return s.dur*idx/len(tn)
import re
def voice_audio(v,t0,buf):
    place(buf,v.x,t0)
def mkbuf(dur): return np.zeros((frames(dur)*1600,2),np.float32)
def trans_in(buf,t=0.0):
    x=jingle('trans')[:int(0.9*SR)]; place(buf,fade(x,0,0.3),t,0.9)
PAGE={}
def page(k):
    if k not in PAGE: PAGE[k]=len(PAGE)+2
    return PAGE[k]
TL=[]  # timeline (nome, inizio, durata)
def scene_done(sc,t): TL.append((sc.name,t,sc.dur)); return t+sc.dur
# ---------- scene
def cover(shown,cam):
    im=rgba(); d=ImageDraw.Draw(im)
    d.text((110,120),'SCIENZE UMANE',font=font('x',42),fill=YEL)
    f=font('t',110); y=190
    for l in wrap(d,TITOLO,f,1250): d.text((110,y),l,font=f,fill=WHITE); y+=122
    y=max(y+30,600)
    items=['Le scienze umane di fronte alla religione','Origini e forme delle religioni',"L'origine del male e i riti",'Gli elementi della pratica religiosa']
    for i,t in enumerate(items):
        if i<shown:
            d.ellipse((110,y+8,150,y+48),fill=YEL); ctext(d,130,y+9,str(i+1),font('x',30),NAVY)
            d.text((175,y),t,font=font('b',42),fill=WHITE); y+=70
    if cam: camcol(im,None,True)
    return im
def build_cover():
    v=Voice('BENVENUTO'); dur=LEAD+v.dur+TAIL+0.4
    ev=[LEAD+v.at(s) for s in ('Primo:','Secondo:','Terzo:','Quarto:')]
    def r(t): return cover(sum(1 for e in ev if t>=e-0.001),False)
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD)
    return Scene('C',dur,r,ev,bg='blue',audio=buf)
def build_intro():
    iv=Intervals(0.45,128.4,SEGS); dur=LEAD+iv.len+0.5
    sc=Scene('I',dur,lambda t:cover(4,t>=LEAD),[LEAD],bg='blue',cam=iv,cam_start=LEAD,anim=False)
    buf=mkbuf(dur); trans_in(buf); place(buf,TEACH(iv),LEAD); sc.audio=buf; return sc
_TA=None
def teach_audio():
    global _TA
    if _TA is None:
        f=f'{WORK}/teacher.wav'
        if not os.path.exists(f):
            sh(['ffmpeg','-v','error','-y','-i',SRC,'-vn','-af','highpass=f=80,afftdn=nr=7:nf=-45:tn=0','-ac','2','-ar','48000',f])
        _TA=load_wav(f)
    return _TA
def TEACH(iv):
    ta=teach_audio(); parts=[]
    for a,b in iv.k:
        x=ta[int(round(a*SR)):int(round(b*SR))].copy(); parts.append(fade(x,0.004,0.004))
    return np.concatenate(parts)
def build_titolo(k,titolo):
    dur=LEAD+2.72+0.35
    def r(t): return title_card(None,titolo,small=f'ARGOMENTO {k}')
    buf=mkbuf(dur); trans_in(buf); place(buf,jingle('titolo'),LEAD,0.9)
    return Scene(f'T{k}',dur,r,[],bg='blue',audio=buf)
def build_teacher(k,a):
    iv=Intervals(a['t0'],a['t1'],SEGS); dur=LEAD+iv.len+0.5
    ev=[(LEAD+iv.out(t),s,c) for t,s,c in a['seq']]
    ev=[(max(t,LEAD) if i else 0.0,s,c) for i,(t,s,c) in enumerate(ev)]
    # fino al LEAD la prima slide senza cam
    times=[0.0]+[t for t,_,_ in ev]
    keys=[e[0] for e in ev]
    def r(t):
        i=max(bisect.bisect_right(keys,t+1e-6)-1,0)
        _,s,c=ev[i]
        sl=SL[s]; return slide_frame(sl['title'],sl['cards'],c,sl['kw'],page(s),t>=LEAD)
    first=ev[0][1]
    sc=Scene(f'L{k}',dur,r,[LEAD]+[t for t,_,_ in ev],bg='white',cam=iv,cam_start=LEAD)
    buf=mkbuf(dur); trans_in(buf); place(buf,TEACH(iv),LEAD); sc.audio=buf; return sc
# ---------- tiles (approfondimenti)
def tiles_frame(title,tag,tiles,arrows,t,foot=None,pg=0):
    im=white(); d=ImageDraw.Draw(im)
    d.text((100,46),tag.upper(),font=font('x',32),fill=(201,150,0))
    tf=font('t',64); d.text((100,90),title,font=tf,fill=BLUE)
    fs=36
    geo=[]
    for tl in tiles:
        hd=font('x',40); bd=font('m',fs)
        bl=wrap(d,tl['body'],bd,tl['w']-50) if tl.get('body') else []
        hl=wrap(d,tl['head'],hd,tl['w']-50)
        h=len(hl)*52+len(bl)*(fs+10)+44
        geo.append((tl['x'],tl['y'],tl['w'],max(h,tl.get('h',0)),hl,bl))
    for ar in arrows:
        a,b=ar; 
        if t<tiles[b]['t']: continue
        al=min(max((t-tiles[b]['t'])/0.25,0),1)
        x0,y0,w0,h0,_,_=geo[a]; x1,y1,w1,h1,_,_=geo[b]
        L=rgba(); ld=ImageDraw.Draw(L)
        if abs(y0-y1)<20: p0=(x0+w0+8,y0+h0//2); p1=(x1-8,y1+h1//2)
        else: p0=(x0+w0//2,y0+h0+8); p1=(x1+w1//2,y1-8)
        ld.line([p0,p1],fill=NAVY+(255,),width=6)
        import math
        ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0])
        ld.polygon([p1,(p1[0]-26*math.cos(ang-.4),p1[1]-26*math.sin(ang-.4)),(p1[0]-26*math.cos(ang+.4),p1[1]-26*math.sin(ang+.4))],fill=NAVY+(255,))
        im.alpha_composite(alpha_mul(L,al))
    for tl,(x,y,w,h,hl,bl) in zip(tiles,geo):
        if t<tl['t']: continue
        al=min(max((t-tl['t'])/0.25,0),1)
        L=rgba(); shadow(L,(x,y,x+w,y+h),r=20,blur=10,off=(0,6),alpha=50); ld=ImageDraw.Draw(L)
        c=tl['color']; hot=tl.get('hot',False)
        ld.rounded_rectangle((x,y,x+w,y+h),20,fill=c[0],outline=YEL if hot else c[1],width=8 if hot else 5)
        yy=y+20
        for l in hl: ld.text((x+25,yy),l,font=font('x',40),fill=NAVY); yy+=52
        for l in bl: ld.text((x+25,yy),l,font=font('m',fs),fill=NAVY); yy+=fs+10
        im.alpha_composite(alpha_mul(L,al))
    if foot and t>=foot['t']:
        al=min(max((t-foot['t'])/0.25,0),1); L=rgba(); ld=ImageDraw.Draw(L)
        ls=wrap(ld,foot['text'],font('b',36),1560); h=len(ls)*46+40
        y=foot['y']; ld.rounded_rectangle((100,y,1820,y+h),20,fill=(11,21,48,255))
        for i,l in enumerate(ls): ld.text((140,y+20+i*46),l,font=font('b',36),fill=WHITE)
        im.alpha_composite(alpha_mul(L,al))
    if pg: footer(im,pg)
    return im
def tiles_scene(name,vname,title,tiles_spec,arrows,foot=None,pg=0):
    v=Voice(vname); dur=LEAD+v.dur+TAIL+0.3
    tiles=[]
    for ts in tiles_spec:
        t=dict(ts); t['t']=LEAD+v.at(ts['anchor']); tiles.append(t)
    f=None
    if foot: f=dict(foot); f['t']=LEAD+v.at(foot['anchor'])
    # tessera «accesa» mentre la voce la dice
    ev=[t['t'] for t in tiles]+([f['t']] if f else [])
    def r(t):
        tl2=[]
        for i,x in enumerate(tiles):
            y=dict(x); nxt=tiles[i+1]['t'] if i+1<len(tiles) else (f['t'] if f else dur)
            y['hot']= x['t']<=t<nxt-0.0 and t>=x['t']; tl2.append(y)
        return tiles_frame(title,'Approfondimento',tl2,arrows,t,f,pg)
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD)
    return Scene(name,dur,r,ev,bg='white',audio=buf)
def tspec(rows):
    out=[]
    for x,y,w,h,head,body,col,anc in rows: out.append(dict(x=x,y=y,w=w,h=h,head=head,body=body,color=col,anchor=anc))
    return out
def build_approf(k):
    pg=page(f'A{k}')
    if k==1:
        T=tspec([(100,230,830,260,'Dimensione intellettuale','credenze in entità soprannaturali e spiegazioni sull\'origine del mondo',STRAW,'Prima: la dimensione'),
          (990,230,830,260,'Dimensione etica','scelta di stili di vita e rispetto delle regole divine',MINT,'Seconda: la dimensione'),
          (100,520,830,260,'Dimensione sociale e pubblica','senso di appartenenza a una comunità, partecipazione a riti e feste',SKY,'Terza: la dimensione'),
          (990,520,830,260,'Dimensione psicologica','conforto, speranza ed emozioni profonde, fino all\'estasi mistica',LILAC,'Quarta: la dimensione')])
        foot=dict(text="Indagini teologiche: dall'interno di una fede. Analisi scientifiche: specialisti laici, metodo oggettivo e documentato.",y=830,anchor='Le indagini teologiche')
        return tiles_scene('A1','A1_APPROF','Le quattro dimensioni della religione',T,[],foot,pg)
    if k==2:
        T=tspec([(100,300,540,420,'Paleolitico','le sepolture, con offerte funerarie, utensili e ornamenti',SKY,'Le sepolture'),
          (690,300,540,420,'Paleolitico superiore','pitture rupestri e statuette di divinità femminili, le Veneri',SKY,'Nel Paleolitico superiore'),
          (1280,300,540,420,'Epoca neolitica','monumenti megalitici: menhir, dolmen e cromlech',SKY,'Più tardi')])
        foot=dict(text='Funzioni funerarie, astronomiche o di orientamento: segni di una complessa organizzazione sociale.',y=800,anchor='Sono grandi strutture')
        return tiles_scene('A2','A2_APPROF','Le tracce preistoriche della religione',T,[(0,1),(1,2)],foot,pg)
    if k==3:
        T=tspec([(100,300,540,300,'1 · Separazione','distacco dalla condizione precedente',PEACH,'Prima fase'),
          (690,300,540,300,'2 · Transizione','fase liminale: momento intermedio di sospensione',SKY,'Seconda fase'),
          (1280,300,540,300,'3 · Reintegrazione','ingresso ufficiale nella nuova condizione comunitaria',MINT,'Terza fase'),
          (100,680,830,230,'Riti di iniziazione','ingresso in una comunità ristretta o passaggio all\'età adulta',STRAW,'Tra i riti'),
          (990,680,830,230,'Riti funebri','elaborare il lutto, dare conforto ai vivi, socializzare la perdita',LILAC,'I riti funebri')])
        return tiles_scene('A3','A3_APPROF','I tre passaggi di Arnold van Gennep',T,[(0,1),(1,2)],None,pg)
    T=tspec([(560,230,800,170,'Lo sciamano','intermediario tra mondo sensibile e soprannaturale',PEACH,'Chi è lo sciamano'),
      (100,470,420,260,'Proteggere','il gruppo, comunicando con gli spiriti',STRAW,'Le sue funzioni'),
      (570,470,420,260,'Curare','le malattie',STRAW,'curare le malattie'),
      (1040,470,350,260,'Profetizzare','fare profezie',STRAW,'fare profezie'),
      (1440,470,380,260,'Accompagnare','le anime dei defunti',STRAW,'accompagnare le anime')])
    foot=dict(text='Seduta sciamanica: travestimenti, danze, canti e tamburi. Lo sciamano raggiunge l\'estasi, o trance, e interagisce con le entità spirituali.',y=800,anchor='Il suo rito')
    return tiles_scene('A4','A4_APPROF','Lo sciamano e la seduta sciamanica',T,[(0,1),(0,2),(0,3),(0,4)],foot,pg)
# ---------- mappe
def build_map(k,final=False):
    m=MAPS[k-1]; spec=MapSpec(m['title'],m['spec']); v=Voice(f'M{k}_MAPPA')
    HOLD=4.0; dur=LEAD+v.dur+TAIL+HOLD
    nodes=m['spec']; ts=[(n['id'],LEAD+v.at(n['anchor'])) for n in nodes]
    # il titolo-domanda è letto per primo: la prima radice compare con la voce
    ts[0]=(ts[0][0],LEAD+0.2)
    endv=LEAD+v.dur+0.2
    pg=page(f'M{k}')
    ev=[t for _,t in ts]+[endv]
    def r(t):
        shown={i for i,tt in ts if t>=tt-1e-6}; act=None
        for j,(i,tt) in enumerate(ts):
            nt=ts[j+1][1] if j+1<len(ts) else endv
            if tt<=t<nt: act=i
        if t>=endv: act=None
        return draw_map(spec,shown,act,pg)
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD); [place(buf,fade(jingle('trans')[:int(1.2*SR)],0,0.3),LEAD+v.dur+TAIL+o,1.0) for o in (0.2,2.4)]
    return Scene(f'M{k}',dur,r,ev,bg='white',audio=buf)
def build_pill(k):
    tit,lines=PILLE[f'P{k}']; v=Voice(f'P{k}_PILLOLA'); 
    st=['Uno:','Due:','Tre:','Quattro:','Cinque:','Sei:']
    t0=3.0
    dur=t0+v.dur+TAIL+0.4
    ev=[t0+v.at(s) for s in st]
    def r(t):
        lit=sum(1 for e in ev if t>=e-1e-6)-1
        return lines_card(tit,lines,lit,fs=42,tag='Ripasso',ytop=240)
    buf=mkbuf(dur); place(buf,jingle('repaso'),0.0,0.9); place(buf,v.x,t0)
    return Scene(f'P{k}',dur,r,ev+[0.0],bg='blue',audio=buf,anim=True)
def build_quiz(k,titolo):
    dur=4.4
    def r(t):
        im=rgba(); d=ImageDraw.Draw(im)
        ctext(d,W/2,260,'QUIZ',font('x',60),YEL); ctext(d,W/2,350,titolo,font('t',84),WHITE) if len(titolo)<34 else None
        if len(titolo)>=34:
            f=font('t',76); y=340
            for l in wrap(d,titolo,f,1500): ctext(d,W/2,y,l,f,WHITE); y+=88
        ctext(d,W/2,640,'5 domande: per continuare serve almeno l\'80% di risposte giuste',font('m',44),(210,222,250))
        return im
    buf=mkbuf(dur); place(buf,jingle('quiz'),0.5)
    return Scene(f'Q{k}',dur,r,[],bg='blue',audio=buf)
def build_gloss():
    v=Voice('GLOSSARIO'); dur=LEAD+v.dur+TAIL+0.4
    names=[g[0] for g in GLOS]
    anchors=['Sacro:','Profano:','Animismo:','Politeismo:','Monoteismo:','Antropomorfismo:','Rito:','Rito di passaggio:','Segno:','Simbolo:','Sciamano:']
    ts=[LEAD+v.at(a) for a in anchors]; ts[0]=LEAD+0.6
    pages=[(0,3),(3,6),(6,9),(9,11)]
    pg0=page('G')
    def r(t):
        i=max(sum(1 for e in ts if t>=e-1e-6)-1,0)
        p=[q for q in pages if q[0]<=i<q[1]][0]
        cards=[f'{GLOS[j][0]}: {GLOS[j][1]}' for j in range(*p)]
        return slide_frame('Glossario',cards,i-p[0],None,pg0+pages.index(p) if False else pg0,False)
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD)
    return Scene('G',dur,r,ts,bg='white',audio=buf)
def build_ripasso():
    v=Voice('RIPASSO_FINALE'); dur=LEAD+v.dur+TAIL+0.4
    st=['Primo argomento','Secondo argomento','Terzo argomento','Quarto argomento']
    ts=[LEAD+v.at(s) for s in st]; ts[0]=LEAD+0.5
    lines=['1 · Le scienze umane di fronte alla religione: quattro dimensioni, quattro discipline','2 · Origini e forme delle religioni: il sacro, le tracce preistoriche, animismo, politeismo, monoteismo',"3 · L'origine del male e i riti: il male, il genere di Dio, i riti di passaggio",'4 · Gli elementi della pratica religiosa: segni e simboli, oggetti rituali, ministri del culto, sciamano']
    def r(t):
        lit=sum(1 for e in ts if t>=e-1e-6)-1
        return lines_card('Ripasso finale',lines,lit,fs=44,tag='Argomento per argomento',ytop=260)
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD)
    return Scene('R',dur,r,ts,bg='blue',audio=buf)
def build_mapfinal():
    v=Voice('MAPPA_FINALE'); HOLD=4.0
    an=['Rivediamo','le scienze umane di fronte','origini e forme','i riti;','gli elementi']
    ts=[LEAD+0.3,LEAD+v.at('le scienze umane di fronte'),LEAD+v.at('origini e forme'),LEAD+v.at('i riti'),LEAD+v.at('gli elementi della')]
    # ogni mappa resta almeno 4 s
    tt=[ts[1]]; 
    ms=[ts[1],ts[2],ts[3],ts[4]]
    for i in range(1,4): ms[i]=max(ms[i],ms[i-1]+HOLD)
    dur=ms[3]+HOLD+0.6
    pgs=[page(f'M{k}') for k in range(1,5)]
    def r(t):
        k=max(sum(1 for e in ms if t>=e-1e-6)-1,0)
        if t<ms[0]:
            im=rgba(); d=ImageDraw.Draw(im); ctext(d,W/2,400,'Mappa finale della lezione',font('t',96),WHITE); return im
        m=MAPS[k]; return draw_map(MapSpec(m['title'],m['spec']),{n['id'] for n in m['spec']},None,pgs[k]).convert('RGBA')
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD)
    [place(buf,fade(jingle('trans')[:int(1.2*SR)],0,0.3),dur-o,1.0) for o in (3.6,1.6)]
    ms2=[0.0]+ms
    return Scene('MF',dur,r,ms,bg='white',audio=buf)  # sfondo bianco; il frame iniziale è blu pieno (vedi sotto)
def build_verifica():
    v=Voice('VERIFICA'); dur=3.9+v.dur+TAIL+0.5
    def r(t):
        im=rgba(); d=ImageDraw.Draw(im)
        ctext(d,W/2,230,'VERIFICA DI SBARRAMENTO',font('x',58),YEL); ctext(d,W/2,330,'Dieci domande',font('t',110),WHITE)
        ctext(d,W/2,540,'Per proseguire serve almeno l\'80% di risposte giuste',font('m',46),(210,222,250)); return im
    buf=mkbuf(dur); place(buf,jingle('quiz'),0.5); place(buf,v.x,3.9)
    return Scene('V',dur,r,[],bg='blue',audio=buf)
def build_compiti_intro():
    dur=3.5
    def r(t):
        im=rgba(); d=ImageDraw.Draw(im); ctext(d,W/2,380,'Compiti',font('t',150),WHITE); return im
    buf=mkbuf(dur); place(buf,jingle('titolo'),0.3,0.9)
    return Scene('K',dur,r,[],bg='blue',audio=buf)
def build_compiti():
    v=Voice('COMPITI'); dur=LEAD+v.dur+TAIL+0.5
    C=json.load(open('/home/user/work/build/compiti.json'))['esercizi']
    anc=['Primo compito','Secondo compito','Terzo compito','Quarto compito','Svolgi i compiti']
    ts=[LEAD+v.at(a) for a in anc]; ts[0]=LEAD+0.1
    last='Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti'
    def r(t):
        k=max(sum(1 for e in ts if t>=e-1e-6)-1,0)
        im=rgba(); d=ImageDraw.Draw(im)
        txt=C[k]['testo'] if k<4 else last
        head=f'Compito {k+1}' if k<4 else 'Consegna'
        d.text((210,110),head.upper(),font=font('x',40),fill=YEL)
        fs=44; ff=font('m',fs); ls=wrap(d,txt,ff,1380); h=len(ls)*(fs+16)+60
        y=210; d.rounded_rectangle((190,y,1730,y+h),24,fill=WHITE,outline=YEL,width=8); d.ellipse((218,y+28,242,y+52),fill=YEL)
        for i,l in enumerate(ls): d.text((270,y+30+i*(fs+16)),l,font=ff,fill=NAVY)
        assert y+h<H-60,(k,y+h)
        return im
    buf=mkbuf(dur); trans_in(buf); place(buf,v.x,LEAD)
    return Scene('KC',dur,r,ts,bg='blue',audio=buf)
def clip_scene(name,path):
    d=f'{WORK}/{name}'; v=d+'.mp4'; wv=d+'.wav'
    if not os.path.exists(v+'.ok'):
        sh(['ffmpeg','-v','error','-y','-i',path,'-vf','fps=30,scale=1920:1080,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-g','60','-video_track_timescale','30000',v])
        x=load_wav(path); n=int(round(len(x)/1600))*1600; x=x[:n] if len(x)>=n else np.pad(x,((0,n-len(x)),(0,0)))
        save_wav(wv,x); open(v+'.ok','w').write('1')
    dur=float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]).stdout)
    return v,wv,dur
def init_pages():
    PAGE.clear(); n=2
    for k,a in enumerate(ARG,1):
        seen=[]
        for _,s,_ in a['seq']:
            if s not in seen: seen.append(s)
        for s in seen: PAGE[s]=n; n+=1
        for key in (f'A{k}',f'M{k}'): PAGE[key]=n; n+=1
    PAGE['G']=n
init_pages()
