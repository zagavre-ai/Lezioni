# Motore delle schede non-prof: cover, titolo, approfondimento, mappa, pillola, quiz, spiegone, glossario, ripasso, verifica, compiti
# Ogni scheda -> segmento mkv (testa e coda di 0,4 s) con audio (voce Kore o segnaposto + jingle)
import json,os,re,sys,subprocess,hashlib,math,wave
from lezione import *
from grafica import *
from PIL import Image
import numpy as np
FPS=30; PADS=0.4
SC=f'{W}/sc'; os.makedirs(SC,exist_ok=True)
VJ=json.load(open('/home/user/Lezioni/lavoro/testi_voci.json'))
def fr(t): return round(t*FPS)/FPS
# ---------------- voci ----------------
def voce_wav(nome):
    f=f'{VOX}/{nome}.wav'; return f if os.path.exists(f) else None
def dur_voce(nome):
    f=voce_wav(nome)
    if f:
        w=wave.open(f); return w.getnframes()/w.getframerate()
    n=len(' '.join(VJ[nome]).split()); return n/2.5+0.3*len(VJ[nome])
def tempi_frasi(nome,lead=0.25):
    """inizio di ogni frase (s dall'inizio della voce): da trascrizione reale se c'è, altrimenti proporzionale ai caratteri"""
    f=f'{VOX}/{nome}.sent.json'
    if os.path.exists(f): return json.load(open(f))
    fr_=VJ[nome]; tot=dur_voce(nome); L=[len(x)+8 for x in fr_]; s=sum(L); t=0; out=[]
    for l in L: out.append(round(t/s*tot,3)); t+=l
    return out
# ---------------- immagini ----------------
IMGMAP=dict(COPERTINA='IMG_COPERTINA',A1='IMG_TERME',A2='IMG_SETA',A3='IMG_TOGA',A4='IMG_CAPSAE',A5='IMG_LORICA',A6='IMG_TUNICHE',A7='IMG_LORICA',A8='IMG_GIOIELLI',A9='IMG_VESTIZIONE',
            R2='IMG_MANTELLI',R3='IMG_STOLA',R5='IMG_CALZATURE',R1='IMG_SETA',R6='IMG_VESTIZIONE')
def img_url(k,w=0,h=0):
    n=IMGMAP.get(k)
    for e in ('png','jpg','jpeg','webp'):
        f=f'{IMGD}/{n}.{e}'
        if n and os.path.exists(f):
            c=f'{SC}/crop_{n}.png'
            if not os.path.exists(c):
                im=Image.open(f).convert('RGB'); a=np.array(im).min(2); ys,xs=np.where(a<240)
                x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); mx=int((x1-x0)*0.06)+8; my=int((y1-y0)*0.06)+8
                im.crop((max(0,x0-mx),max(0,y0-my),min(im.width,x1+mx),min(im.height,y1+my))).save(c)
            return c
    return None
def img_tag(k,style,cls='img'):
    f=img_url(k)
    if f: return f'<img class="{cls}" src="file://{f}" style="{style}">'
    return f'<div class="{cls}" style="{style};background:#EEF3FA;display:flex;align-items:center;justify-content:center;font:700 34px FigB;color:#9AA7BD;text-align:center">(acquerello in arrivo)</div>'
