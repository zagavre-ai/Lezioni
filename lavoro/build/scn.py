from comp import *
from html_t import *
from content import *
import voci as VC
FORCE=os.environ.get('FORCE','')
PAGE=[0]; PAGES=[]   # pagine bianche per la dispensa: (png finale)
def newpage(): PAGE[0]+=1; return PAGE[0]
G=lambda n: n  # gain
VG=1.0
TOPICS=["Introduzione all'antropologia","Gli ambiti di indagine dell'antropologia","La cultura e la sua trasformazione","L'antropologia sul campo"]
SEC=lambda k: '%02d · %s'%(k,TOPICS[k-1])
def vnorm(name, script):
    """voce Kore normalizzata a -16 LUFS se esiste, altrimenti segnaposto"""
    f,d,real=voice(name,script)
    if real:
        g=f.replace('.wav','_n.wav')
        if not os.path.exists(g): ff(['-i',f,'-af','loudnorm=I=-16:TP=-1.5:LRA=7','-ar','48000','-c:a','pcm_s16le',g])
        return g, dur(g), True
    return f,d,False
prev={'png':None}
def finish(name, total, mkv, tl_name=None):
    png=f'{OUT}/{name}_last.png'; last_frame(mkv,png); prev['png']=png
    return dict(name=name,mkv=mkv,dur=total,tl=tl_name)
def need(name): 
    f=f'{OUT}/{name}.mkv'
    return (not os.path.exists(f)) or FORCE=='1'
TRANS=SND+'/trans.wav'
def dk_shot(body,path,extra=''):
    shot('<div class="dk" style="position:absolute;inset:0">%s</div>'%body,path,transparent=True,extra_css='body{color:#fff}'+extra)
# ---------------- schede scure
def dark_lines_png(tag,title,lines,active,path,size=44,top=360,title_size=76):
    b=LG+'<div class="dtag" style="top:190px">%s</div><div class="dtit" style="top:240px;font-size:%dpx">%s</div>'%(esc(tag),title_size,esc(title))
    b+='<div style="position:absolute;left:120px;top:%dpx;width:1680px">'%top
    for i,l in enumerate(lines):
        on=(active==i); op=1 if (on or active is None) else 0.45
        b+='<div style="display:flex;align-items:flex-start;margin-bottom:20px;opacity:%s"><div style="width:22px;height:22px;border-radius:50%%;margin:20px 28px 0 0;flex:none;background:%s"></div><div style="font-size:%dpx;line-height:1.38;font-weight:%d;color:%s">%s</div></div>'%(op,'#FFE600' if on else '#7F93BF',size,700 if on else 500,'#FFE600' if on else '#fff',l)
    b+='</div>'
    dk_shot(b,path)
def scene_dark_lines(name, tag, title, lines, vname, cues, jingle=None, tail=1.6, lead=2.4, tsize=44, top=360, title_size=76, trans=True, jat=0.5):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
    f,d,real=vnorm(vname,VC.V[vname]); ct=cue_times(VC.V[vname],cues,d,f if real else None)
    total=lead+d+tail; sts=[]
    for k in range(len(lines)+1):
        p=f'{OUT}/{name}_s{k}.png'; dark_lines_png(tag,title,lines,None if k==0 else k-1,p,tsize,top,title_size)
        sts.append((p,0 if k==0 else lead+ct[k-1]-0.1))
    sts=[(p,t) for p,t in sts]
    sts=[(sts[0][0],0)]+sts[1:] if True else sts
    lay=states_video(sts,total,f'{OUT}/{name}_l.mov',alpha=True)
    ev=[(f,lead,VG,0,0)]
    if trans: ev.append((trans_short() if lead<2 else TRANS,0,0.5,0,0))
    if jingle: ev.append((SND+'/'+jingle,jat,0.5,0,0))
    mk=compose(name,total,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=ev)
    return finish(name,total,mk)
def scene_title(name,k):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','T%d'%k)
    p=f'{OUT}/{name}.png'
    dk_shot(LG+'<div class="dtag" style="top:330px">ARGOMENTO %d</div><div class="dtit" style="top:390px;font-size:96px;width:1500px">%s</div><div style="position:absolute;left:120px;top:%dpx;width:140px;height:10px;background:#FFE600;border-radius:5px"></div>'%(k,esc(TOPICS[k-1]),400+ (230 if len(TOPICS[k-1])>26 else 120)),p)
    lay=states_video([(p,0)],4.0,f'{OUT}/{name}_l.mov',alpha=True)
    mk=compose(name,4.0,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=[(TRANS,0,0.5,0,0),(SND+'/titolo.wav',0.5,0.6,0,0)])
    return finish(name,4.0,mk,'T%d'%k)
