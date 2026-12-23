import json,os,sys
sys.path.insert(0,'/work/build')
import lesson_data as L, voices as V
S='/work/sc'; os.makedirs(S,exist_ok=True)
CSS="""
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
.lab{position:absolute;left:60px;top:30px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}
.tit{position:absolute;left:60px;top:62px;font:400 56px/1.05 Bri;color:#2060AF}
.foot{position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#2060AF;letter-spacing:.03em}
.dark{background:#0B1530;color:#fff}
.dark .foot{color:#9DB8E8}
canvas#bg{position:absolute;left:0;top:0}
"""
JS_COMMON="""
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
const fin=(t,a,d)=>ease((t-a)/(d||0.5));
function bgdraw(t){const c=document.getElementById('bg');if(!c)return;const g=c.getContext('2d');g.clearRect(0,0,1920,1080);
 const gr=g.createLinearGradient(0,0,1920,1080);gr.addColorStop(0,'#0B1530');gr.addColorStop(1,'#14306B');g.fillStyle=gr;g.fillRect(0,0,1920,1080);
 for(let i=0;i<7;i++){const x=960+Math.cos(t*0.25+i*1.7)*(500+i*60),y=540+Math.sin(t*0.21+i*2.3)*(300+i*25),r=120+i*38;
  const rg=g.createRadialGradient(x,y,0,x,y,r);rg.addColorStop(0,'rgba(80,140,230,0.22)');rg.addColorStop(1,'rgba(80,140,230,0)');g.fillStyle=rg;g.beginPath();g.arc(x,y,r,0,7);g.fill();}}
"""
def write(name,body,data,js,dark=False,extra_css=''):
    h=f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra_css}</style></head><body class='{'dark' if dark else ''}'>{'<canvas id=bg width=1920 height=1080></canvas>' if dark else ''}{body}<script>const D={json.dumps(data,ensure_ascii=False)};{JS_COMMON}{js}</script></body></html>"
    p=f'{S}/{name}.html'; open(p,'w').write(h); return p
def foot(page): return f"<div class='foot'>{L.MATERIA}{' · Pagina '+str(page) if page else ''}</div>"

# ---------- scheda titolo argomento (blu) ----------
def title_card(n,titolo,dur=4.7):
    body=f"<div id=k style='position:absolute;left:140px;top:360px;font:700 30px FigB;letter-spacing:.2em;color:#9DB8E8'>ARGOMENTO {n}</div><div id=t style='position:absolute;left:136px;top:410px;width:1600px;font:400 110px/1.05 Bri;color:#fff'>{titolo}</div><div id=r style='position:absolute;left:140px;top:380px;width:0;height:6px;background:#FFE600'></div>"
    js="function render(t){bgdraw(t);const k=document.getElementById('k'),T=document.getElementById('t'),r=document.getElementById('r');k.style.opacity=fin(t,0.2);T.style.opacity=fin(t,0.5,0.7);T.style.transform='translateY('+(30*(1-fin(t,0.5,0.7)))+'px)';r.style.width=(300*fin(t,0.1,0.8))+'px';r.style.top='338px';}"
    return write(f'T{n}',body,{},js,dark=True),dur,[0.2,0.5]
def quiz_card(n,dur=3.6):
    body="<div style='position:absolute;left:140px;top:330px;font:700 30px FigB;letter-spacing:.2em;color:#FFE600' id=k>METTITI ALLA PROVA</div><div id=t style='position:absolute;left:136px;top:380px;font:400 180px Bri;color:#fff'>Quiz</div><div id=s style='position:absolute;left:140px;top:620px;font:600 44px FigS;color:#CFE0FF'>5 domande · per continuare serve almeno l'80%</div>"
    js="function render(t){bgdraw(t);for(const id of ['k','t','s']){const e=document.getElementById(id);const a=id=='k'?0.4:id=='t'?0.5:0.9;e.style.opacity=fin(t,a,0.5);e.style.transform='translateY('+(24*(1-fin(t,a,0.5)))+'px)'}}"
    return write(f'Q{n}',body,{},js,dark=True),dur,[0.4,0.5,0.9]
