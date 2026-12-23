import json,html,os,re,subprocess
from engine import *
E_=lambda s: html.escape(s)
BLUE_CSS=FONTS+'''html,body{background:transparent}
.k{position:absolute;left:60px;top:36px;font:700 24px FigB;letter-spacing:.16em;color:#FFE600}
#band2{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#ffffff33}
.ft{position:absolute;left:60px;bottom:24px;font:600 20px FigS;color:#ffffffaa;letter-spacing:.05em}
'''
def js_common():
    return '''const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};let S=[],D=1;function setSteps(s,d){S=s;D=d}
const stp=(t,i)=>S[i]?ease((t-S[i][0]+0.1)/0.5):0;const act=(t,i)=>S[i]&&t>=S[i][0]-0.05&&t<S[i][0]+S[i][1]+0.3;'''
def titolo(n,title,voc,testo):
    dv=voce(voc,testo); D=max(dv+2.6,5.0); s0=1.0
    h=f'''<html><head><meta charset=utf-8><style>{BLUE_CSS}
#l{{position:absolute;left:0;width:1920px;top:360px;text-align:center;font:700 36px FigB;letter-spacing:.3em;color:#FFE600;opacity:0}}
#t{{position:absolute;left:160px;width:1600px;top:430px;text-align:center;font:800 124px/1.05 Bri;color:#fff;opacity:0}}
#u{{position:absolute;left:760px;top:410px;height:6px;width:0;background:#FFE600;border-radius:3px}}</style></head><body>
<div id=l>ARGOMENTO {n}</div><div id=u></div><div id=t>{E_(title)}</div>
<script>{js_common()}
function render(t){{const a=ease(t/0.7);l.style.opacity=a;l.style.transform='translateY('+(20*(1-a))+'px)';u.style.width=(400*ease((t-0.3)/0.8))+'px';
const b=ease((t-0.4)/0.8);t_=document.getElementById('t');t_.style.opacity=b;t_.style.transform='translateY('+(30*(1-b))+'px)'}}</script></body></html>'''
    return h,[[s0,dv]],D,[(f'{SND}/titolo.wav',0.0,0.9),(f'{VOX}/{voc}.wav',s0,1.0)]
def cover(title,items,voc,testo,prof=False):
    if prof:
        D=None
    dv=voce(voc,testo) if voc else 0; s0=1.0
    D=(dv+s0+2.5) if voc else None
    it=''.join(f'<div class=i id=i{k}>{E_(x)}</div>' for k,x in enumerate(items))
    h=f'''<html><head><meta charset=utf-8><style>{BLUE_CSS}
#t{{position:absolute;left:60px;width:1400px;top:150px;text-align:center;font:800 120px/1.05 Bri;color:#fff}}
#m{{position:absolute;left:60px;width:1400px;top:70px;text-align:center;font:600 28px FigS;color:#ffffffcc;letter-spacing:.06em}}
#g{{position:absolute;left:60px;width:1400px;top:370px;text-align:center;font:700 34px FigB;letter-spacing:.3em;color:#FFE600}}
.i{{position:absolute;left:160px;width:1200px;box-sizing:border-box;padding:18px 36px;border-radius:18px;border:3px solid #ffffff55;background:#ffffff14;font:600 52px Fig;color:#fff;opacity:0}}
.i.on{{border-color:#FFE600;box-shadow:0 0 0 6px #FFE60088}}
#ring{{position:absolute;left:1510px;top:120px;width:280px;height:280px;border-radius:50%;box-shadow:0 8px 24px rgba(0,0,0,.5);opacity:0}}
#band{{position:absolute;left:1470px;top:422px;width:360px;box-sizing:border-box;padding:12px 14px;background:#FFE600;color:#0B1530;text-align:center;border-radius:6px;transform:rotate(-1.5deg);opacity:0}}
#band b{{display:block;font:700 28px FigB}}#band span{{display:block;font:600 18px/1.2 FigS;margin-top:4px}}</style></head><body>
<div id=m>{E_("Ideazione, progettazione e industrializzazione dei prodotti di moda")}</div>
<div id=t>{E_(title)}</div><div id=g>ARGOMENTI</div>{it}
<div id=ring></div><div id=band><b>Prof.ssa Piera Caputi</b><span>Ideazione, progettazione e industrializzazione dei prodotti di moda</span></div>
<script>{js_common()}
const PROF={str(prof).lower()};const ITEMS=[{','.join(str(round(s0+dv*f,2)) for f in (0.5,0.68,0.84))}];
function render(t){{const a=ease(t/0.8);document.getElementById('t').style.opacity=a;document.getElementById('t').style.transform='translateY('+(30*(1-a))+'px)';
document.getElementById('m').style.opacity=a;document.getElementById('g').style.opacity=ease((t-0.6)/0.6);
for(let k=0;k<{len(items)};k++){{const e=document.getElementById('i'+k);e.style.top=(450+k*140)+'px';const p=PROF?1:ease((t-ITEMS[k])/0.5);e.style.opacity=p;e.style.transform='translateY('+(20*(1-p))+'px)';e.classList.toggle('on',!PROF&&t>=ITEMS[k]&&t<(ITEMS[k+1]||99))}}
if(PROF){{const q=ease((t-0.15)/0.4);document.getElementById('band').style.opacity=q;document.getElementById('ring').style.opacity=q}}}}</script></body></html>'''
    return h,[[s0,dv]] if voc else [],D,([(f'{SND}/titolo.wav',0.0,0.9),(f'{VOX}/{voc}.wav',s0,1.0)] if voc else [])