def scene_quiz(name,k,label,sub):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv',name)
    p=f'{OUT}/{name}.png'
    dk_shot(LG+'<div class="dtag" style="top:330px">%s</div><div class="dtit" style="top:390px;font-size:96px">%s</div><div style="position:absolute;left:120px;top:640px;font-size:44px;font-weight:600;color:#C9D6F2;width:1500px;line-height:1.35">%s</div>'%(esc(label),esc(sub[0]),esc(sub[1])),p)
    lay=states_video([(p,0)],4.0,f'{OUT}/{name}_l.mov',alpha=True)
    mk=compose(name,4.0,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=[(SND+'/quiz.wav',0.5,0.6,0,0)])
    return finish(name,4.0,mk,name)
# ---------------- prof con slide
def slide_png(blk,si,page,active,path,cam=True,nostack=False):
    s=SL[blk][si]; sec=s.get('sec') or None
    body=cards_html(s['cards'],active,top=340 if len(s['title'])<30 else 340)
    html_=frame_white(sec_for(blk), s['title'], page, body, cam=cam, kw=s['kw'][:5])
    r=shot(html_,path,check=CHK)
    if r[1]>965: print('!!! OVERFLOW',blk,si,r)
    return path
def sec_for(blk):
    return {'D1':SEC(1),'D2':SEC(1),'D3':SEC(2),'D4':SEC(3),'D5':SEC(4)}[blk]
def trans_short():
    p=B+'/trans_short.wav'
    if not os.path.exists(p): ff(['-i',SND+'/trans.wav','-t','0.8','-af','afade=t=out:st=0.45:d=0.35','-c:a','pcm_s16le',p])
    return p
def scene_prof(name, blk, trans_ev=True, lead=0.8, cover=None):
    d0=D[blk]; a=d0['a']-lead; total=d0['b']-a
    if not need(name): 
        return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','D'+blk[1:])
    sts=[]; T0=a
    for si,s in enumerate(SL[blk]):
        page=newpage(); 
        t0=0 if si==0 else s['t0']-T0
        ev=[(0,None)]+[(t-T0,i) for t,i in s['acts']]
        # stati: tutte spente, poi una per card
        pngs=[]
        for j,(tt,i) in enumerate(ev):
            p=f'{OUT}/{name}_{si}_{j}.png'; slide_png(blk,si,page,i,p); pngs.append((p,tt if j else t0))
        # il primo stato di ogni slide parte da t0; gli altri ai tempi delle card (mai prima di t0)
        pngs=[(p,max(t,t0)) if j else (p,t0) for j,(p,t) in enumerate(pngs)]
        sts+=pngs; PAGES.append((pngs[-1][0],page))
    sts[0]=(sts[0][0],0)
    # tempi crescenti
    clean=[];lastt=-1
    for p,t in sts:
        if t<=lastt: t=lastt+0.05
        clean.append((p,t)); lastt=t
    bg=states_video(clean,total,f'{OUT}/{name}_bg.mp4',fade=0.25)
    ev=[(PROF_WAV,lead,1.0,d0['a'],total-lead)]
    if trans_ev: ev.append((trans_short(),0,0.5,0,0))
    mk=compose(name,total,bg,cam=(a,total),prevpng=prev['png'],events=ev)
    return finish(name,total,mk,'D'+blk[1:])