def block_card(name,label,title,sub,dur):
    body=f"<div id=k style='position:absolute;left:140px;top:330px;font:700 30px FigB;letter-spacing:.2em;color:#FFE600'>{label}</div><div id=t style='position:absolute;left:136px;top:380px;width:1640px;font:400 120px/1.05 Bri;color:#fff'>{title}</div><div id=s style='position:absolute;left:140px;top:640px;width:1500px;font:600 44px/1.3 FigS;color:#CFE0FF'>{sub}</div>"
    js="function render(t){bgdraw(t);for(const id of ['k','t','s']){const e=document.getElementById(id);const a=id=='k'?0.3:id=='t'?0.5:1.0;e.style.opacity=fin(t,a,0.5);e.style.transform='translateY('+(24*(1-fin(t,a,0.5)))+'px)'}}"
    return write(name,body,{},js,dark=True),dur,[0.3,0.5,1.0]

# ---------- copertina ----------
def cover(variant,dur,items_t,page=None):
    """variant 'a' (voce di benvenuto, senza tondo) | 'b' (introduzione della prof, con tondo)"""
    tondo=variant=='b'
    body=f"""<div class=lab style='left:100px;top:150px;font-size:26px'>{L.MATERIA}</div>
<div id=t1 style='position:absolute;left:96px;top:205px;width:1100px;font:400 120px/1.02 Bri;color:#0B1530'>{L.TITOLO}</div>
<div id=s1 style='position:absolute;left:100px;top:470px;font:600 34px FigS;color:#2060AF'>Tecnico Sistema Moda · III e IV anno</div>
<div id=li style='position:absolute;left:100px;top:540px;width:1000px;font:400 40px/1.6 Fig'></div>
<img id=fig src='file:///work/img/IMG_COPERTINA.png' style='position:absolute;right:100px;top:60px;height:960px;opacity:0' onerror="this.style.display='none'">
<div class=foot style='left:100px'>{L.MATERIA}</div>
{"<div id=ring style='position:absolute;left:1560px;top:124px;width:220px;height:220px;border-radius:50%;border:6px solid #FFE600;box-sizing:border-box;box-shadow:0 8px 20px rgba(80,90,110,.3);background:#fff'></div><div id=band style='position:absolute;left:1480px;top:368px;width:380px;box-sizing:border-box;padding:14px 18px;background:#FFE600;border-radius:8px;text-align:center;box-shadow:0 6px 14px rgba(80,90,110,.25)'><div style='font:700 32px/1.15 FigB'>Prof.ssa Piera Caputi</div><div style='font:600 19px/1.25 FigS;margin-top:6px'>"+L.MATERIA+"</div></div>" if tondo else ""}"""
    items=[f"{i+1}. {a[1]}" for i,a in enumerate(L.ARG)]
    data={'items':items,'it':items_t,'tondo':tondo}
    js="""const li=document.getElementById('li');D.items.forEach((x,i)=>{const d=document.createElement('div');d.textContent=x;d.style.opacity=0;li.appendChild(d)});
function render(t){const f=(id,a,d)=>{const e=document.getElementById(id);e.style.opacity=fin(t,a,d||0.6);e.style.transform='translateY('+(20*(1-fin(t,a,d||0.6)))+'px)'};f('t1',0.2,0.8);f('s1',0.8);
 document.getElementById('fig').style.opacity=fin(t,0.4,1.2);
 [...li.children].forEach((d,i)=>{const e=fin(t,D.it[i]);d.style.opacity=e;d.style.transform='translateY('+(16*(1-e))+'px)'});
 if(D.tondo){document.getElementById('ring').style.opacity=1;}}"""
    return write('cover_'+variant,body,data,js),dur,[0.2,0.8]+items_t