def righe(label,title,lines,voci,testi,jingle,foot=False,tsize=76,lsize=44,quizlike=False):
    """scheda blu con righe che si accendono con la voce"""
    durs=[voce(v,t) for v,t in zip(voci,testi)]
    s=1.2; steps=[]; aud=[]
    for v,d in zip(voci,durs): steps.append([round(s,2),d]); aud.append((f'{VOX}/{v}.wav',s,1.0)); s+=d+0.7
    D=s+1.5
    if jingle: aud.append((f'{SND}/{jingle}.wav',0.0,0.9))
    L=''.join(f'<div class=r id=r{k}>{E_(x)}</div>' for k,x in enumerate(lines))
    n=len(lines); gap=min(150,(900-200)//max(n,1)); 
    h=f'''<html><head><meta charset=utf-8><style>{BLUE_CSS}
#t{{position:absolute;left:100px;width:1720px;top:110px;font:800 {tsize}px/1.05 Bri;color:#fff;opacity:0}}
.r{{position:absolute;left:100px;width:1720px;box-sizing:border-box;padding:16px 34px;border-radius:18px;border:3px solid #ffffff44;background:#ffffff12;font:500 {lsize}px/1.25 Fig;color:#fff;opacity:0}}
.r.on{{border-color:#FFE600;box-shadow:0 0 0 6px #FFE60088;background:#ffffff24}}</style></head><body>
<div class=k>{E_(label)}</div><div id=band2></div><div id=t>{E_(title)}</div>{L}
{'<div class=ft>'+MAT+' · Pagina {PAG}</div>' if foot else ''}
<script>{js_common()}
function render(t){{const a=ease(t/0.6);const T=document.getElementById('t');T.style.opacity=a;T.style.transform='translateY('+(20*(1-a))+'px)';
for(let k=0;k<{n};k++){{const e=document.getElementById('r'+k);e.style.top=(250+k*{gap})+'px';const p=stp(t,k);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',act(t,k))}}}}</script></body></html>'''
    return h,steps,D,aud

# ---------------- MAPPE ----------------
COL={'c':('#FFDCC6','#C2410C'),'d':('#D6ECFA','#1D6FB8'),'p':('#FFF3BF','#A16207'),'m':('#DDF3E4','#15803D'),'l':('#E9D5F7','#7E22CE')}
LEG=[('c','concetto centrale'),('d','date e sequenze'),('p','parole chiave'),('m','esempi e opere'),('l','conseguenze')]
MAPS={
 'M1':dict(titolo="Come si caratterizzava l'abbigliamento del popolo islamico?",centro="Costume arabo-islamico",
  rami=[dict(h="Armature",k='p',pos='t',x=60,w=520,c=["Maglia metallica flessibile","Influenza sulla moda europea «alla turca»"]),
        dict(h="Gerarchia sociale",k='l',pos='t',x=980,w=880,cols=[("",["Sultano","Mufti"]),("",["Agà dei giannizzeri","Giannizzeri con zarcola"])]),
        dict(h="Storia e civiltà",k='d',pos='b',x=60,w=540,c=["Area dal Marocco all'India","Caduta di Costantinopoli (1453)","Battaglia di Lepanto (1571)","Differenze sociali espresse da tessuti e gioielli"]),
        dict(h="Caratteristiche dell'abbigliamento",k='p',pos='b',x=630,w=700,c=["Forme geometriche e bidimensionali","Corpo poco evidenziato","Importanza della cintura","Kurta","Calzoni ampi con coulisse","Sopravvesti con spacchi laterali","Kaftan","Turbante","Babbucce e stivali morbidi"]),
        dict(h="Abbigliamento femminile",k='m',pos='b',x=1360,w=500,c=["Simile a quello maschile","Più aderente e scollato","Maniche strette o lunghe pendenti","Seta per gli indumenti interni","Cotone e lino per quelli esterni"])]),
 'M2':dict(titolo="Come si caratterizzava l'abbigliamento cinese?",centro="Costume cinese",
  rami=[dict(h="Simboli imperiali",k='p',pos='t',x=60,w=620,c=["Imperatore → Abito del Drago","Imperatrice → Hui Yi","Mandarini → quadrato ricamato distintivo"]),
        dict(h="Abbigliamento femminile",k='l',pos='t',x=700,w=1160,cols=[("Song",["Gonne plissettate","Bei Zi"]),("Yuan",["Giacche corte","Gonne ampie"]),("Ming",["Sopravvesti lunghe o smanicate","Fu-Te","Fasciatura dei piedi"])]),
        dict(h="Storia e civiltà",k='d',pos='b',x=60,w=560,c=["Dinastie Song, Yuan e Ming","Centralità della seta","Grande prestigio in Europa"]),
        dict(h="Tecniche tessili",k='p',pos='b',x=650,w=600,c=["Tessitura kesi","Ricamo altamente specializzato","36 tecniche di lavorazione"]),
        dict(h="Abbigliamento maschile e di corte",k='m',pos='b',x=1280,w=580,c=["Camicia bianca","Giacca corta","Vesti a maniche ampie","Chao-Fu cerimoniale","Fu Tou dei funzionari"])]),
 'M3':dict(titolo="Come si caratterizzava l'abbigliamento giapponese?",centro="Costume giapponese",
  rami=[dict(h="Accessori",k='p',pos='t',x=60,w=520,c=["Inro","Furoshiki","Fukusa"]),
        dict(h="Tipologie e ceti sociali",k='l',pos='t',x=700,w=1160,cols=[("",["Oiran (cortigiane)","Furisode","Uchikake","Haori"]),("",["Michiyuki","Hakama dei samurai","Abiti in indaco dei contadini"])]),
        dict(h="Storia e civiltà",k='d',pos='b',x=60,w=560,c=["Periodi Muromachi ed Edo","Shogun e samurai","Ideale dell'iki (eleganza sobria)"]),
        dict(h="Tecniche tessili",k='p',pos='b',x=650,w=520,c=["Orimono","Tsukezome","Katazome","Shibori-zome","Yuzen-zome","Stampe Mokuhanzumi"]),
        dict(h="Struttura del kimono",k='m',pos='b',x=1200,w=660,c=["Forma rettangolare","Obi lunga 5-6 metri","Tabi","Sandali Geta","Colletti, maniche, fodere e aperture specifiche"])])}
def mappa(key,voci,testi,hdr_end,pag):
    """voci: [centro, b1..b5]; hdr_end: frazione dei tempi (secondi) di fine intestazione per ramo (da ASR o stima)"""
    M=MAPS[key]; durs=[voce(v,t) for v,t in zip(voci,testi)]
    s=1.0; steps=[]; aud=[]
    for v,d in zip(voci,durs): steps.append([round(s,2),d]); aud.append((f'{VOX}/{v}.wav',s,1.0)); s+=d+0.6
    D=s+4.0   # mappa intera ferma 4 s
    nodes=[]
    for i,r in enumerate(M['rami']):
        if 'cols' in r:
            cont='<div class=cols>'+''.join(f'<div class=col>{("<b>"+E_(a)+"</b>") if a else ""}<ul>'+''.join(f'<li>{E_(x)}</li>' for x in b)+'</ul></div>' for a,b in r['cols'])+'</div>'
        else: cont='<ul>'+''.join(f'<li>{E_(x)}</li>' for x in r['c'])+'</ul>'
        bg,bd=COL[r['k']]
        nodes.append(f'<div class="n h" id="h{i}" style="left:{r["x"]}px;width:{r["w"]}px;background:{bg};border-color:{bd}">{E_(r["h"])}</div><div class="n c" id="c{i}" style="left:{r["x"]}px;width:{r["w"]}px;background:{bg};border-color:{bd}">{cont}</div>')
    leg=''.join(f'<span><i style="background:{COL[k][0]};border-color:{COL[k][1]}"></i>{t}</span>' for k,t in LEG)
    pos=json.dumps([r['pos'] for r in M['rami']]); he=json.dumps(hdr_end)
    h=f'''<html><head><meta charset=utf-8><style>{FONTS}html,body{{background:#fff}}
.k{{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}}
.rule{{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}}
.leg{{position:absolute;right:60px;top:20px;display:flex;gap:16px;font:600 17px FigS}}.leg span{{display:flex;align-items:center;gap:6px}}.leg i{{display:inline-block;width:22px;height:16px;border-radius:4px;border:3px solid}}
.foot{{position:absolute;left:60px;bottom:14px;font:600 18px FigS;color:#2060AF;letter-spacing:.05em}}
#tt{{position:absolute;left:60px;top:92px;font:800 44px/1.05 Bri;color:#2060AF}}
.n{{position:absolute;box-sizing:border-box;border:5px solid;border-radius:16px;font:400 34px/1.15 Fig;color:#0B1530;opacity:0}}
.n.h{{font:700 34px/1.1 FigB;text-align:center;padding:10px 14px}}.n.c{{padding:12px 22px}}.n.hl{{box-shadow:0 0 0 9px #FFE600}}
.n ul{{margin:0;padding-left:30px}}.n li{{margin:0}}.cols{{display:flex;gap:30px}}.col{{white-space:nowrap}}.col b{{font:700 34px FigB}}.col ul{{padding-left:28px}}
#ctr{{left:640px;width:640px;text-align:center;font:800 44px/1.1 Bri;padding:14px}}
svg{{position:absolute;left:0;top:0}}path{{fill:none;stroke:#0B1530;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}}</style></head><body>
<div class=k>MAPPA · {E_(M["centro"].upper())}</div><div class=rule></div><div class=leg>{leg}</div><div id=tt>{E_(M["titolo"])}</div>
<svg width=1920 height=1080 id=sv></svg>
<div class="n" id=ctr style="background:#FFDCC6;border-color:#C2410C;top:432px">{E_(M["centro"])}</div>{''.join(nodes)}
<div class=foot>{MAT} · Pagina {pag}</div>
<script>{js_common()}
const POS={pos},HE={he};let ready=false,PATHS=[];
function layout(){{const ctr=document.getElementById('ctr');ctr.style.top='432px';const cr={{x:ctr.offsetLeft,y:432,w:ctr.offsetWidth,h:ctr.offsetHeight}};
 POS.forEach((p,i)=>{{const h=document.getElementById('h'+i),c=document.getElementById('c'+i);
  if(p=='t'){{c.style.top=(417-c.offsetHeight)+'px';h.style.top=(417-c.offsetHeight-14-h.offsetHeight)+'px'}}
  else{{h.style.top='572px';c.style.top=(572+h.offsetHeight+14)+'px'}}
  const sv=document.getElementById('sv');let d='';
  const cx=c.offsetLeft+c.offsetWidth/2,hx=h.offsetLeft+h.offsetWidth/2;
  if(p=='t'){{const y1=c.offsetTop+c.offsetHeight,y0=432,m=(y1+y0)/2;d='M'+cx+' '+y1+' V'+m+' H'+(cr.x+cr.w/2+(i%2?40:-40))+' V'+y0+'M'+hx+' '+(h.offsetTop+h.offsetHeight)+' V'+c.offsetTop}}
  else{{const y0=432+cr.h,y1=h.offsetTop,m=(y0+y1)/2;d='M'+(cr.x+cr.w/2)+' '+y0+' V'+m+' H'+hx+' V'+y1+'M'+hx+' '+(h.offsetTop+h.offsetHeight)+' V'+c.offsetTop}}
  const pa=document.createElementNS('http://www.w3.org/2000/svg','path');pa.setAttribute('d',d);sv.appendChild(pa);PATHS[i]=pa;pa.style.opacity=0}});ready=true}}
function render(t){{if(!ready)layout();const ctr=document.getElementById('ctr');
 const a=ease((t-S[0][0]+0.2)/0.5);ctr.style.opacity=a;ctr.classList.toggle('hl',act(t,0));
 for(let i=0;i<POS.length;i++){{const st=S[i+1];const h=document.getElementById('h'+i),c=document.getElementById('c'+i);
  const ph=ease((t-st[0]+0.2)/0.5),pc=ease((t-(st[0]+HE[i])+0.2)/0.5);
  h.style.opacity=ph;c.style.opacity=pc;PATHS[i].style.opacity=pc;
  h.classList.toggle('hl',t>=st[0]-0.05&&t<st[0]+HE[i]);c.classList.toggle('hl',t>=st[0]+HE[i]&&t<st[0]+st[1]+0.3)}}}}</script></body></html>'''
    return h,steps,D,aud

# -------- altre schede --------
def quiz_scheda(label,sub,n=None):
    D=5.5
    h=f'''<html><head><meta charset=utf-8><style>{BLUE_CSS}
#a{{position:absolute;left:0;width:1920px;top:330px;text-align:center;font:700 40px FigB;letter-spacing:.35em;color:#FFE600;opacity:0}}
#b{{position:absolute;left:100px;width:1720px;top:420px;text-align:center;font:800 130px/1.05 Bri;color:#fff;opacity:0}}
#c{{position:absolute;left:100px;width:1720px;top:640px;text-align:center;font:600 48px Fig;color:#ffffffdd;opacity:0}}</style></head><body>
<div id=a>{E_(label)}</div><div id=b>Mettiti alla prova</div><div id=c>{E_(sub)}</div>
<script>{js_common()}
function render(t){{for(const [id,d] of [['a',0.1],['b',0.4],['c',0.9]]){{const e=document.getElementById(id);const p=ease((t-d)/0.6);e.style.opacity=p;e.style.transform='translateY('+(24*(1-p))+'px)'}}}}</script></body></html>'''
    return h,[],D,[(f'{SND}/quiz.wav',0.5,0.9)]
def verifica(voc,testo):
    dv=voce(voc,testo); D=dv+3.5
    h,_,_,_=quiz_scheda('VERIFICA FINALE',"7 domande · per proseguire serve almeno l'80%")
    h=h.replace('Mettiti alla prova','Verifica finale').replace('>VERIFICA FINALE<','>ULTIMO PASSO<')
    return h,[[1.5,dv]],D,[(f'{SND}/quiz.wav',0.5,0.9),(f'{VOX}/{voc}.wav',1.5,1.0)]
def intro_compiti():
    h,_,_,_=quiz_scheda('','')
    h=h.replace('Mettiti alla prova','Compiti').replace("<div id=a></div>","<div id=a>PER CASA</div>").replace('<div id=c></div>','<div id=c>Svolgi e consegna</div>')
    return h,[],3.5,[(f'{SND}/titolo.wav',0.0,0.9)]
def compiti(voc,testo,tasks,final,times):
    """tasks: testi esatti; times: [t_inizio,...,t_fine_riga_finale] gia nella scala della voce (dopo 'Rispondi...')"""
    dv=voce(voc,testo); s0=1.0; D=dv+s0+2.5
    st=[[round(s0+a,2),round(b-a,2)] for a,b in zip(times[:-1],times[1:])]
    cards=''.join(f'<div class=r id=r{k}><b>{k+1}</b>{E_(x)}</div>' for k,x in enumerate(tasks+[final]))
    h=f'''<html><head><meta charset=utf-8><style>{BLUE_CSS}
#t{{position:absolute;left:100px;top:96px;font:800 64px/1 Bri;color:#fff}}
.r{{position:absolute;left:100px;width:1720px;box-sizing:border-box;padding:12px 30px 12px 90px;border-radius:16px;border:3px solid #ffffff44;background:#ffffff12;font:500 31px/1.25 Fig;color:#fff;opacity:0}}
.r b{{position:absolute;left:26px;top:10px;font:800 44px Bri;color:#FFE600}}
.r.on{{border-color:#FFE600;box-shadow:0 0 0 6px #FFE60088;background:#ffffff24}}
#fin{{}}</style></head><body><div class=k>COMPITI</div><div id=band2></div><div id=t>Compiti</div>{cards}
<script>{js_common()}
function render(t){{const a=ease(t/0.6);document.getElementById('t').style.opacity=a;let y=180;
for(let k=0;k<S.length;k++){{const e=document.getElementById('r'+k);e.style.top=y+'px';y+=e.offsetHeight+16;const p=stp(t,k);e.style.opacity=p;e.style.transform='translateY('+(18*(1-p))+'px)';e.classList.toggle('on',act(t,k))}}}}</script></body></html>'''
    h=h.replace('<b>6</b>','<b>✓</b>')
    return h,st,D,[(f'{VOX}/{voc}.wav',s0,1.0)]

def frasi(testo): return [x.strip() for x in re.split(r'(?<=[\.\?!])\s+',testo) if x.strip()]
def tempi_frasi(voc,testo,s0):
    """[(inizio,dur)] per ogni frase: da ASR se la voce e reale, altrimenti proporzionale"""
    fr=frasi(testo); dv=voce(voc,testo); res=[]
    if voc not in PLACEHOLDER:
        try:
            from align import inizio_frase
            ts=[];da=0
            for f in fr:
                t,j=inizio_frase(voc,f,da)
                ts.append(t); 
                if j is not None: da=j+1
            if all(t is not None for t in ts):
                ts.append(dv); return [(round(s0+ts[i],2),round(ts[i+1]-ts[i],2)) for i in range(len(fr))],fr,dv
        except Exception as e: print('ASR non disponibile',e)
    tot=sum(len(f) for f in fr);acc=0
    for f in fr: res.append((round(s0+dv*acc/tot,2),round(dv*len(f)/tot,2))); acc+=len(f)
    return res,fr,dv
def insert(label,voc,testo,img,tit=None):
    s0=1.0; T,fr,dv=tempi_frasi(voc,testo,s0); D=s0+dv+1.8
    titolo=fr[0]; corpo=fr[1:]; Tc=T[1:]
    cards=''.join(f'<div class=card id=c{i}>{E_(x)}</div>' for i,x in enumerate(corpo))
    h=f'''<html><head><meta charset=utf-8><style>{FONTS}html,body{{background:#fff}}
.k{{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}}
.rule{{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}}
#tt{{position:absolute;left:60px;top:104px;width:900px;font:800 54px/1.08 Bri;color:#2060AF}}
#cards{{position:absolute;left:60px;top:300px;width:900px}}
.card{{position:absolute;left:0;width:900px;box-sizing:border-box;padding:16px 26px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 36px/1.3 Fig;opacity:0;box-shadow:0 6px 18px rgba(80,90,110,.12)}}
.card.on{{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}}
#im{{position:absolute;left:1020px;top:110px;width:840px;height:870px;overflow:hidden;border-radius:12px;box-shadow:0 8px 24px rgba(80,90,110,.3);background:#fff}}
#im img{{position:absolute;left:50%;top:50%;max-width:none;height:100%;transform:translate(-50%,-50%)}}
.foot{{position:absolute;left:60px;bottom:24px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em}}</style></head><body>
<div class=k>{E_(label)}</div><div class=rule></div><div id=tt>{E_(titolo)}</div><div id=cards>{cards}</div>
<div id=im><img id=ii src="file://{img}"></div><div class=foot>{MAT}</div>
<script>{js_common()}
const TT={json.dumps([list(x) for x in Tc])};
function render(t){{const a=ease(t/0.6);document.getElementById('tt').style.opacity=a;const z=1+0.06*Math.min(1,t/{D});document.getElementById('ii').style.transform='translate(-50%,-50%) scale('+z+')';
let cur=-1;TT.forEach((x,i)=>{{if(t>=x[0])cur=i}});const base=Math.floor(Math.max(cur,0)/3)*3;let y=0;
TT.forEach((x,i)=>{{const e=document.getElementById('c'+i);const grp=Math.floor(i/3)==Math.floor(Math.max(cur,0)/3);
 if(!grp){{e.style.opacity=0;return}}
 if(i==base)y=0;e.style.top=y+'px';y+=e.offsetHeight+20;const p=ease((t-x[0]+0.05)/0.4);e.style.opacity=p;e.style.transform='translateY('+(16*(1-p))+'px)';e.classList.toggle('on',i==cur)}})}}</script></body></html>'''
    return h,[[s0,dv]],D,[(f'{VOX}/{voc}.wav',s0,1.0)]
def ripasso(title,voc,testo,pag=None):
    T,fr,dv=tempi_frasi(voc,testo,1.2); D=1.2+dv+2.0
    # titolo = prima frase "Ripasso."? usa tutte le frasi come righe
    h,_,_,_=righe('RIPASSO',title,fr,[voc]*len(fr),fr,'repaso',lsize=40)
    # sostituisce i passi con i tempi per frase
    return h,[[a,b] for a,b in T],D,[(f'{SND}/repaso.wav',0.0,0.9),(f'{VOX}/{voc}.wav',1.2,1.0)]