# ---------------- grafica blu animata ----------------
CSSB='''
html,body{background:transparent!important;color:#fff}
.bt{position:absolute;left:0;right:0;text-align:center;font:800 96px/1.08 Bri;color:#fff}
.bl{position:absolute;font:700 34px FigB;letter-spacing:.14em;color:#FFE600}
.ln{position:absolute;left:150px;width:1220px;padding:14px 30px;border-radius:20px;font:500 40px/1.28 FigM;color:#9FB2D8;background:rgba(255,255,255,.07);border:3px solid rgba(255,255,255,.18)}
.ln.on{color:#fff;border:7px solid #FFE600;background:rgba(255,255,255,.14);padding:12px 28px}
.ln.on:before{content:"";position:absolute;left:-12px;top:-12px;width:26px;height:26px;border-radius:50%;background:#FFE600;border:4px solid #fff}
.ft{position:absolute;left:0;right:0;bottom:26px;text-align:center;font:600 26px FigS;color:#9FB2D8}
'''
BGF=f'{SC}/bg_blu.mkv'
def bg_blu():
    if os.path.exists(BGF): return BGF
    w,h,n=384,216,360
    yy,xx=np.mgrid[0:h,0:w]; yy=yy/h; xx=xx/w
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=1920:1080:flags=bicubic,noise=alls=2:allf=t','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-t','12',BGF],stdin=subprocess.PIPE)
    base=np.array([11,21,48],float)
    for k in range(n):
        a=2*math.pi*k/n; v=np.zeros((h,w))
        for (cx,cy,fx,fy,ph,r) in [(.2,.3,1,1,0,.45),(.8,.7,1,2,1.3,.5),(.5,.5,2,1,2.2,.4)]:
            x0=cx+0.18*math.sin(a*fx+ph); y0=cy+0.18*math.cos(a*fy+ph)
            v+=np.exp(-(((xx-x0)*1.6)**2+((yy-y0))**2)/(2*(r*.35)**2))
        v=np.clip(v,0,1)[...,None]
        img=base+v*np.array([22,45,95]); p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); return BGF
# ---------------- rendering stati ----------------
class R:
    def __init__(s):
        from playwright.sync_api import sync_playwright
        s.p=sync_playwright().start(); s.br=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); s.pg=s.br.new_page(viewport={'width':1920,'height':1080})
    def shot(s,html,fn,transp=False):
        if os.path.exists(fn): return fn
        t=f'{SC}/_t{os.getpid()}.html'; open(t,'w').write(html); s.pg.goto('file://'+t); s.pg.wait_for_timeout(100)
        s.pg.screenshot(path=fn,omit_background=transp); return fn
    def fit(s,cards,L,maxh=830):
        for fs in (40,38,36,34,32,30):
            h=''.join(f'<div class="card" style="position:relative;left:0;width:{L}px;font-size:{fs}px;border-width:7px">{esc(c)}</div>' for c in cards)
            t=f'{SC}/_m{os.getpid()}.html'; open(t,'w').write(pagina(f'<div style="position:absolute;left:0;top:0;width:{L}px;display:flex;flex-direction:column;gap:24px">{h}</div>')); s.pg.goto('file://'+t); s.pg.wait_for_timeout(80)
            H=s.pg.evaluate("document.querySelector('div').getBoundingClientRect().height")
            if H<=maxh: return fs
        return 30
    def chiudi(s): s.br.close(); s.p.stop()