# ---------- approfondimento ----------
def insert(n,img,titolo,callouts,anchors,vname,page,dur):
    body=f"""<div class=lab>Approfondimento</div><div class=tit style='width:1700px'>{titolo}</div>
<div style='position:absolute;left:60px;top:170px;width:880px;height:820px;display:flex;align-items:center;justify-content:center;background:#fff;border-radius:18px;box-shadow:0 10px 30px rgba(80,90,110,.22);overflow:hidden'><img id=im src='file:///work/img/{img}.png' style='max-width:100%;max-height:100%;transform-origin:50% 50%' onerror="this.style.display='none'"></div>
<div id=cl></div>{foot(page)}"""
    data={'c':callouts,'a':anchors,'dur':dur}
    js="""const cl=document.getElementById('cl');D.c.forEach((x,i)=>{const e=document.createElement('div');e.className='co';e.innerHTML=x;cl.appendChild(e)});
let laid=false;function layout(){let y=185;[...cl.children].forEach(e=>{e.style.top=y+'px';y+=e.offsetHeight+26});laid=true}
function render(t){if(!laid)layout();const im=document.getElementById('im');im.style.transform='scale('+(1+0.05*Math.min(1,t/D.dur))+')';
 [...cl.children].forEach((e,i)=>{const a=D.a[i],nx=i+1<D.a.length?D.a[i+1]:1e9;const p=fin(t,a-0.2,0.5);const on=t>=a-0.1&&t<nx-0.1;
  e.style.opacity=p*(on?1:0.6);e.style.transform='translateY('+(14*(1-p))+'px)';e.classList.toggle('on',on)})}"""
    css=".co{position:absolute;left:1000px;width:860px;box-sizing:border-box;padding:16px 26px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 38px/1.3 Fig;opacity:0;box-shadow:0 6px 16px rgba(80,90,110,.14)}.co b{font-family:FigB}.co.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}"
    return write(f'IN{n}',body,data,js,extra_css=css),dur,list(anchors)+[0.5]

# ---------- pillola di ripasso (blu) ----------
def pill(n,titolo,lines,anchors,vname,page,dur):
    body=f"<div id=k style='position:absolute;left:100px;top:70px;font:700 28px FigB;letter-spacing:.2em;color:#FFE600'>RIPASSO</div><div id=t style='position:absolute;left:96px;top:110px;width:1700px;font:400 76px/1.05 Bri;color:#fff'>{titolo}</div><div id=ls style='position:absolute;left:100px;top:260px;width:1700px'></div>{foot(page)}"
    data={'l':lines,'a':anchors}
    js="""const ls=document.getElementById('ls');D.l.forEach(x=>{const e=document.createElement('div');e.className='ln';e.innerHTML='<span class=dot></span><span>'+x+'</span>';ls.appendChild(e)});
function render(t){bgdraw(t);document.getElementById('k').style.opacity=fin(t,0.2);document.getElementById('t').style.opacity=fin(t,0.3,0.6);
 [...ls.children].forEach((e,i)=>{const a=D.a[i],nx=i+1<D.a.length?D.a[i+1]:1e9;const p=fin(t,a-0.2,0.5);const on=t>=a-0.1&&t<nx-0.1;e.style.opacity=p*(on?1:0.55);e.style.transform='translateX('+(-30*(1-p))+'px)';e.classList.toggle('on',on)})}"""
    css=".ln{display:flex;gap:22px;align-items:flex-start;margin-bottom:26px;padding:14px 26px;border-radius:14px;font:400 42px/1.3 Fig;color:#fff;opacity:0;border:3px solid transparent;width:1640px}.ln .dot{flex:none;width:20px;height:20px;border-radius:50%;background:#7FA6E6;margin-top:18px}.ln.on{border-color:#FFE600;background:rgba(255,230,0,.10)}.ln.on .dot{background:#FFE600}"
    return write(f'R{n}',body,data,js,dark=True,extra_css=css),dur,list(anchors)

# ---------- glossario ----------
def gloss(terms,anchors,page,dur):
    body=f"<div class=lab>Glossario</div><div class=tit>Le parole da ricordare</div><div id=g></div>{foot(page)}"
    data={'t':terms,'a':anchors}
    js="""const g=document.getElementById('g');D.t.forEach((x,i)=>{const e=document.createElement('div');e.className='gt';e.style.left=(60+(i%2)*920)+'px';e.style.top=(165+Math.floor(i/2)*138)+'px';e.innerHTML='<b>'+x[0]+'</b> '+x[1];g.appendChild(e)});
function render(t){D.a.forEach((a,i)=>{const e=g.children[i];const nx=i+1<D.a.length?D.a[i+1]:1e9;const p=fin(t,a-0.2,0.5);const on=t>=a-0.1&&t<nx-0.1;e.style.opacity=p*(on?1:0.6);e.style.transform='translateY('+(14*(1-p))+'px)';e.classList.toggle('on',on)})}"""
    css=".gt{position:absolute;width:880px;height:118px;box-sizing:border-box;padding:10px 24px;border-radius:14px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 31px/1.22 Fig;opacity:0;display:flex;align-items:center;box-shadow:0 5px 14px rgba(80,90,110,.14)}.gt b{font-family:FigB;color:#2060AF;margin-right:10px}.gt.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}.gt>*{display:inline}"
    css+=".gt{display:block;padding-top:14px}"
    return write('GL',body,data,js,extra_css=css),dur,list(anchors)