# ---------------- cover, argomenti
def cover_png(path,cam):
    body=LG+'<div class="rule"></div><div class="rule b"></div><div class="sec">SCIENZE UMANE · VIDEOLEZIONE</div>'
    body+='<div class="title" style="font-size:80px;line-height:1.04;top:200px;width:1300px">%s</div><div class="bar" style="top:408px"></div>'%esc(TITOLO)
    body+='<div style="position:absolute;left:80px;top:470px;width:1180px;background:#F6F9FD;border:2px solid #E3E8F0;border-radius:22px;padding:26px 36px;box-shadow:0 10px 30px rgba(60,72,100,.10)"><div style="font-weight:700;font-size:22px;letter-spacing:.16em;color:#2060AF;margin-bottom:12px">ARGOMENTI</div><ul style="list-style:none;font-size:34px;line-height:1.5;font-weight:600">'+''.join('<li><span style="color:#2060AF">●</span>&nbsp; %s</li>'%esc(t) for t in TOPICS)+'</ul></div>'
    if cam: body+='<div class="cam"></div><div class="band"><div class="n">%s</div><div class="r">%s</div></div>'%(FASCIA_NOME,FASCIA_RUOLO)
    body+='<div class="foot" style="left:80px">%s</div><div class="foot" style="right:80px">Pagina 1</div>'%MATERIA
    shot(body,path)
