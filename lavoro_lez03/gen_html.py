MAT='Economia e marketing delle aziende della moda'
CSS='''
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
#root{position:absolute;inset:0}
.k{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#2060AF;letter-spacing:.04em}
.dark{background:#0B1530}.dark .k,.dark .foot{color:#9DB8E8}.dark .rule{background:#2A3A66}
.bg{position:absolute;inset:0;overflow:hidden}
.blob{position:absolute;border-radius:50%;filter:blur(60px);opacity:.55}
.big{font:400 104px/1.05 Bri;color:#fff}
.card{position:absolute;box-sizing:border-box;padding:18px 30px 18px 44px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.38 Fig;box-shadow:0 6px 18px rgba(100,116,139,.18);opacity:0}
.card b{font-family:FigB}
.card:before{content:"";position:absolute;left:16px;top:30px;width:14px;height:14px;border-radius:50%;background:#CBD5E1}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}.card.on:before{background:#FFE600;box-shadow:0 0 0 2px #0B1530}
.n{position:absolute;box-sizing:border-box;padding:10px 18px;border-radius:16px;font:400 34px/1.25 Fig;color:#0B1530;opacity:0;border:4px solid}
.n.h{font:700 34px/1.2 FigB;text-align:center;display:flex;align-items:center;justify-content:center}
.n.c{font:400 44px/1.15 Bri;text-align:center;display:flex;align-items:center;justify-content:center;border-width:5px}
.n ul{margin:6px 0 0;padding-left:30px}.n li{opacity:0;margin:3px 0}.n .t{opacity:1}
.n.hl{box-shadow:0 0 0 8px #FFE600}
.pes{background:#FFDCC6;border-color:#C2410C}.cel{background:#DCEEFB;border-color:#1D4ED8}.pag{background:#FFF3BF;border-color:#A16207}.men{background:#DDF3E4;border-color:#15803D}.lil{background:#EBDDF7;border-color:#7E22CE}
.leg{position:absolute;right:60px;top:26px;display:flex;gap:16px;font:600 18px FigS}.leg span{display:flex;align-items:center;gap:6px}.leg i{display:inline-block;width:22px;height:16px;border-radius:4px;border:3px solid}
.line{position:absolute;background:#0B1530;opacity:0}
'''
BODY='''<div id="root"></div>
<script>
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
const R=document.getElementById('root');let SC=null;
function el(t,c,s,h){const e=document.createElement(t);if(c)e.className=c;if(s)e.style.cssText=s;if(h!==undefined)e.innerHTML=h;return e}
function foot(txt){return el('div','foot','',txt)}
function bgdark(t){const b=el('div','bg');b.appendChild(el('div','blob','width:700px;height:700px;background:#2060AF;left:'+(200+120*Math.sin(t*.5))+'px;top:'+(100+60*Math.cos(t*.4))+'px'));
 b.appendChild(el('div','blob','width:600px;height:600px;background:#4338CA;left:'+(1100+100*Math.cos(t*.45))+'px;top:'+(400+80*Math.sin(t*.35))+'px;opacity:.4'));return b}
function setScene(s){SC=s;render(0)}
function render(t){R.innerHTML='';const s=SC;R.className=s.dark?'dark':'';document.body.style.background=s.dark?'#0B1530':'#fff';
 const f=T[s.type];f(s,t);
 if(s.foot){R.appendChild(foot(s.foot))}
 const fo=s.fo!==undefined?s.fo:0;if(s.fi&&t<s.fi)R.style.opacity=ease(t/s.fi);else if(fo&&t>s.dur-fo)R.style.opacity=Math.max(0,(s.dur-t)/fo);else R.style.opacity=1}
const T={};
T.title=(s,t)=>{R.appendChild(bgdark(t));R.appendChild(el('div','k','',s.label));R.appendChild(el('div','rule'));
 const a=ease((t-0.2)/0.7);R.appendChild(el('div','big','position:absolute;left:120px;top:380px;width:1680px;opacity:'+a+';transform:translateY('+(30*(1-a))+'px)',s.title));
 R.appendChild(el('div','','position:absolute;left:120px;top:340px;height:8px;background:#FFE600;width:'+(380*ease((t-0.1)/0.8))+'px'));
 if(s.sub)R.appendChild(el('div','','position:absolute;left:120px;top:'+(s.subtop||700)+'px;font:400 44px/1.3 Fig;color:#C7D6F5;opacity:'+ease((t-0.9)/0.6),s.sub))};
T.cover=(s,t)=>{R.appendChild(el('div','k','left:100px;top:150px;font-size:26px',s.mat.toUpperCase()));
 R.appendChild(el('div','','position:absolute;left:100px;top:230px;font:400 150px/1 Bri;opacity:'+ease((t-0.2)/0.7),s.title));
 R.appendChild(el('div','','position:absolute;left:100px;top:420px;font:600 34px FigS;color:#2060AF;opacity:'+ease((t-0.6)/0.6),s.sub));
 s.items.forEach((x,i)=>{const a=ease((t-s.t0[i])/0.5);R.appendChild(el('div','','position:absolute;left:100px;top:'+(520+i*62)+'px;font:400 42px Fig;opacity:'+a+';transform:translateX('+(-30*(1-a))+'px)','<span style="display:inline-block;width:46px;height:46px;border:3px solid #0B1530;border-radius:50%;text-align:center;font:600 30px/44px FigS;margin-right:16px">'+(i+1)+'</span>'+x))});
 if(s.img){R.appendChild(el('div','','position:absolute;right:90px;top:50px;width:520px;height:960px;background:url('+s.img+') center/contain no-repeat;opacity:'+ease((t-0.4)/0.8)))}};
T.cards=(s,t)=>{ // schermate di card (S, GL): s.screens=[{title,cards:[{html,t0}],t0,t1}]
 R.appendChild(el('div','k','',s.label));R.appendChild(el('div','rule'));
 const sc=s.screens.filter(x=>t>=x.t0).pop()||s.screens[0];
 const fo=1-ease((t-(sc.t1-0.3))/0.3);
 R.appendChild(el('div','','position:absolute;left:60px;top:96px;width:'+(s.img?1100:1800)+'px;font:400 54px/1.1 Bri;color:#2060AF;opacity:'+ease((t-sc.t0)/0.4)*fo,s.title));
 let y=200;const w=s.img?1100:1800;let cur=-1;sc.cards.forEach((x,i)=>{if(t>=x.t0-0.1)cur=i});
 sc.cards.forEach((x,i)=>{const p=ease((t-(x.t0-0.15))/0.4);const c=el('div','card','left:60px;top:'+y+'px;width:'+w+'px;opacity:'+(p*(i===cur?1:0.62)*fo)+';transform:translateY('+(14*(1-p))+'px)',x.html);
  if(i===cur&&t<sc.t1-0.3)c.className+=' on';R.appendChild(c);y+=c.offsetHeight+22});
 const im=(cur>=0&&sc.cards[cur].img)||s.img;if(im)R.appendChild(el('div','','position:absolute;right:60px;top:200px;width:640px;height:760px;background:url('+im+') center/contain no-repeat;opacity:'+ease((t-0.5)/0.8)*fo))};
T.pill=(s,t)=>{R.appendChild(bgdark(t));R.appendChild(el('div','k','',s.label));R.appendChild(el('div','rule'));
 R.appendChild(el('div','','position:absolute;left:120px;top:130px;font:400 70px Bri;color:#FFE600;opacity:'+ease((t-0.2)/0.5),s.title));
 const pitch=s.pitch||130,fs=s.fs||46,y0=s.y0||290,pd=s.pd||18;s.lines.forEach((x,i)=>{const a=ease((t-x.t0)/0.45);const on=t>=x.t0&&t<x.t1;R.appendChild(el('div','','position:absolute;left:120px;top:'+(y0+i*pitch)+'px;width:1680px;box-sizing:border-box;padding:'+pd+'px 36px;border-radius:18px;font:400 '+fs+'px/1.25 Fig;color:#fff;border:4px solid '+(on?'#FFE600':'#3B4F86')+';background:'+(on?'rgba(255,230,0,.14)':'rgba(255,255,255,.06)')+';opacity:'+a+';transform:translateY('+(18*(1-a))+'px)',x.html))})};
T.quiz=(s,t)=>{R.appendChild(bgdark(t));R.appendChild(el('div','k','',s.label));R.appendChild(el('div','rule'));
 R.appendChild(el('div','','position:absolute;left:120px;top:330px;font:700 30px FigB;letter-spacing:.14em;color:#FFE600;opacity:'+ease((t-0.3)/0.4),'METTITI ALLA PROVA'));
 R.appendChild(el('div','big','position:absolute;left:120px;top:400px;width:1680px;font-size:90px;opacity:'+ease((t-0.5)/0.5),s.title));
 R.appendChild(el('div','','position:absolute;left:120px;top:690px;font:400 44px Fig;color:#C7D6F5;opacity:'+ease((t-0.9)/0.5),s.sub))};
T.map=(s,t)=>{R.appendChild(el('div','k','',s.label));R.appendChild(el('div','rule'));
 R.appendChild(el('div','leg','',[['pes','concetto centrale'],['cel','date e sequenze'],['pag','parole chiave'],['men','esempi e opere'],['lil','conseguenze']].map(x=>'<span><i class="'+x[0]+'"></i>'+x[1]+'</span>').join('')));
 R.appendChild(el('div','','position:absolute;left:60px;top:92px;width:1800px;font:400 36px/1.15 Bri;color:#2060AF;opacity:'+ease(t/0.5),s.q));
 const lines=[];
 s.nodes.forEach(n=>{ if(n.par){const p=s.nodes.find(z=>z.id===n.par);const a=ease((t-(s.steps[n.step][0]-0.5))/0.5);
   const x1=p.x+p.w/2,y1=p.y+p.h,x2=n.x+n.w/2,y2=n.y;const my=(y1+y2)/2;
   [[x1,y1,x1,my],[Math.min(x1,x2),my,Math.max(x1,x2),my],[x2,my,x2,y2]].forEach(l=>{const d=el('div','line','left:'+(l[0]-2)+'px;top:'+(l[1]-2)+'px;width:'+(Math.max(4,l[2]-l[0]+4))+'px;height:'+(Math.max(4,l[3]-l[1]+4))+'px;opacity:'+a);R.appendChild(d)})}});
 s.nodes.forEach(n=>{const st=s.steps[n.step];const a=ease((t-(st[0]-0.3))/0.45);
  const act=s.steps.some((q,i)=>(n.act||[n.step]).includes(i)&&t>=q[0]-0.15&&t<q[0]+q[1]+0.3);
  let h='';
  if(n.items){h=(n.intro?'<div>'+n.intro+'</div>':'')+'<ul>'+n.items.map(it=>{const ts=s.steps[it[1]][0];return '<li style="opacity:'+ease((t-ts+0.3)/0.4)+'">'+it[0]+'</li>'}).join('')+'</ul>'+(n.outro?'<div style="margin-top:6px">'+n.outro+'</div>':'')}else h=n.html;
  const e=el('div','n '+n.k+(n.cls?' '+n.cls:'')+(act?' hl':''),'left:'+n.x+'px;top:'+n.y+'px;width:'+n.w+'px;'+(n.h?'min-height:'+n.h+'px;':'')+'opacity:'+a+';transform:translateY('+(14*(1-a))+'px)',h);R.appendChild(e)})};
T.compiti=(s,t)=>{R.appendChild(bgdark(t));R.appendChild(el('div','k','',s.label));R.appendChild(el('div','rule'));
 R.appendChild(el('div','','position:absolute;left:120px;top:100px;font:400 66px Bri;color:#FFE600','Compiti'));
 let y=210;s.items.forEach((x,i)=>{const a=ease((t-x.t0)/0.45);const on=t>=x.t0&&t<x.t1;
  const e=el('div','','position:absolute;left:120px;top:'+y+'px;width:1680px;box-sizing:border-box;padding:14px 34px;border-radius:16px;font:400 36px/1.3 Fig;color:#fff;border:4px solid '+(on?'#FFE600':'#3B4F86')+';background:'+(on?'rgba(255,230,0,.14)':'rgba(255,255,255,.06)')+';opacity:'+a+';transform:translateY('+(16*(1-a))+'px)',x.html);R.appendChild(e);y+=e.offsetHeight+16})
 if(s.end){R.appendChild(el('div','','position:absolute;left:120px;top:'+(y+10)+'px;width:1680px;font:700 38px/1.3 FigB;color:#FFE600;opacity:'+ease((t-s.end)/0.5),'Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.'))}};
'''
def html(): return '<!doctype html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+BODY+'</script></body></html>'
open('/tmp/claude-0/s/951941295389/scratchpad/w/b/gen.html','w').write(html())