# ---------- ripasso finale (blu) ----------
def ripasso(blocks,anchors,page,dur):
    body=f"<div id=k style='position:absolute;left:100px;top:60px;font:700 28px FigB;letter-spacing:.2em;color:#FFE600'>RIPASSO FINALE</div><div id=t style='position:absolute;left:96px;top:100px;font:400 70px/1.05 Bri;color:#fff'>Argomento per argomento</div><div id=ls style='position:absolute;left:100px;top:215px'></div>{foot(page)}"
    data={'b':blocks,'a':anchors}
    js="""const ls=document.getElementById('ls');D.b.forEach((x,i)=>{const e=document.createElement('div');e.className='bk';e.style.left=((i%2)*870)+'px';e.style.top=(Math.floor(i/2)*268)+'px';e.innerHTML='<b>'+x[0]+'</b><span>'+x[1]+'</span>';ls.appendChild(e)});
function render(t){bgdraw(t);D.a.forEach((a,i)=>{const e=ls.children[i];const nx=i+1<D.a.length?D.a[i+1]:1e9;const p=fin(t,a-0.2,0.5);const on=t>=a-0.1&&t<nx-0.1;e.style.opacity=p*(on?1:0.6);e.style.transform='translateY('+(14*(1-p))+'px)';e.classList.toggle('on',on)})}"""
    css=".bk{position:absolute;width:830px;height:238px;box-sizing:border-box;padding:18px 28px;border-radius:16px;border:3px solid transparent;background:rgba(255,255,255,.07);opacity:0;color:#fff}.bk b{display:block;font:700 36px FigB;color:#FFE600;margin-bottom:8px}.bk span{font:400 32px/1.3 Fig}.bk.on{border-color:#FFE600;background:rgba(255,230,0,.10)}"
    return write('RF',body,data,js,dark=True,extra_css=css),dur,list(anchors)