def scene_cover_kore(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
    f,d,real=vnorm('A0_BENVENUTO',VC.V['A0_BENVENUTO']); total=0.9+d+1.0
    p=f'{OUT}/{name}.png'; cover_png(p,False); PAGE[0]=1; PAGES.append((p,1))
    bg=states_video([(p,0)],total,f'{OUT}/{name}_bg.mp4')
    mk=compose(name,total,bg,prevpng=prev['png'],events=[(f,0.9,VG,0,0),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk)
def scene_intro_prof(name):
    d0=D['D0']; lead=0.8; a=d0['a']-lead; total=d0['b']-a
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','D0')
    p=f'{OUT}/{name}.png'; cover_png(p,True)
    bg=states_video([(p,0)],total,f'{OUT}/{name}_bg.mp4')
    mk=compose(name,total,bg,cam=(max(0,a),total),prevpng=prev['png'],events=[(PROF_WAV,lead,1.0,d0['a'],total-lead),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk,'D0')
def scene_argomenti(name):
    cues=['Primo argomento','Secondo','Terzo','Quarto']
    lines=['<b>1</b> &nbsp;'+esc(TOPICS[0]),'<b>2</b> &nbsp;'+esc(TOPICS[1]),'<b>3</b> &nbsp;'+esc(TOPICS[2]),'<b>4</b> &nbsp;'+esc(TOPICS[3])]
    r=scene_dark_lines(name,'DI CHE COSA PARLIAMO','Gli argomenti di oggi',lines,'A1_ARGOMENTI',cues,tail=1.5,lead=1.3,tsize=48,top=420)
    return r
# ---------------- approfondimenti animati (tessere)
def tiles_png(sec,title,tiles,active,page,path,chips=None):
    n=len(tiles); body=''
    cols=2 if n in (2,4) else (3 if n==3 else 3)
    rows=(n+cols-1)//cols; x0=80; w_tot=1760; gap=28; tw=(w_tot-gap*(cols-1))//cols
    y0=330; hmax=620; th=(hmax-gap*(rows-1))//rows if not chips else min(250,(560-gap*(rows-1))//rows)
    for i,t in enumerate(tiles):
        r,c=divmod(i,cols); x=x0+c*(tw+gap); y=y0+r*(th+gap)
        vis=active is None or i<=active
        on=(active==i)
        if not vis: continue
        st='position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:22px;padding:22px 28px;background:#fff;box-shadow:0 10px 30px rgba(60,72,100,.12);border:%s'%(x,y,tw,th,'6px solid #FFE600' if on else '2px solid #E3E8F0')
        big=('<div style="font-family:Bricolage;font-weight:800;font-size:64px;color:#2060AF;line-height:1">%s</div>'%esc(t['big'])) if t.get('big') else ''
        body+='<div style="%s">%s<div style="font-family:Bricolage;font-weight:800;font-size:%dpx;line-height:1.1;margin:%dpx 0 10px">%s</div><div style="font-size:34px;line-height:1.35;font-weight:500">%s</div></div>'%(st,big,40 if not t.get('big') else 38,0 if not t.get('big') else 6,esc(t['h']),esc(t['t']))
    if chips and (active is None or active>=len(tiles)-1):
        body+='<div style="position:absolute;left:80px;top:%dpx;width:1760px">%s</div>'%(y0+rows*(th+gap)+4,''.join('<span style="display:inline-block;background:#FFF2BF;border:3px solid #A66A00;border-radius:16px;font-weight:700;font-size:34px;padding:6px 20px;margin:0 14px 12px 0">%s</span>'%esc(c) for c in chips))
    h=frame_white(sec,title,page,body,cam=False)
    h=h.replace('<div class="sec">','<div class="sec" style="color:#2060AF">',1)
    shot(h,path)
def scene_ap(name,vname,sec,title,tiles,cues,chips=None,tail=1.2,lead=0.9):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
    f,d,real=vnorm(vname,VC.V[vname]); ct=cue_times(VC.V[vname],cues,d,f if real else None)
    total=lead+d+tail; page=newpage(); sts=[]
    for k in range(len(tiles)):
        p=f'{OUT}/{name}_{k}.png'; tiles_png(sec,title,tiles,k,page,p,chips)
        sts.append((p,0 if k==0 else lead+ct[k]-0.15))
    p=f'{OUT}/{name}_all.png'; tiles_png(sec,title,tiles,None,page,p,chips); sts.append((p,total-tail-0.2 if tail>0 else total))
    PAGES.append((p,page))
    clean=[];lt=-1
    for q,t in sts:
        if t<=lt: t=lt+0.05
        clean.append((q,t)); lt=t
    bg=states_video(clean,total,f'{OUT}/{name}_bg.mp4',fade=0.3)
    mk=compose(name,total,bg,prevpng=prev['png'],events=[(f,lead,VG,0,0),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk)
# ---------------- mappe del prof (BES), ramo per ramo
COL={'root':('#FFDCC8','#C8451A'),'kw':('#FFF2BF','#A66A00'),'cel':('#DCEBFA','#2060AF'),'men':('#DFF3E3','#1F8A4C'),'lil':('#EADFF6','#6B34C9')}
def Bx(id,x,y,w,h,text,col,fs=36,parent=None,label=None,lab=None,route=None,ybus=None): return dict(id=id,x=x,y=y,w=w,h=h,text=text,col=col,fs=fs,parent=parent,label=label,lab=lab,route=route,ybus=ybus)
MAPS={
'MAP_T1':dict(title="Che cosa studia l'antropologia?",order=['R','B1','B2','B3','B4','B5'],
 cues=["Che cosa studia l'antropologia","è la disciplina che","analizza le manifestazioni","si interroga sul concetto","l'insieme delle pratiche","il complesso delle soluzioni"],
 boxes=[Bx('R',700,150,520,96,"L'ANTROPOLOGIA",'root',44),
  Bx('B1',60,360,540,250,"la disciplina che studia l'essere umano come elaboratore di cultura",'kw',parent='R',label='è',ybus=300),
  Bx('B2',690,360,540,250,"le manifestazioni culturali dei gruppi umani nel tempo e nello spazio",'kw',parent='R',label='analizza',ybus=300),
  Bx('B3',1320,360,540,170,"concetto di cultura",'kw',parent='R',label='si interroga sul',ybus=300),
  Bx('B4',1000,690,420,300,"l'insieme delle pratiche, dei simboli e delle conoscenze di un gruppo sociale",'cel',34,parent='B3',label='la quale rappresenta',lab=(1590,585),ybus=640),
  Bx('B5',1450,690,410,300,"il complesso delle soluzioni elaborate dai gruppi umani per la sopravvivenza",'cel',34,parent='B3',ybus=640)]),
'MAP_T2':dict(title="Quali sono gli ambiti di indagine dell'antropologia?",order=['R','P1','L1','P2','L2','P3','L3','P4','L4','P5','L5'],
 cues=["Quali sono gli ambiti","L'antropologia della parentela","le relazioni familiari","L'antropologia economica e politica","le attività economiche","L'antropologia della religione","la religiosità e le ritualità","L'antropologia linguistica","il linguaggio e le relazioni","E la paleoantropologia","la vita degli antichi"],
 boxes=[Bx('R',410,130,1100,90,"LE SPECIALIZZAZIONI DELL'ANTROPOLOGIA",'root',44)]+
  [Bx('P%d'%(i+1),60+365*i,390,340,210,t,'kw',34,parent='R',label=('sono' if i==2 else None),lab=(960,290),ybus=330) for i,t in enumerate(["l'antropologia della parentela","l'antropologia economica e politica","l'antropologia della religione","l'antropologia linguistica","la paleoantropologia"])]+
  [Bx('L%d'%(i+1),60+365*i,700,340,300,t,'cel',34,parent='P%d'%(i+1),label=('la quale studia' if i in (0,2,3,4) else 'le quali studiano'),lab=(230+365*i,650)) for i,t in enumerate(["le relazioni familiari nelle diverse società","le attività economiche e le forme politiche delle diverse società","la religiosità e le ritualità dei diversi gruppi umani","il linguaggio e le relazioni tra lingua e cultura","la vita degli antichi ominidi nella preistoria"])]),
'MAP_T3':dict(title="In che modo la cultura si trasforma?",order=['R','M','E1','F1','E2','F2','E3','F3'],
 cues=["In che modo la cultura si trasforma","La cultura è un processo dinamico","L'inculturazione","la trasmissione di tradizioni","L'acculturazione","lo scambio tra gruppi","la socializzazione rovesciata","la trasmissione di conoscenze"],
 boxes=[Bx('R',660,125,600,90,"LA CULTURA",'root',46),
  Bx('M',560,300,800,140,"un processo dinamico soggetto a trasformazioni",'cel',38,parent='R',label='è',lab=(960,262)),
  Bx('E1',60,580,540,130,"inculturazione",'kw',38,parent='M',label=None,ybus=540),
  Bx('E2',690,580,540,130,"acculturazione",'kw',38,parent='M',ybus=540),
  Bx('E3',1320,580,540,130,"socializzazione rovesciata",'kw',38,parent='M',ybus=540),
  Bx('F1',60,775,540,235,"la trasmissione di tradizioni culturali da una generazione all'altra",'cel',34,parent='E1',label='cioè',lab=(330,742)),
  Bx('F2',690,775,540,235,"lo scambio tra gruppi umani diversi",'cel',34,parent='E2',label='cioè',lab=(960,742)),
  Bx('F3',1320,775,540,235,"la trasmissione di conoscenze dalle nuove generazioni a quelle più anziane",'cel',34,parent='E3',label='cioè',lab=(1590,742))],
 extra_label=("le quali avvengono tramite",(960,490))),
'MAP_T4':dict(title="In che cosa consiste l'atteggiamento antropologico?",order=['R','C1','C2','D2','C3','D3','C4','D4'],
 cues=["In che cosa consiste","la capacità di osservare","dal relativismo culturale","la consapevolezza della relatività","dal decentramento","la capacità di cogliere","evitare l'etnocentrismo","la tendenza a interpretare"],
 boxes=[Bx('R',550,125,820,90,"L'ATTEGGIAMENTO ANTROPOLOGICO",'root',40),
  Bx('C1',60,360,420,230,"la capacità di osservare le culture con spirito critico",'kw',36,parent='R',label='è',lab=(270,320),ybus=250),
  Bx('C2',520,360,420,230,"il relativismo culturale",'kw',36,parent='R',label='è caratterizzato da',lab=(960,290),route=[(960,215),(960,330),(730,330),(730,360)]),
  Bx('C3',980,360,420,230,"il decentramento",'kw',36,parent='R',route=[(960,215),(960,330),(1190,330),(1190,360)]),
  Bx('C4',1440,360,420,230,"l'etnocentrismo",'kw',36,parent='R',label='permette di evitare',lab=(1650,320),ybus=250),
  Bx('D2',520,700,420,300,"la consapevolezza della relatività degli usi e dei costumi dei diversi popoli",'cel',34,parent='C2',label='cioè',lab=(730,650)),
  Bx('D3',980,700,420,300,"la capacità di cogliere il punto di vista dell'altro",'cel',34,parent='C3',label='cioè',lab=(1190,650)),
  Bx('D4',1440,700,420,300,"la tendenza a interpretare le altre culture sulla base della propria, ritenuta superiore",'cel',34,parent='C4',label='cioè',lab=(1650,650))]),
}
def map_geom(M):
    bx={b['id']:b for b in M['boxes']}
    for b in M['boxes']:
        b['cx']=b['x']+b['w']//2
    for b in M['boxes']:
        if not b['parent']: b['pts']=None; continue
        p=bx[b['parent']]
        if b['route']: b['pts']=b['route']
        else:
            yb=b['ybus'] or (p['y']+p['h']+(b['y']-p['y']-p['h'])//2)
            pts=[(p['cx'],p['y']+p['h']),(p['cx'],yb),(b['cx'],yb),(b['cx'],b['y'])]
            if p['cx']==b['cx']: pts=[(p['cx'],p['y']+p['h']),(b['cx'],b['y'])]
            b['pts']=pts
        if b['label'] and not b['lab']: b['lab']=(b['cx'],b['y']-48)
    return bx
LEG=[('root','concetto centrale'),('cel','date e sequenze'),('kw','parole chiave'),('men','esempi e opere'),('lil','conseguenze')]
def map_png(key,visible,active,page,path,partial_label=True):
    M=MAPS[key]; bx=map_geom(M)
    h='<div class="logo" style="display:none"></div>'
    h+='<div style="position:absolute;left:60px;top:14px;font-family:Bricolage;font-weight:800;font-size:46px;color:#0B1530"><span style="color:#E8571A">◗</span> %s</div>'%esc(M['title'])
    h+='<div style="position:absolute;right:60px;top:70px;display:flex;gap:20px;font-size:26px;font-weight:600">%s</div>'%''.join('<div style="display:flex;align-items:center;gap:8px"><span style="width:26px;height:22px;border-radius:5px;background:%s;border:3px solid %s;display:inline-block"></span>%s</div>'%(COL[c][0],COL[c][1],esc(t)) for c,t in LEG)
    h+='<div style="position:absolute;left:60px;right:60px;top:108px;height:2px;background:#E3E8F0"></div>'
    svg='<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse" viewBox="0 0 10 10"><path d="M0,0 L10,5 L0,10 z" fill="#0B1530"/></marker></defs>'
    lab=''
    for b in M['boxes']:
        if b['id'] not in visible or not b['pts']: continue
        pts=b['pts']; d='M'+' L'.join('%d,%d'%p for p in pts)
        svg+='<path d="%s" fill="none" stroke="#0B1530" stroke-width="5" stroke-linejoin="round" marker-end="url(#ar)"/>'%d
        if b['label']: lab+='<div style="position:absolute;left:%dpx;top:%dpx;transform:translate(-50%%,-50%%);background:#fff;padding:0 10px;font-size:34px;font-weight:600;color:#0B1530;white-space:nowrap">%s</div>'%(b['lab'][0],b['lab'][1],esc(b['label']))
    svg+='</svg>'
    if M.get('extra_label') and 'E1' in visible: lab+='<div style="position:absolute;left:%dpx;top:%dpx;transform:translate(-50%%,-50%%);background:#fff;padding:0 10px;font-size:34px;font-weight:600;white-space:nowrap">%s</div>'%(M['extra_label'][1][0],M['extra_label'][1][1],esc(M['extra_label'][0]))
    h+=svg+lab
    for b in M['boxes']:
        if b['id'] not in visible: continue
        f,bd=COL[b['col']]
        if active==b['id']: f='#FFE600'
        h+='<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:5px solid %s;border-radius:18px;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 18px;font-size:%dpx;line-height:1.28;font-weight:%d;color:#0B1530">%s</div>'%(b['x'],b['y'],b['w'],b['h'],f,bd,b['fs'],700 if b['col']=='root' else 600,esc(b['text']))
    h+='<div class="foot" style="left:60px;top:1038px">%s</div><div class="foot" style="right:60px;top:1038px">Pagina %d</div>'%(MATERIA,page)
    shot(h,path)
def scene_map(name,key,vname,hold=2.3,lead=0.9):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
    M=MAPS[key]; f,d,real=vnorm(vname,VC.V[vname]); ct=cue_times(VC.V[vname],M['cues'],d,f if real else None)
    ct[0]=0.0; total=lead+d+hold; page=newpage(); sts=[]; vis=[]
    for k,bid in enumerate(M['order']):
        vis.append(bid); p=f'{OUT}/{name}_{k}.png'; map_png(key,list(vis),bid,page,p); sts.append((p,0 if k==0 else lead+ct[k]-0.1))
    p=f'{OUT}/{name}_all.png'; map_png(key,list(vis),None,page,p); sts.append((p,lead+d+0.1)); PAGES.append((p,page))
    # il primo riquadro compare a ~0.3 s
    clean=[];lt=-1
    for q,t in sts:
        if t<=lt: t=lt+0.05
        clean.append((q,t)); lt=t
    bg=states_video(clean,total,f'{OUT}/{name}_bg.mp4',fade=0.3)
    mk=compose(name,total,bg,prevpng=prev['png'],events=[(f,lead,VG,0,0),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk)
# ---------------- pillole, glossario, ripasso, verifica, sigle
PIL={
'PIL_T1':(["Antropologia, dal greco <i>anthropos</i> («uomo») e <i>logos</i> («discorso»).","Studia gli esseri umani in quanto produttori di cultura.","Si sviluppa nell'Ottocento: 1848 Londra, 1855 Parigi, studi di Morgan negli Stati Uniti.","Elaborare una cultura: modificare le condizioni naturali della vita con regole.","Obiettivo: comprendere le risposte ai problemi di sopravvivenza posti dall'ambiente."],
  ["Antropologia viene dal greco","Studia gli esseri umani","Si sviluppa nell'Ottocento","Elaborare una cultura significa","L'obiettivo è comprendere"]),
'PIL_T2':(["Due grandi aree: antropologia fisica e antropologia culturale.","L'antropologia fisica studia l'uomo come essere biologico.","L'antropologia culturale si concentra sulla produzione di cultura.","Specializzazioni: parentela, religione, politica, economia, linguistica, paleoantropologia.","Nuovi indirizzi: antropologia urbana, ambientale, medica e visiva."],
  ["L'antropologia si divide","L'antropologia fisica studia","L'antropologia culturale si concentra","Le specializzazioni sono","I nuovi indirizzi sono"]),
'PIL_T3':(["1871: Edward Burnett Tylor dà la prima definizione scientifica di cultura.","Non esistono popoli privi di cultura.","La cultura non è innata: si trasmette e si apprende.","Trasmissione verticale, orizzontale o ascendente.","Il caso di Victor: l'essere umano ha bisogno di cultura e socializzazione."],
  ["Nel milleottocentosettantuno","Non esistono popoli","La cultura non è innata","La trasmissione può essere","Il caso di Victor"]),
'PIL_T4':(["L'antropologia sul campo si basa su esperienza diretta e osservazione.","Non esistono regole fisse né manuali rigidi.","Le relazioni si fondano su fiducia e sensibilità reciproca.","Il ricercatore non è mai neutrale: genere, età e nazionalità contano.","Il posizionamento influenza accesso alle informazioni e dialogo interculturale."],
  ["L'antropologia sul campo si basa","Non esistono regole fisse","Le relazioni si fondano","Il ricercatore non è mai neutrale","Il posizionamento influenza"]),
}
def scene_pillola(name,key,k):
    lines,cues=PIL[key]
    return scene_dark_lines(name,'RIPASSO','Pillola · '+TOPICS[k-1],lines,key,cues,jingle='repaso.wav',tail=1.6,lead=2.6,tsize=42,top=400,title_size=64)
GLOS=[("Antropologia","la scienza dell'uomo, che lo studia in quanto produttore di cultura.","Antropologia la scienza"),
("Cultura","l'insieme di conoscenze, credenze, arte, morale, diritto, costume e di ogni altra capacità o abitudine acquisita dall'uomo in quanto membro di una società.","Cultura l'insieme di conoscenze"),
("Etnografia","la descrizione dei comportamenti sociali e culturali di un gruppo umano, basata sulla convivenza prolungata del ricercatore sul posto.","Etnografia la descrizione"),
("Antropologia fisica","studia l'uomo come essere biologico nel tempo e nello spazio.","Antropologia fisica studia"),
("Antropologia culturale","chiamata etnologia in Francia e antropologia sociale in Gran Bretagna, si concentra sulla produzione di cultura.","Antropologia culturale chiamata"),
("Paleoantropologia","studia la vita degli antichi ominidi nella preistoria.","Paleoantropologia studia"),
("Inculturazione","la trasmissione di tradizioni culturali da una generazione all'altra.","Inculturazione la trasmissione"),
("Acculturazione","lo scambio tra gruppi umani diversi.","Acculturazione lo scambio"),
("Socializzazione rovesciata","la trasmissione di conoscenze dalle nuove generazioni a quelle più anziane.","Socializzazione rovesciata la trasmissione"),
("Relativismo culturale","la consapevolezza della relatività degli usi e dei costumi dei diversi popoli.","Relativismo culturale la consapevolezza"),
("Etnocentrismo","la tendenza a interpretare le altre culture sulla base della propria, ritenuta superiore.","Etnocentrismo la tendenza"),
("Posizionamento","il modo in cui il ricercatore vede il mondo e viene percepito dalla comunità ospitante.","Posizionamento il modo")]
def glos_png(i,path):
    t,dfn,_=GLOS[i]
    b=LG+'<div class="dtag" style="top:190px">GLOSSARIO · %d DI %d</div>'%(i+1,len(GLOS))
    b+='<div class="dtit" style="top:300px;font-size:92px;color:#FFE600">%s</div><div style="position:absolute;left:120px;top:470px;width:1620px;font-size:52px;line-height:1.35;font-weight:600">%s</div>'%(esc(t),esc(dfn[0].upper()+dfn[1:]))
    dk_shot(b,path)
def scene_glossario(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','G')
    f,d,real=vnorm('GLOSSARIO',VC.V['GLOSSARIO']); lead=1.4
    ct=cue_times(VC.V['GLOSSARIO'],[g[2] for g in GLOS],d,f if real else None); total=lead+d+1.2
    sts=[]
    for i in range(len(GLOS)):
        p=f'{OUT}/{name}_{i}.png'; glos_png(i,p); sts.append((p,0 if i==0 else lead+ct[i]-0.2))
    lay=states_video(sts,total,f'{OUT}/{name}_l.mov',alpha=True,fade=0.25)
    mk=compose(name,total,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=[(f,lead,VG,0,0),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk,'G')
def scene_ripasso(name):
    lines=['<b>%s</b>'%esc(TOPICS[0])+' — la scienza dell\'uomo come produttore di cultura','<b>%s</b>'%esc(TOPICS[1])+' — antropologia fisica e culturale, specializzazioni e nuovi indirizzi','<b>%s</b>'%esc(TOPICS[2])+' — la definizione di Tylor e i tre modi di trasmettere la cultura','<b>%s</b>'%esc(TOPICS[3])+' — osservazione diretta e ricercatore mai neutrale','<b>Ora tocca a te:</b> la verifica finale']
    cues=['Primo argomento','Secondo argomento','Terzo argomento','Quarto argomento','Ora tocca a te']
    r=scene_dark_lines(name,'RIPASSO FINALE','Che cosa abbiamo visto',lines,'RIPASSO_FINALE',cues,jingle='repaso.wav',tail=1.4,lead=2.6,tsize=38,top=380,title_size=70)
    r['tl']='R'; return r
def scene_verifica(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','V')
    p=f'{OUT}/{name}.png'
    dk_shot(LG+'<div class="dtag" style="top:330px">ORA TOCCA A TE</div><div class="dtit" style="top:390px;font-size:96px">Verifica finale</div><div style="position:absolute;left:120px;top:640px;font-size:44px;font-weight:600;color:#C9D6F2;width:1500px;line-height:1.35">10 domande · per continuare serve almeno l\'80%</div>',p)
    lay=states_video([(p,0)],4.0,f'{OUT}/{name}_l.mov',alpha=True)
    mk=compose(name,4.0,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=[(SND+'/quiz.wav',0.5,0.6,0,0)])
    return finish(name,4.0,mk,'V')
def scene_sigla(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
    sg=B+'/Sigla_Scienze_umane_15s.mp4'
    p=f'{OUT}/{name}.png'
    dk_shot(LG.replace('class="logo"','class="logo" style="left:760px;top:330px;height:230px"')+'<div class="dtit" style="top:640px;left:0;width:1920px;text-align:center;font-size:110px">SCIENZE UMANE</div>',p)
    lay=states_video([(p,0)],15.0,f'{OUT}/{name}_l.mov',alpha=True)
    aud=B+'/sigla_aud.wav'
    if not os.path.exists(aud): ff(['-i',REPO+'/kit/sigle/Sigla_Storia_15s.mp4','-vn','-c:a','pcm_s16le','-ar','48000',aud])
    if os.path.exists(sg):
        ff(['-i',sg,'-vf','scale=1920:1080,fps=30','-c:v','libx264','-preset','ultrafast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','2',f'{OUT}/{name}.mkv']); mk=f'{OUT}/{name}.mkv'
    else:
        mk=compose(name,15.0,('loop',dark_loop()),layer=lay,events=[(aud,0,1.0,0,0)])
    return finish(name,15.0,mk)
def scene_finale(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
    ff(['-i',REPO+'/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4','-vf','scale=1920:1080,fps=30','-c:v','libx264','-preset','ultrafast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','2',f'{OUT}/{name}.mkv'])
    return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv')
