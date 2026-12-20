# motore scene bianche animate: draw(t) con elementi che compaiono nel tempo; frame JPEG a fps basso
import os,json,shutil,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import slide_html as H
BASE=H.CSS+"""
.el{position:absolute;opacity:0}
.box{border-radius:18px;border:4px solid;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;line-height:1.18;padding:8px 14px;color:#0B1530;box-shadow:0 8px 22px rgba(60,70,90,.14)}
.box.lit{background:#FFE600 !important;border-color:#0B1530 !important}
.txt{font-weight:700;color:#0B1530;line-height:1.2}
.big{font-family:'BG';font-weight:800}
svg{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none}
.leg{position:absolute;right:80px;top:56px;display:flex;gap:18px;font-size:22px;font-weight:700;color:#0B1530}
.leg i{display:inline-block;width:20px;height:20px;border-radius:6px;border:3px solid;margin-right:8px;vertical-align:-3px}
.ct{position:absolute;left:80px;top:140px;width:1760px;font-family:'BG';font-weight:800;font-size:52px;color:#2060AF;line-height:1.05}
"""
BES={'pesca':('#FFD9BF','#F0955A'),'celeste':('#CFEAFB','#4AA8E0'),'pagl':('#FFF4B8','#E0C020'),'menta':('#D4F3E3','#4DBA85'),'lilla':('#E7DDF8','#9A7BD6'),'bianco':('#FFFFFF','#2060AF'),'grigio':('#EEF1F6','#8A96AB')}
JS=r"""
const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
let SP,ELS=[];
window.init=function(sp){SP=sp;const root=document.getElementById('root');root.innerHTML='';
 const sv=document.createElementNS('http://www.w3.org/2000/svg','svg');sv.id='sv';sv.innerHTML='<defs><marker id="ah" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M1,1 L11,6 L1,11 z" fill="#0B1530"/></marker></defs>';root.appendChild(sv);
 ELS=[];
 for(const e of sp.els){let n;
  if(e.k=='arrow'||e.k=='curve'){n=document.createElementNS('http://www.w3.org/2000/svg','path');
    const d=e.k=='arrow'?('M'+e.pts.map(p=>p.join(',')).join(' L')):e.d;n.setAttribute('d',d);n.setAttribute('fill','none');n.setAttribute('stroke',e.c||'#0B1530');n.setAttribute('stroke-width',e.sw||4);if(e.k=='arrow')n.setAttribute('marker-end','url(#ah)');sv.appendChild(n);
    const L=n.getTotalLength();n.style.strokeDasharray=L;e.L=L;}
  else{n=document.createElement('div');n.className='el '+(e.cls||'');n.style.cssText+=`left:${e.x}px;top:${e.y}px;`+(e.w?`width:${e.w}px;`:'')+(e.h?`height:${e.h}px;`:'')+(e.st||'');
    if(e.k=='box'){n.classList.add('box');n.style.background=e.fill;n.style.borderColor=e.stroke;n.style.fontSize=(e.fs||34)+'px';}
    if(e.k=='text'){n.classList.add('txt');n.style.fontSize=(e.fs||34)+'px';if(e.c)n.style.color=e.c;if(e.al)n.style.textAlign=e.al;}
    n.innerHTML=e.html||'';root.appendChild(n);}
  e.n=n;ELS.push(e);}
};
window.draw=function(t){
 for(const e of ELS){const n=e.n,a=e.t0,d=e.d||.45;let p=E((t-a)/d);
  if(e.t1!==undefined&&t>e.t1)p=Math.min(p,1-E((t-e.t1)/.35));
  if(e.k=='arrow'||e.k=='curve'){n.style.strokeDashoffset=e.L*(1-p);n.style.opacity=p>0?1:0;}
  else{n.style.opacity=p;n.style.transform=`translateY(${(1-p)*14}px) scale(${.97+.03*p})`;
   if(e.lit){let on=false;for(const [x,y] of e.lit)if(t>=x&&t<y)on=true;n.classList.toggle('lit',on);}}
 }
};
"""
def page(spec):
    chrome=''
    if spec.get('legend'):
        chrome+='<div class=leg>'+''.join('<span><i style="background:%s;border-color:%s"></i>%s</span>'%(BES[k][0],BES[k][1],l) for k,l in [('pesca','concetto centrale'),('celeste','date e sequenze'),('pagl','parole chiave'),('menta','esempi e opere'),('lilla','conseguenze')])+'</div>'
    return ('<!doctype html><meta charset=utf-8><style>%s</style><body><img class=logo src="%s" style="height:%s"><div class=hl></div>%s'
            '%s<div id=root></div><div class=foot></div><div class=fl>PSICOLOGIA</div><div class=fr>%s</div></body>')%(BASE,H.LOGO,'48px' if spec.get('legend') else '56px',
            '<div class=ct>%s</div>'%spec['title'] if spec.get('title') else '',chrome,spec.get('page',''))
def render_frames(r,spec,outdir,fps=10):
    shutil.rmtree(outdir,ignore_errors=True);os.makedirs(outdir)
    f=outdir+'/p.html';open(f,'w').write(page(spec));r.pg.goto('file://'+f);r.pg.evaluate('document.fonts.ready');r.pg.add_script_tag(content=JS)
    r.pg.evaluate('(s)=>init(s)',spec)
    N=int(round(spec['dur']*fps))
    for n in range(N):
        r.pg.evaluate('(t)=>draw(t)',n/fps);r.pg.screenshot(path='%s/%05d.jpg'%(outdir,n+1),type='jpeg',quality=92)
    # fotogramma finale a piena risoluzione per dispensa
    return N
def box(i,x,y,w,h,col,html,t0,fs=34,lit=None,**k):
    f,s=BES[col];return dict(k='box',id=i,x=x,y=y,w=w,h=h,fill=f,stroke=s,html=html,t0=t0,fs=fs,lit=lit or [],**k)
def text(x,y,w,html,t0,fs=34,**k):return dict(k='text',x=x,y=y,w=w,html=html,t0=t0,fs=fs,**k)
def arrow(pts,t0,d=.5):return dict(k='arrow',pts=pts,t0=t0,d=d)