# ---------- mappa ----------
COL={'root':('#FFDCC6','#C2410C'),'kw':('#FFF3BF','#A16207'),'date':('#DCEEFB','#1D4ED8'),'ex':('#DDF3E4','#15803D'),'cons':('#EBDDF7','#7E22CE')}
def mapscene(name,title,nodes,anchors,page,dur,coda=4.0):
    """nodes: dict(id,txt,x,y,w,h,col,parent,lst(bool)) ; txt per le liste: lista di righe"""
    body=f"<div class=lab>Mappa</div><div class=tit style='width:1100px;font-size:50px'>{title}</div><div id=leg></div><svg id=sv width=1920 height=1080 style='position:absolute;left:0;top:0'></svg><div id=nd></div>{foot(page)}"
    data={'n':nodes,'a':anchors,'COL':COL,'dur':dur,'coda':coda}
    js="""const nd=document.getElementById('nd'),sv=document.getElementById('sv');
const leg=document.getElementById('leg');[['root','concetto centrale'],['date','date e sequenze'],['kw','parole chiave'],['ex','esempi e opere'],['cons','conseguenze']].forEach(([k,n])=>{const s=document.createElement('span');s.innerHTML='<i style="background:'+D.COL[k][0]+';border-color:'+D.COL[k][1]+'"></i>'+n;leg.appendChild(s)});
const byid={};D.n.forEach(n=>{const e=document.createElement('div');e.className='nn'+(n.lst?' ls':'');e.style.cssText+='left:'+n.x+'px;top:'+n.y+'px;width:'+n.w+'px;'+(n.h?'height:'+n.h+'px;':'')+'background:'+D.COL[n.col][0]+';border-color:'+D.COL[n.col][1];
 if(n.fs)e.style.fontSize=n.fs+'px';
 e.innerHTML=n.lst?n.txt.map(r=>r.startsWith('#')?'<div class=sub>'+r.slice(1)+'</div>':'<div class=it>'+r+'</div>').join(''):'<span>'+n.txt+'</span>';nd.appendChild(e);n.el=e;byid[n.id]=n});
D.n.forEach(n=>{if(n.parent){const p=byid[n.parent];const l=document.createElementNS('http://www.w3.org/2000/svg','path');l.setAttribute('stroke','#0B1530');l.setAttribute('stroke-width','5');l.setAttribute('fill','none');l.setAttribute('stroke-linecap','round');sv.appendChild(l);n.ln=l;n.p=p}});
let laid=false;function layout(){D.n.forEach(n=>{n.W=n.el.offsetWidth;n.H=n.el.offsetHeight});D.n.forEach(n=>{if(n.parent){const p=n.p;const x1=p.x+p.W/2,y1=p.y+p.H,x2=n.x+n.W/2,y2=n.y;const ym=(y1+y2)/2;n.ln.setAttribute('d','M'+x1+' '+y1+' L'+x1+' '+ym+' L'+x2+' '+ym+' L'+x2+' '+y2);n.len=n.ln.getTotalLength()}});laid=true}
function render(t){if(!laid)layout();
 D.n.forEach((n,i)=>{const a=D.a[i],nx=i+1<D.a.length?D.a[i+1]:D.dur-D.coda+0.3;const p=fin(t,a-0.25,0.5);const on=t>=a-0.1&&t<nx-0.05;
  n.el.style.opacity=p;n.el.style.transform='translateY('+(16*(1-p))+'px)';n.el.classList.toggle('hl',on);
  if(n.ln){const q=fin(t,a-0.6,0.5);n.ln.style.strokeDasharray=n.len;n.ln.style.strokeDashoffset=n.len*(1-q);n.ln.style.opacity=q>0?1:0}})}"""
    css=""".nn{position:absolute;box-sizing:border-box;border:5px solid;border-radius:18px;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 18px;font:700 36px/1.15 FigB;color:#0B1530;opacity:0;text-transform:none}
.nn.ls{display:block;text-align:left;font:400 34px/1.22 Fig;padding:14px 22px}.nn .it{padding-left:34px;text-indent:-26px;margin:3px 0}.nn .it::before{content:'• ';font-weight:700}.nn .sub{font:700 34px FigB;margin-top:4px}
.nn.hl{box-shadow:0 0 0 9px #FFE600}
#leg{position:absolute;right:50px;top:28px;display:flex;gap:18px;font:600 20px FigS}#leg span{display:flex;align-items:center;gap:7px}#leg i{display:inline-block;width:26px;height:18px;border-radius:5px;border:3px solid}"""
    return write(name,body,data,js,extra_css=css),dur,[x for x in anchors]

# ---------- compiti ----------
def compiti(qs,anchors,page,dur):
    body=f"<div class=lab>Compiti</div><div class=tit>Rispondi alle seguenti domande</div><div id=c></div>{foot(page)}"
    data={'q':qs,'a':anchors}
    js="""const c=document.getElementById('c');D.q.forEach((x,i)=>{const e=document.createElement('div');e.className='cq'+(i==D.q.length-1?' last':'');e.innerHTML=x;c.appendChild(e)});
function render(t){D.a.forEach((a,i)=>{const e=c.children[i];const nx=i+1<D.a.length?D.a[i+1]:1e9;const p=fin(t,a-0.2,0.5)*(1-fin(t,nx-0.25,0.35));e.style.opacity=p;e.style.transform='translateY('+(18*(1-fin(t,a-0.2,0.5)))+'px)';})}"""
    css=".cq{position:absolute;left:120px;top:200px;width:1680px;box-sizing:border-box;padding:34px 44px;border-radius:20px;background:#F4F6FA;border:3px solid #2060AF;box-shadow:0 0 0 9px #FFE600;font:400 48px/1.4 Fig;opacity:0}.cq.last{top:330px;font:700 54px/1.4 FigB;color:#2060AF;text-align:center}"
    return write('COMPITI',body,data,js,extra_css=css),dur,list(anchors)
