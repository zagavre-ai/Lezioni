# Schermate della mappa di Pirandello (lez14 P2): dati + HTML con layout in JS
import json
TITOLO = "Che cosa sappiamo di Luigi Pirandello: la vita, le tematiche e le opere?"
COL = dict(
  centro=('#FFD3B8','#E0763A'), data=('#CFE8FA','#2F8FD0'), parola=('#FFF1B8','#C79A00'),
  esempio=('#CDF3DF','#2FA36B'), conseg=('#E4D8F8','#7B5BC4'))
def N(id,t,c,k=None): return dict(id=id,t=t,c=c,k=k or [])
CEN=lambda k: N('c','LUIGI PIRANDELLO','centro',k)
V=[('v1',"1867 - nasce ad Agrigento, da famiglia benestante"),
   ('v2',"1886 - studia a Palermo, poi Roma, infine nel 1889 a Bonn (Germania): Laurea in Lettere"),
   ('v3',"1892 - torna in Italia"),
   ('v4',"1894 - si sposa e va a vivere a Roma dove insegna Letteratura"),
   ('v5',"1903 - la zolfatara di famiglia è distrutta: precarie condizioni economiche"),
   ('v6',"la moglie comincia ad avere disturbi mentali"),
   ('v7',"anni Venti: comincia il successo delle opere teatrali"),
   ('v8',"1934: premio Nobel per la letteratura"),
   ('v9',"1936 - Muore a Roma")]
vn=lambda ids:[N(i,t,'data') for i,t in V if i in ids]
INTRO=N('i1',"introduce in letteratura",'parola',[N('i2',"- l'ironia,\n- l'umorismo\n- crisi delle certezze",'conseg')])
TEM=N('t1',"tematiche",'parola',[
  N('t2',"la condizione di sofferenza e assurdità dell'esistenza umana",'parola',[
     N('t3',"difficoltà a distinguere la realtà dall'apparenza",'parola'),
     N('t4',"l'individuo vive con addosso una maschera",'parola'),
     N('t5',"rapporti inautentici",'parola'),
     N('t6',"casualità",'parola')]),
  N('t7',"vicende curiose e paradossali",'parola'),
  N('t8',"i suoi personaggi soffrono la solitudine e l'incomunicabilità",'parola')])
def L(i,a,b=None): return N(i,a+(' '+b if b else ''),'esempio')
SCREENS=[
 dict(id='S1',pagina=32,fs=42,cols=[330,260,1100,0],root=CEN([N('vita','vita','parola',vn(['v1','v2','v3','v4','v5']))]),
      t0=0.0,t1=36.25,
      steps=[('c',0.2,4.6),('vita',5.0,7.5),('v1',7.65,12.2),('v2',12.55,21.6),('v3',22.0,24.7),('v4',24.97,30.1),('v5',30.37,36.25)]),
 dict(id='S2',pagina=33,fs=40,cols=[330,260,1100,0],root=CEN([N('vita','vita','parola',vn(['v6','v7','v8','v9'])),INTRO]),
      pre=['c','vita'],t0=36.25,t1=57.2,
      steps=[('v6',36.4,39.1),('v7',39.27,42.7),('v8',42.95,47.0),('v9',47.24,50.3),('i1',50.69,51.8),('i2',51.9,57.2)]),
 dict(id='S3',pagina=34,cols=[330,240,520,540],root=CEN([TEM]),pre=['c'],t0=57.2,t1=79.4,
      steps=[('t1',57.45,59.4),('t2',59.65,63.1),('t3',63.33,66.3),('t4',66.44,68.7),('t5',68.8,70.4),('t6',70.5,72.2),('t7',72.39,74.5),('t8',74.66,79.4)]),
 dict(id='S4',pagina=35,fs=42,cols=[330,220,340,780],root=CEN([N('o1','opere','parola',[
      N('o2','novelle','esempio',[L('o3',"Novelle per un anno","(dal 1894)")]),
      N('o4','romanzi','esempio',[L('o5',"L'esclusa","1901"),L('o6',"Il fu Mattia Pascal","1904"),L('o7',"Uno nessuno e centomila","1926")])])]),
      pre=['c'],t0=79.4,t1=95.3,
      steps=[('o1',79.6,81.7),('o2',81.8,82.6),('o3',82.7,85.8),('o4',85.93,86.6),('o5',86.7,88.95),('o6',89.0,91.7),('o7',91.8,95.3)]),
 dict(id='S5',pagina=36,fs=38,cols=[330,220,340,800],root=CEN([N('o1','opere','parola',[
      N('o8','testi teatrali','esempio',[L('o9',"Così è se (se vi pare)","1917"),L('o10',"Il berretto a sonagli","1917"),L('o11',"Il gioco delle parti","1918"),
        L('o12',"Sei personaggi in cerca di autore","1921"),L('o13',"Enrico IV","1921"),L('o14',"Questa sera si recita a soggetto","1929")]),
      N('o15','saggi','esempio',[L('o16',"L'umorismo","1908")])])]),
      pre=['c','o1'],t0=95.3,t1=120.45,
      steps=[('o8',95.43,96.7),('o9',96.84,99.6),('o10',99.7,102.9),('o11',103.0,106.0),('o12',106.18,109.4),('o13',109.6,112.2),('o14',112.42,116.3),('o15',116.52,117.9),('o16',118.0,120.45)]),
]
OVER=dict(id='S6',pagina=37,cols=[0,0,0,0],over=True)
def html(S,visibili,evid,fontdir):
    cc=json.dumps(COL)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'BG';src:url('{fontdir}/BricolageGrotesque-ExtraBold.ttf');font-weight:800}}