def hname(*a): return hashlib.md5('|'.join(map(str,a)).encode()).hexdigest()[:10]
def bianco(inner): return pagina(inner)
def blu(inner): return pagina(inner,CSSB)
# ---------------- layout card ----------------
def merge_cards(frasi,maxn=3):
    """accorpa frasi vicine in al massimo maxn card; ritorna (card, indice_card_per_frase)"""
    n=len(frasi)
    if n<=maxn: return list(frasi),list(range(n))
    # accorpamento greedy: gruppi di dimensione quasi uguale
    sizes=[n//maxn+(1 if i<n%maxn else 0) for i in range(maxn)]
    cards=[];idx=[];k=0
    for ci,sz in enumerate(sizes):
        cards.append(' '.join(frasi[k:k+sz])); idx+= [ci]*sz; k+=sz
    return cards,idx
def pag_foot(p): return f'<div class="foot">{esc(MATERIA)} · Pagina {p}</div>'
# stati: lista di (t_inizio_s, png)
def stati_cards(r,chiave,titolo,lab,cards,att,pagina_n,immag_key,kw=None,band=False):
    """slide bianca: titolo, card in colonna sinistra con evidenza att, immagine a destra"""
    out=[]
    L=820 if immag_key else 1500
    for j in range(len(cards)+1):
        a=j-1
        cs=''.join(f'<div class="card{" on" if i==a else ""}" style="position:relative;left:0;width:{L}px;{"" if i<=a or a<0 else ""}">{esc(c)}</div>' for i,c in enumerate(cards))
        col=f'<div style="position:absolute;left:60px;top:170px;width:{L}px;display:flex;flex-direction:column;gap:24px">{cs}</div>'
        im=img_tag(immag_key,'left:960px;top:170px;width:900px;height:800px') if immag_key else ''
        due=' due' if len(titolo)>46 else ''
        html=bianco(f'<div class="lab">{esc(lab)}</div><div class="tit{due}" style="width:1700px">{esc(titolo)}</div>'+col+im+pag_foot(pagina_n))
        out.append(r.shot(html,f'{SC}/{chiave}_{hname(titolo,cards,j,immag_key,pagina_n)}.png'))
    return out
# ---------------- singole schede ----------------
# ogni funzione ritorna dict(tipo, stati=[(t,png)], dur, voce=[nomi], jingle=[(t,nome)], bg=bool)
def scheda_cover(r,P,mappe=False,solo=False):
    voc='INTRO1'; fr_=VJ[voc]; d=dur_voce(voc)+0.8
    args=[a for a in ARG]
    ul=''.join(f'<div style="margin:10px 0;font:600 42px/1.2 FigS;color:#0B1530"><span style="display:inline-block;width:60px;height:60px;border-radius:30px;background:#FFE600;text-align:center;line-height:60px;font:800 36px FigB;margin-right:22px">{a["n"]}</span>{esc(a["titolo"])}</div>' for a in args)
    html=bianco(f'<div style="position:absolute;left:90px;top:70px;width:1100px;display:flex;flex-direction:column">'
      f'<div style="font:700 28px FigB;letter-spacing:.12em;color:#2060AF;white-space:nowrap">{esc(MATERIA.upper())}</div>'
      +(f'<div style="margin-top:20px;font:800 70px/1.0 Bri;color:#FFB400;letter-spacing:.08em">MAPPE</div>' if mappe else '')+f'<div style="margin-top:36px;font:800 128px/1.0 Bri;color:#0B1530">{esc(TITOLO)}</div>'
      +('' if (solo or mappe) else f'<div style="margin-top:26px;font:600 40px FigS;color:#2060AF">Tecnico Sistema Moda · III e IV anno</div><div style="margin-top:40px">{ul}</div>')+'</div>'+img_tag('COPERTINA','left:1230px;top:120px;width:640px;height:840px'))
    png=r.shot(html,f'{SC}/cover_{hname("c",img_url("COPERTINA"),mappe,solo)}.png')
    return dict(tipo='cover',stati=[(0,png)],dur=d,voce=[(voc,0.4)],jingle=[],bg=False)
def scheda_titolo(r,n):
    a=[x for x in ARG if x['n']==n][0]
    html=blu(f'<div class="bl" style="left:0;right:0;text-align:center;top:330px">ARGOMENTO {n}</div><div class="bt" style="top:400px;padding:0 160px">{esc(a["titolo"])}</div><div style="position:absolute;left:760px;top:760px;width:400px;height:12px;border-radius:6px;background:#FFE600"></div>')
    png=r.shot(html,f'{SC}/T{n}_{hname(a["titolo"])}.png',True)
    return dict(tipo='titolo',stati=[(0,png)],dur=3.6,voce=[],jingle=[(0.5,'titolo.wav')],bg=True)
def scheda_ins(r,k,P):
    voc=k; fr_=VJ[voc]; d=dur_voce(voc)+0.8
    t0=tempi_frasi(voc)
    if k=='A4': titolo='Lo sapevi?'; corpo=[fr_[0].replace('Lo sapevi? ','',1)]+fr_[1:]; off=0
    elif len(fr_[0])<80: titolo=fr_[0].rstrip('.'); corpo=fr_[1:]; off=1
    else: titolo='Approfondimento'; corpo=fr_; off=0
    cards,idx=merge_cards(corpo,3)
    stati=stati_cards_ins(r,k,titolo,cards,P[k])
    ev=[(0.4,stati[0])]
    for i,s_ in enumerate(corpo):
        j=idx[i]+1; tt=0.4+t0[i+off]+0.1
        if ev[-1][1]!=stati[j]: ev.append((tt,stati[j]))
    return dict(tipo='ins',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[],bg=False)
def stati_cards_ins(r,k,titolo,cards,pn):
    out=[]; L=1100; fs=r.fit(cards,L)
    for j in range(len(cards)+1):
        a=j-1
        cs=''.join(f'<div class="card{" on" if i==a else ""}" style="position:relative;left:0;width:{L}px;font-size:{fs}px">{esc(c)}</div>' for i,c in enumerate(cards))
        col=f'<div style="position:absolute;left:760px;top:170px;width:{L}px;display:flex;flex-direction:column;gap:24px">{cs}</div>'
        im=img_tag(k,'left:60px;top:170px;width:660px;height:800px')
        due=' due' if len(titolo)>46 else ''
        html=bianco(f'<div class="lab" style="color:#2060AF;font:700 28px FigB;letter-spacing:.14em">APPROFONDIMENTO</div><div class="tit{due}" style="width:1700px">{esc(titolo)}</div>'+col+im+pag_foot(pn))
        out.append(r.shot(html,f'{SC}/{k}_{hname(titolo,cards,j,img_url(k),pn,fs)}.png'))
    return out
def scheda_pillola(r,k,P,n):
    voc=k; fr_=VJ[voc]; d=dur_voce(voc)+0.8
    righe=fr_[1:] if fr_[0].startswith('Ripass') else fr_
    t0=tempi_frasi(voc); off=1 if fr_[0].startswith('Ripass') else 0
    imgk=k if img_url(k) else None
    L=1220 if imgk else 1620; x0=150 if imgk else 150
    stati=[]
    ng=len(righe)
    for j in range(ng+1):
        a=j-1
        lh=(820)/max(ng,1); tops=[]
        cs=''
        for i,s in enumerate(righe):
            cs+=f'<div class="ln{" on" if i==a else ""}" style="position:relative;left:0;width:{L}px;margin-bottom:16px">{esc(s)}</div>'
        col=f'<div style="position:absolute;left:{x0}px;top:215px;width:{L}px">{cs}</div>'
        im=img_tag(imgk,'left:1450px;top:230px;width:400px;height:640px;background:#fff') if imgk else ''
        html=blu(f'<div class="bl" style="left:{x0}px;top:80px">RIPASSO</div><div style="position:absolute;left:{x0}px;top:120px;font:800 64px/1.1 Bri;color:#fff;width:1600px">{esc(ARG[n-1]["titolo"])}</div>'+col+im+f'<div class="ft">{esc(MATERIA)} · Pagina {P[k]}</div>')
        stati.append(r.shot(html,f'{SC}/{k}_{hname(righe,j,img_url(k),P[k])}.png',True))
    ev=[(0.4,stati[0])]+[(0.4+t0[i+off]+0.1,stati[i+1]) for i in range(ng)]
    return dict(tipo='pillola',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[(0.5,'repaso.wav')],bg=True)
def scheda_quiz(r,n):
    html=blu('<div class="bl" style="left:0;right:0;text-align:center;top:300px">QUIZ</div><div class="bt" style="top:360px">Mettiti alla prova</div>'
     '<div style="position:absolute;left:0;right:0;top:560px;text-align:center;font:600 46px FigS;color:#fff">5 domande · serve almeno l\'80% per continuare</div><div style="position:absolute;left:760px;top:700px;width:400px;height:12px;border-radius:6px;background:#FFE600"></div>')
    png=r.shot(html,f'{SC}/Q_{hname("q")}.png',True)
    return dict(tipo='quiz',stati=[(0,png)],dur=3.6,voce=[],jingle=[(0.5,'quiz.wav')],bg=True)
def scheda_ponte(r):
    html=blu('<div class="bt" style="top:440px;padding:0 200px;font-size:84px">Torniamo dalla professoressa</div>')
    png=r.shot(html,f'{SC}/B1_{hname("b")}.png',True)
    return dict(tipo='ponte',stati=[(0,png)],dur=dur_voce('B1')+0.8,voce=[('B1',0.4)],jingle=[],bg=True)
# ---------------- mappa ----------------
COL=dict(centro=('#FFD9C2','#F08A4B'),data=('#D5ECFA','#4AA3DF'),chiave=('#FFF3B8','#D6B300'),esempio=('#D4F2E3','#3DB584'),conseg=('#E6DBF7','#8B63D1'))
LEG=[('centro','Concetto centrale'),('data','Date e sequenze'),('chiave','Parole chiave'),('esempio','Esempi e opere'),('conseg','Conseguenze')]
def cat_ramo(label,txt):
    s=(label+' '+txt).lower()
    if re.search(r'\d|età |periodo|fondazione|ventuno|sequenz',s): return 'data'
    if re.search(r'esempi|opere|augusto|nobildonna|statua',s): return 'esempio'
    return 'esempio'
def mappa_struttura(k):
    fr_=VJ[k]; tit=fr_[0]; centro=fr_[1].replace('Al centro: ','',1).rstrip('.')
    rami=[]
    for s in fr_[2:]:
        if ':' in s: l,c=s.split(':',1)
        else: l,c=s,''
        rami.append((l.strip(),c.strip().rstrip('.')))
    return tit,centro,rami
def wrap_h(txt,cpl,lh):
    return max(1,len(textwrap_(txt,cpl)))*lh
def textwrap_(t,cpl):
    import textwrap; return textwrap.wrap(t,cpl) or ['']
def mappa_html(k,passo,att,pn,mini=False):
    """passo = numero di elementi visibili (centro=1, poi etichetta e contenuto di ogni ramo), att = indice elemento acceso"""
    tit,centro,rami=mappa_struttura(k); nr=len(rami)
    CX,CY=60,260
    elems=[]
    # layout verticale: ogni ramo una riga alta h_i
    Lx,Lw=440,430; Cx=940; Cw=920
    hs=[]
    for l,c in rami:
        hl=len(textwrap_(l,int((Lw-40)/19)))*44+28; hc=len(textwrap_(c,int((Cw-40)/17.5)))*44+28 if c else 0
        hs.append(max(hl,hc,80))
    GAPY=16
    tot=sum(hs)+GAPY*(nr-1); top=205+(800-tot)/2 if tot<800 else 205
    sc=1.0
    if tot>840: sc=840/tot
    y=top; boxes=[]; arrows=[]
    cy=top+tot/2
    svg=''
    html=''
    html+=f'<div class="lab" style="font:700 28px FigB;color:#2060AF">{esc(TITOLO)}</div><div class="tit" style="width:1200px;font-size:48px">{esc(tit)}</div>'
    # legenda in alto a destra
    lg=''.join(f'<div style="display:flex;align-items:center;gap:10px;margin:3px 0;font:600 25px FigS"><span style="width:30px;height:20px;border-radius:5px;background:{COL[c][0]};border:3px solid {COL[c][1]}"></span>{t}</div>' for c,t in LEG)
    html+=f'<div style="position:absolute;right:50px;top:18px;text-align:left;background:#fff;padding:6px 12px;border-radius:10px;box-shadow:0 4px 12px rgba(80,96,130,.15)">{lg}</div>'
    # centro
    ch=len(textwrap_(centro,11))*52+50
    vis=lambda e: passo>e
    ac=lambda e: att==e
    def box(x,yy,w,h,cat,txt,e):
        fill,brd=COL[cat]; on=ac(e)
        bs=f'border:6px solid {"#FFE600" if on else brd};background:{"#FFF6A8" if on else fill};box-shadow:0 6px 16px rgba(80,96,130,.18)'
        return f'<div style="position:absolute;left:{x}px;top:{yy}px;width:{w}px;height:{h}px;border-radius:18px;{bs};display:flex;align-items:center;justify-content:center;text-align:center;padding:6px 14px;font:{"700" if cat in ("centro","chiave") else "500"} 34px/46px {"FigB" if cat in ("centro","chiave") else "FigM"};color:#0B1530">{esc(txt)}</div>'
    e=0
    cw_,chh=330,ch
    cyy=cy-chh/2
    arrows_svg=''
    items=[]
    if vis(0): items.append(box(60,cyy,cw_,chh,'centro',centro,0))
    yy=top
    for i,((l,c),h) in enumerate(zip(rami,hs)):
        el=1+2*i; ec=el+1
        mid=yy+h/2
        if vis(el):
            arrows_svg+=f'<path d="M{60+cw_} {cy} C {60+cw_+80} {cy}, {Lx-80} {mid}, {Lx-6} {mid}" stroke="#0B1530" stroke-width="5" fill="none" marker-end="url(#ar)"/>'
            items.append(box(Lx,yy,Lw,h,'chiave',l,el))
        if c and vis(ec):
            cat=cat_ramo(l,c)
            arrows_svg+=f'<path d="M{Lx+Lw} {mid} L {Cx-6} {mid}" stroke="#0B1530" stroke-width="5" fill="none" marker-end="url(#ar)"/>'
            items.append(box(Cx,yy,Cw,h,cat,c,ec))
        yy+=h+GAPY
    svg=f'<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><defs><marker id="ar" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" refX="16" refY="9" orient="auto"><path d="M0 0 L18 9 L0 18 z" fill="#0B1530"/></marker></defs>{arrows_svg}</svg>'
    html+=svg+''.join(items)+pag_foot(pn)
    return pagina(html)
def scheda_mappa(r,k,P):
    voc=k; fr_=VJ[voc]; t0=tempi_frasi(voc); d=dur_voce(voc)+4.0+0.8
    tit,centro,rami=mappa_struttura(k)
    # elementi: 0 centro; per ramo: etichetta, contenuto  -> tempi: frase i (>=2) copre ramo i-2
    ev=[]; n_el=1+2*len(rami)
    ev.append((0.4,r.shot(mappa_html(k,0,None,P[k]),f'{SC}/{k}_{hname(k,"v",0,VJ[k])}.png')))
    ev.append((0.4+t0[1]+0.1,r.shot(mappa_html(k,1,0,P[k]),f'{SC}/{k}_{hname(k,"v",1,VJ[k])}.png')))
    for i,(l,c) in enumerate(rami):
        ts=0.4+t0[2+i]+0.1
        te=0.4+(t0[3+i] if 3+i<len(t0) else dur_voce(voc))
        el=1+2*i
        ev.append((ts,r.shot(mappa_html(k,el+1,el,P[k]),f'{SC}/{k}_{hname(k,"v",el+1,"a",VJ[k])}.png')))
        if c:
            tm=ts+(te-ts)*0.35
            ev.append((tm,r.shot(mappa_html(k,el+2,el+1,P[k]),f'{SC}/{k}_{hname(k,"v",el+2,"a",VJ[k])}.png')))
    ev.append((0.4+dur_voce(voc)+0.1,r.shot(mappa_html(k,n_el,None,P[k]),f'{SC}/{k}_{hname(k,"fin",VJ[k])}.png')))
    return dict(tipo='mappa',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[],bg=False)
# ---------------- chiusura ----------------
def scheda_glossario(r,P):
    voc='GL1'; fr_=VJ[voc]; t0=tempi_frasi(voc); d=dur_voce(voc)+0.8
    termini=[s.split(':',1) for s in fr_[1:]]
    tt=[(a.strip(),b.strip()) for a,b in termini]
    # pagine da 6 termini
    pagine=[tt[i:i+6] for i in range(0,len(tt),6)]
    ev=[];stati=[]
    for pi,pgt in enumerate(pagine):
        for j in range(len(pgt)+1):
            a=j-1
            cs=''
            for i,(t,df) in enumerate(pgt):
                if i<j:
                    on=(i==a)
                    cs+=f'<div class="card{" on" if on else ""}" style="position:relative;left:0;width:1700px;{"" if on else "color:#44506A"}"><b style="color:#2060AF">{esc(t)}</b> · {esc(df)}</div>'
            col=f'<div style="position:absolute;left:60px;top:170px;width:1700px;display:flex;flex-direction:column;gap:20px">{cs}</div>'
            html=bianco(f'<div class="lab">{esc(TITOLO)}</div><div class="tit">Glossario</div>'+col+pag_foot(P['GL1']))
            stati.append((pi,j,r.shot(html,f'{SC}/GL_{hname(pgt,j,P["GL1"])}.png')))
    # tempi: frase i+1 ↔ termine i
    ev=[(0.4,stati[0][2])]
    cont=0
    idxs=[(pi,j) for pi,pgt in enumerate(pagine) for j in range(1,len(pgt)+1)]
    sm={(pi,j):p for pi,j,p in stati}
    for i,(pi,j) in enumerate(idxs):
        ev.append((0.4+t0[i+1]+0.1,sm[(pi,j)]))
    return dict(tipo='glossario',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[],bg=False)
def scheda_ripasso(r,P):
    voc='RF1'; fr_=VJ[voc]; t0=tempi_frasi(voc); d=dur_voce(voc)+0.8
    righe=fr_[1:]; st=[]
    for j in range(len(righe)+1):
        a=j-1
        cs=''.join(f'<div class="ln{" on" if i==a else ""}" style="position:relative;left:0;width:1620px;margin-bottom:20px">{esc(s)}</div>' for i,s in enumerate(righe) if i<=a or True)
        html=blu(f'<div class="bl" style="left:150px;top:70px">RIPASSO FINALE</div><div style="position:absolute;left:150px;top:112px;font:800 64px/1.1 Bri;color:#fff">{esc(TITOLO)}</div><div style="position:absolute;left:150px;top:240px;width:1620px">{cs}</div><div class="ft">{esc(MATERIA)} · Pagina {P["RF1"]}</div>')
        st.append(r.shot(html,f'{SC}/RF_{hname(righe,j,P["RF1"])}.png',True))
    ev=[(0.4,st[0])]+[(0.4+t0[i+1]+0.1,st[i+1]) for i in range(len(righe))]
    return dict(tipo='ripasso',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[(0.5,'repaso.wav')],bg=True)
def scheda_mappafinale(r,P):
    voc='MF'; t0=tempi_frasi(voc); tot=dur_voce(voc); d=tot+0.8+1.0
    order=['M1','M2','M3','M4','M5']
    st=[r.shot(mappa_html(k,1+2*len(mappa_struttura(k)[2]),None,P['MF']),f'{SC}/MFm_{hname(k,VJ[k],P["MF"])}.png') for k in order]
    ev=[(0.4,st[0])]+[(0.4+t0[i+1]+0.1,st[i]) for i in range(1,5)] if False else [(0.4,st[0])]+[(0.4+t0[i+1]+0.1,st[i]) for i in range(0,5)][1:]
    ev=[(0.4,st[0])]+[(0.4+t0[i+1]+0.1,st[i]) for i in range(1,5)]
    return dict(tipo='mappafinale',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[],bg=False)
def scheda_verifica(r):
    voc='VER1'; d=dur_voce(voc)+0.8+1.0
    html=blu('<div class="bl" style="left:0;right:0;text-align:center;top:300px">VERIFICA</div><div class="bt" style="top:360px">Verifica finale</div><div style="position:absolute;left:0;right:0;top:560px;text-align:center;font:600 46px FigS;color:#fff">7 domande · serve almeno l\'80% per superarla</div><div style="position:absolute;left:760px;top:700px;width:400px;height:12px;border-radius:6px;background:#FFE600"></div>')
    png=r.shot(html,f'{SC}/VER_{hname("v")}.png',True)
    return dict(tipo='verifica',stati=[(0,png)],dur=d,voce=[(voc,0.4)],jingle=[(0.5,'quiz.wav')],bg=True)
def scheda_compiti_intro(r):
    html=blu('<div class="bt" style="top:440px;font-size=140px">Compiti</div>'.replace('font-size=140px','font-size:140px'))
    png=r.shot(html,f'{SC}/CI_{hname("c")}.png',True)
    return dict(tipo='compitiintro',stati=[(0,png)],dur=3.5,voce=[],jingle=[(0.5,'titolo.wav')],bg=True)
def scheda_compiti(r,P):
    voc='CMP'; fr_=VJ[voc]; t0=tempi_frasi(voc); d=dur_voce(voc)+0.8
    items=fr_[1:6]; fin=fr_[6]
    st=[]
    # una scheda per compito, uno alla volta con bordo giallo; ultima: avviso
    for j,s in enumerate(items):
        html=bianco(f'<div class="lab">{esc(TITOLO)}</div><div class="tit">Compiti</div><div style="position:absolute;left:60px;top:180px;width:1700px"><div class="card on" style="position:relative;left:0;width:1700px;font-size:44px">{j+1}. {esc(s)}</div></div>'+pag_foot(P['CMP']))
        st.append(r.shot(html,f'{SC}/CMP_{hname(s,P["CMP"])}.png'))
    html=bianco(f'<div class="lab">{esc(TITOLO)}</div><div class="tit">Compiti</div><div style="position:absolute;left:60px;top:260px;width:1700px"><div class="card on" style="position:relative;left:0;width:1700px;font-size:48px">{esc(fin)}</div></div>'+pag_foot(P['CMP']))
    st.append(r.shot(html,f'{SC}/CMP_{hname(fin,P["CMP"])}.png'))
    ev=[(0.4,st[0])]+[(0.4+t0[i+1]+0.1,st[i]) for i in range(1,5)]+[(0.4+t0[6]+0.1,st[5])]
    return dict(tipo='compiti',stati=ev,dur=d,voce=[(voc,0.4)],jingle=[],bg=False)
def scheda_spiegone(r,P):
    """ripasso della Parte 1: una slide per argomento (immagine + righe), voce SP1 + R1..R5 in fila"""
    ev=[];voci=[];t=0.4;ds=dur_voce('SP1')
    html=blu('<div class="bl" style="left:0;right:0;text-align:center;top:330px">RIPASSO DELLA PARTE PRECEDENTE</div><div class="bt" style="top:400px;padding:0 160px">Quello che abbiamo visto</div>')
    ev.append((0.4,r.shot(html,f'{SC}/SP_{hname("sp0")}.png',True)));voci.append(('SP1',0.4)); t=0.4+ds+0.3
    for n in PARTI[0]:
        k=f'R{n}'; fr_=VJ[k]; righe=fr_[1:]; t0=tempi_frasi(k); dd=dur_voce(k)
        cards,idx=merge_cards(righe,3)
        imgk=k if img_url(k) else None
        stati=stati_cards_sp(r,k,ARG[n-1]['titolo'],cards,P[f'SP{n}'],imgk)
        ev.append((t,stati[0])); 
        for i in range(len(righe)):
            ev.append((t+t0[i+1]+0.1,stati[idx[i]+1]))
        voci.append((k,t)); t+=dd+0.5
    return dict(tipo='spiegone',stati=ev,dur=t+0.4,voce=voci,jingle=[],bg=False)
def stati_cards_sp(r,k,titolo,cards,pn,imgk):
    out=[];L=1100 if imgk else 1500;fs=r.fit(cards,L)
    for j in range(len(cards)+1):
        a=j-1
        cs=''.join(f'<div class="card{" on" if i==a else ""}" style="position:relative;left:0;width:{L}px;font-size:{fs}px">{esc(c)}</div>' for i,c in enumerate(cards))
        col=f'<div style="position:absolute;left:{760 if imgk else 60}px;top:170px;width:{L}px;display:flex;flex-direction:column;gap:24px">{cs}</div>'
        im=img_tag(k,'left:60px;top:170px;width:660px;height:800px') if imgk else ''
        html=bianco(f'<div class="lab" style="color:#2060AF;font:700 28px FigB;letter-spacing:.14em">RIPASSO</div><div class="tit" style="width:1700px">{esc(titolo)}</div>'+col+im+pag_foot(pn))
        out.append(r.shot(html,f'{SC}/SPx_{hname(k,cards,j,img_url(k),pn,fs)}.png'))
    return out
