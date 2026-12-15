import json,re,sys,os
from lib import *
MAT='Economia e marketing delle aziende della moda'
HTML='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}
.k{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#2060AF;letter-spacing:.04em}
#tt{position:absolute;left:60px;top:96px;width:1360px;font:400 54px/1.1 Bri;color:#2060AF}
#cards{position:absolute;left:60px;top:%(top)spx;width:1360px;display:flex;flex-direction:column;gap:22px}
.card{position:relative;box-sizing:border-box;padding:18px 30px 18px 44px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;
 font:400 40px/1.38 Fig;color:#0B1530;opacity:0;box-shadow:0 6px 18px rgba(100,116,139,.18)}
.card b{font-family:FigB;font-weight:700}
.card:before{content:"";position:absolute;left:16px;top:30px;width:14px;height:14px;border-radius:50%%;background:#CBD5E1}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.card.on:before{background:#FFE600;box-shadow:0 0 0 2px #0B1530}
#sh{position:absolute;left:1526px;top:150px;width:288px;height:288px;border-radius:50%%;box-shadow:0 10px 28px rgba(100,116,139,.45);display:%(tondo)s}
#nome{position:absolute;left:1490px;top:462px;width:360px;padding:10px 0 8px;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;display:%(tondo)s}
#mat{position:absolute;left:1490px;top:520px;width:360px;text-align:center;font:600 24px/1.25 FigS;color:#2060AF;display:%(tondo)s}
#kw{position:absolute;left:1490px;top:640px;width:380px}
#kw h3{margin:0 0 10px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
#kw div{margin:0 0 10px;padding:8px 16px;border-radius:12px;background:#FFF3BF;border:3px solid #A16207;font:600 28px/1.2 FigS}
</style></head><body>
<div class="k" id="lab"></div><div class="rule"></div><div id="tt"></div><div id="cards"></div>
<div id="sh"></div><div id="nome">Prof.ssa Piera Caputi</div><div id="mat">%(mat)s</div>
<div id="kw"><h3>PAROLE CHIAVE</h3></div><div class="foot" id="foot"></div>
<script>
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
let S=null;
function setSlide(s){S=s;document.getElementById('lab').textContent=s.label;document.getElementById('tt').innerHTML=s.title;
 document.getElementById('foot').textContent=s.foot;
 const c=document.getElementById('cards');c.innerHTML='';s.cards.forEach(x=>{const d=document.createElement('div');d.className='card';d.innerHTML=x.html;c.appendChild(d)});
 const k=document.getElementById('kw');k.innerHTML='<h3>PAROLE CHIAVE</h3>'+s.kw.map(x=>'<div>'+x+'</div>').join('');k.style.display=s.kw.length?'block':'none';render(0)}
function height(){return document.getElementById('cards').getBoundingClientRect().height}
function render(t){if(!S)return;const cs=document.getElementById('cards').children;const d=S.dur;
 const fo=1-ease((t-(d-0.3))/0.3);
 let cur=-1;S.cards.forEach((x,i)=>{if(t>=x.t0-0.1)cur=i});
 S.cards.forEach((x,i)=>{const e=cs[i];const p=ease((t-(x.t0-0.15))/0.4);
  e.style.opacity=(p*(i===cur?1:0.62))*fo;e.style.transform='translateY('+(14*(1-p))+'px)';e.classList.toggle('on',i===cur&&t<d-0.3)});
 document.getElementById('kw').style.opacity=ease((t-0.3)/0.5)*fo;document.getElementById('tt').style.opacity=ease(t/0.4)*(t>d-0.3?fo:1)}
</script></body></html>'''
def page_html(top=190,tondo=True):
    return HTML%{'top':top,'tondo':'block' if tondo else 'none','mat':MAT}
SIGLE={'6W':'6W: le sei domande what, who, where, why, how, when','4P':'4P: prodotto, prezzo, distribuzione, promozione','CRM':'CRM: gestione delle relazioni con i clienti','MM6':'MM6: la linea di Margiela per capi femminili e casual','R&S':'R&S: ricerca e sviluppo'}
FIX=[('accumunati','accomunati'),('kanecaron','kanekalon'),('Merrel,','Merrell,'),('Footlocker','Foot Locker')]
def fmt(c):
    t=c['t']
    for a,b in FIX: t=t.replace(a,b)
    t=t.replace('&','&amp;')
    if c['b'] and ':' in t:
        h,r=t.split(':',1); t=f'<b>{h}</b>:{r}'
    return t,c['t']