@font-face{{font-family:'FT';src:url('{fontdir}/Figtree-Regular.ttf');font-weight:400}}
@font-face{{font-family:'FT';src:url('{fontdir}/Figtree-SemiBold.ttf');font-weight:600}}
@font-face{{font-family:'FT';src:url('{fontdir}/Figtree-Bold.ttf');font-weight:700}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;background:#fff;overflow:hidden;font-family:FT;color:#0B1530}}
#logo{{position:absolute;left:60px;top:30px;height:54px}}
#tit{{position:absolute;left:60px;top:98px;width:1230px;font-family:BG;font-weight:800;font-size:44px;line-height:1.08;color:#2060AF}}
#leg{{position:absolute;left:1330px;top:26px;width:560px;display:grid;grid-template-columns:1fr;row-gap:5px}}
.lg{{display:flex;align-items:center;font-weight:700;font-size:30px;line-height:36px}}
.sw{{width:44px;height:30px;border-radius:7px;border:4px solid;margin-right:16px;flex:none}}
#ft{{position:absolute;left:60px;right:60px;bottom:22px;border-top:2px solid #D5DBE6;padding-top:10px;display:flex;justify-content:space-between;font-weight:700;font-size:22px;letter-spacing:.06em;color:#2060AF}}
.nd{{position:absolute;border:4px solid;border-radius:14px;padding:10px 16px;font-weight:600;font-size:{S.get('fs',34)}px;line-height:{int(S.get('fs',34)*1.2)}px;white-space:pre-line;display:flex;flex-direction:column;justify-content:center;box-shadow:0 6px 14px rgba(11,21,48,.14)}}
.nd.cen{{font-family:BG;font-weight:800;font-size:44px;line-height:48px;text-align:center}}

.nd.hl{{background:#FFE600!important;border-color:#0B1530!important;border-width:7px;padding:7px 13px}}
svg{{position:absolute;left:0;top:0}}
</style></head><body>
<img id="logo" src="{fontdir}/logo.svg"><div id="tit">{TITOLO}</div>
<div id="leg">
<div class="lg"><span class="sw" style="background:#FFD3B8;border-color:#E0763A"></span>concetto centrale</div>
<div class="lg"><span class="sw" style="background:#CFE8FA;border-color:#2F8FD0"></span>date e sequenze</div>
<div class="lg"><span class="sw" style="background:#FFF1B8;border-color:#C79A00"></span>parole chiave</div>
<div class="lg"><span class="sw" style="background:#CDF3DF;border-color:#2FA36B"></span>esempi e opere</div>
<div class="lg"><span class="sw" style="background:#E4D8F8;border-color:#7B5BC4"></span>conseguenze</div></div>
<svg width="1920" height="1080" id="sv"></svg><div id="mp"></div>
<div id="ft"><span>LETTERATURA ITALIANA V</span><span>Pagina {S['pagina']}</span></div>
<script>
const COL={cc};const S={json.dumps(S)};const VIS=new Set({json.dumps(visibili)});const HL={json.dumps(evid)};
const TOP=260,BOT=1010,GAP=20;
const mp=document.getElementById('mp'),sv=document.getElementById('sv');document.fonts.load('34px FT');document.fonts.load('600 34px FT');document.fonts.load('800 44px BG');
function mk(n,w){{const d=document.createElement('div');d.className='nd'+(n.c=='centro'?' cen':'');d.id='n_'+n.id;
 const [bg,bd]=COL[n.c];d.style.background=bg;d.style.borderColor=bd;d.style.width=w+'px';
 const lines=n.t.split('\\n');d.innerHTML=lines.map((l,i)=>'<div'+(i>0&&n.c=='esempio'?' class="d"':'')+'>'+l+'</div>').join('');
 d.style.visibility='hidden';mp.appendChild(d);n.el=d;n.h=d.offsetHeight;return d;}}
function walk(n,lv,f){{f(n,lv);n.k.forEach(k=>walk(k,lv+1,f));}}
function sub(n){{if(!n.k.length){{n.sh=n.h;return n.sh;}}let s=0;n.k.forEach(k=>s+=sub(k));s+=GAP*(n.k.length-1)+(n.k.length>1?8:0);n.sh=Math.max(n.h,s);return n.sh;}}
function place(n,y0,lv){{ // y0 = top of the band
 if(!n.k.length){{n.y=y0+n.sh/2;return;}}
 let y=y0+(n.sh-(n.k.reduce((a,k)=>a+k.sh,0)+GAP*(n.k.length-1)+(n.k.length>1?8:0)))/2;
 n.k.forEach(k=>{{place(k,y,lv+1);y+=k.sh+GAP+(n.k.length>1?8/(n.k.length-1):0);}});
 n.y=(n.k[0].y+n.k[n.k.length-1].y)/2;}}
document.fonts.ready.then(()=>{{
function edge(x1,y1,x2,y2){{const m=(x2-x1)/2;const p=document.createElementNS('http://www.w3.org/2000/svg','path');
 p.setAttribute('d',`M${{x1}} ${{y1}} C${{x1+m}} ${{y1}} ${{x2-m}} ${{y2}} ${{x2}} ${{y2}}`);p.setAttribute('stroke','#0B1530');p.setAttribute('stroke-width','4');p.setAttribute('fill','none');sv.appendChild(p);}}
if(!S.over){{
const R=S.root;const W=S.cols;let x=60;const xs=[];for(let i=0;i<4;i++){{xs.push(x);x+=W[i]+(i<3?54:0);}}
walk(R,0,(n,l)=>mk(n,W[l]));
sub(R);place(R,TOP+(BOT-TOP-R.sh)/2,0);

let over=Math.max(0,R.sh-(BOT-TOP));document.title=over>0?('OVERFLOW '+over):'ok';
function pos(n,lv){{const d=n.el;d.style.left=xs[lv]+'px';d.style.top=(n.y-n.h/2)+'px';n.x=xs[lv];n.w=W[lv];}}
walk(R,0,pos);
walk(R,0,(n,lv)=>{{const on=VIS.has(n.id);n.el.style.visibility=on?'visible':'hidden';if(n.id==HL)n.el.classList.add('hl');
 n.k.forEach(k=>{{if(VIS.has(k.id)&&on){{const x1=n.x+n.w,y1=n.y,x2=k.x,y2=k.y;const m=(x2-x1)/2;
  const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',`M${{x1}} ${{y1}} C${{x1+m}} ${{y1}} ${{x2-m}} ${{y2}} ${{x2}} ${{y2}}`);
  p.setAttribute('stroke','#0B1530');p.setAttribute('stroke-width','4');p.setAttribute('fill','none');sv.appendChild(p);}}}});}});

}}else{{
 const cen={{id:'c',t:'LUIGI PIRANDELLO',c:'centro',k:[]}};const CW=320;mk(cen,CW);
 const RR={{id:'rr',k:S.kr,h:0}},RL={{id:'rl',k:S.kl,h:0}};
  const wR=[0,200,500],wL=[0,200,364];
  const cx=60+364+54+200+54;
 [[RR,wR,1],[RL,wL,-1]].forEach(([r,w,dir])=>{{r.k.forEach(k1=>walk(k1,1,(n,l)=>mk(n,w[l])));}});
 const bandH=r=>{{let s=0;r.k.forEach(k=>s+=sub(k));return s+GAP*(r.k.length-1)+16*(r.k.length-1);}};
 [[RR,wR,1],[RL,wL,-1]].forEach(([r,w,dir])=>{{
  const H=bandH(r);let y=TOP+(BOT-TOP-H)/2;
  r.k.forEach(k=>{{place(k,y,1);y+=k.sh+GAP+16;}});
  if(H>BOT-TOP) document.title='OVERFLOW '+(H-(BOT-TOP));
  r.k.forEach(k1=>walk(k1,1,(n,l)=>{{const d=n.el;n.w=w[l];
    if(dir==1){{n.x=cx+CW+54+(l==1?0:w[1]+54);}}else{{n.x=cx-54-w[1]-(l==1?0:w[2]+54);}}
    d.style.left=n.x+'px';d.style.top=(n.y-n.h/2)+'px';d.style.visibility='visible';}}));
  r.k.forEach(k1=>{{const f=(p,n)=>{{n.k.forEach(c=>{{if(dir==1)edge(p.x+p.w,p.y,c.x,c.y);else edge(p.x,p.y,c.x+c.w,c.y);f(n,c);}});}};
    if(dir==1)edge(cx+CW,(TOP+BOT)/2,k1.x,k1.y);else edge(cx,(TOP+BOT)/2,k1.x+k1.w,k1.y);f(k1,k1);}});
 }});
 cen.el.style.left=cx+'px';cen.el.style.top=((TOP+BOT)/2-cen.h/2)+'px';cen.el.style.visibility='visible';
}}
}});</script></body></html>'''

OVER=dict(id='S6',pagina=37,over=True,cols=[0,0,0,0],
  kr=[N('o1','opere','parola',[N('o2','novelle','esempio'),N('o4','romanzi','esempio'),N('o8','testi teatrali','esempio'),N('o15','saggi','esempio')]),
      N('t1','tematiche','parola',[N('t2',"la condizione di sofferenza e assurdità dell'esistenza umana",'parola'),N('t7',"vicende curiose e paradossali",'parola'),N('t8',"i suoi personaggi soffrono la solitudine e l'incomunicabilità",'parola')])],
  kl=[N('vita','vita','parola',[N('v1',V[0][1],'data'),N('v9',V[8][1],'data')]),INTRO])
