import json
from scenes import *
from mapdata import M
COL={'pesca':('#FFE2CF','#E2733B'),'celeste':('#D6ECFF','#2B7FD4'),'paglierino':('#FFF3B8','#C9A400'),'menta':('#D3F3E1','#25A25A'),'lilla':('#E7DCFA','#7A4FD0')}
LEG=[('pesca','concetto centrale'),('celeste','date e sequenze'),('paglierino','parole chiave'),('menta','esempi e opere'),('lilla','conseguenze')]
CSS=FONTCSS+'''
.k{position:absolute;left:60px;top:22px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
#q{position:absolute;left:60px;top:52px;width:1560px;font:800 36px/1.1 Bri;color:#0B1530}
.leg{position:absolute;right:50px;top:20px;display:flex;flex-direction:row;gap:26px;font:600 20px FigS;color:#0B1530}
.leg span{display:flex;align-items:center;gap:10px}.leg i{display:inline-block;width:30px;height:18px;border-radius:5px;border:3px solid}
.foot{position:absolute;left:60px;right:60px;bottom:14px;font:600 18px FigS;color:#2060AF;letter-spacing:.05em;display:flex;justify-content:space-between}
.n{position:absolute;box-sizing:border-box;border-radius:16px;border:4px solid;padding:10px 20px;color:#0B1530;opacity:0;line-height:1.26}
.n.c{padding:18px 24px}.n.c div{text-align:center;font:800 46px/1.12 Bri}.n.h{padding:8px 14px}.n.h div{text-align:center;font:700 38px/1.15 FigB}
.n div{font:400 34px/1.26 Fig}.n div.s{font:700 34px/1.26 FigB;margin-top:4px}.n div.s:first-child{margin-top:0}.n div.b{padding-left:26px;text-indent:-26px}
.n.act{background:#FFE600!important;border-color:#0B1530!important;box-shadow:0 0 0 6px rgba(255,230,0,.55)}
svg{position:absolute;left:0;top:0;pointer-events:none}
'''
def mapscene(n,static=False,page=0):
    D=M[n];nodes=D['nodes'];I=info(D['voce']);vd=I['dur']
    mk=[LEAD+x for x in marks(D['voce'],[x['m'] for x in nodes])] if not static else [0]*len(nodes)
    HOLD=4.0;dur=LEAD+vd+HOLD+0.2 if not static else 1.0
    divs=''
    for i,nd in enumerate(nodes):
        fill,bord=COL[nd['col']];cols=nd.get('cols',1)
        rows=''.join(f'<div class="{s}">{"• " if s=="b" else ""}{esc(t)}</div>' for s,t in nd['rows'])
        if cols>1:
            per=-(-len(nd['rows'])//cols);parts=[nd['rows'][j:j+per] for j in range(0,len(nd['rows']),per)]
            rows='<div style="display:flex;gap:30px">'+''.join('<span style="flex:1">'+''.join(f'<div class="{s}">{"• " if s=="b" else ""}{esc(t)}</div>' for s,t in pr)+'</span>' for pr in parts)+'</div>'
        divs+=f'<div class="n {nd["kind"]}" id="n_{nd["id"]}" style="left:{nd["x"]}px;top:{nd["y"]}px;width:{nd["w"]}px;background:{fill};border-color:{bord}" data-b="{bord}">{rows}</div>'
    leg=''.join(f'<span><i style="background:{COL[c][0]};border-color:{COL[c][1]}"></i>{t}</span>' for c,t in LEG)
    spec=[dict(id=x['id']) for x in nodes];edges=[dict(a=a,sa=sa,b=b,sb=sb,at=at) for a,sa,b,sb,at in D['edges']]
    TPL=r'''<!doctype html><html><head><meta charset="utf-8"><style>__CSS__</style></head><body>
<div class="k">MAPPA · ARGOMENTO __N__</div><div id="q">__Q__</div><div class="leg">__LEG__</div>
<svg width="1920" height="1080" id="sv"></svg>__DIVS__<div class="foot"><span>__MAT__</span><span>Pagina __PAGE__</span></div>
<script>const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
const SP=__SP__;const ED=__ED__;const MK=__MK__;const END=__END__;const STATIC=__ST__;
const IDX={};SP.forEach((n,i)=>IDX[n.id]=i);
function anchor(id,side){const e=document.getElementById('n_'+id);const x=e.offsetLeft,y=e.offsetTop,w=e.offsetWidth,h=e.offsetHeight;
 return side=='t'?[x+w/2,y]:side=='b'?[x+w/2,y+h]:side=='l'?[x,y+h/2]:[x+w,y+h/2]}
let LEN=[];
function init(){const sv=document.getElementById('sv');let s='';
 ED.forEach((e,i)=>{const a=anchor(e.a,e.sa),b=anchor(e.b,e.sb);let pts;const vs='tb',hs='lr';
  if(vs.includes(e.sa)&&vs.includes(e.sb)){const m=(a[1]+b[1])/2;pts=[a,[a[0],m],[b[0],m],b]}
  else if(hs.includes(e.sa)&&hs.includes(e.sb)){const m=(a[0]+b[0])/2;pts=[a,[m,a[1]],[m,b[1]],b]}
  else if(hs.includes(e.sa)){pts=[a,[b[0],a[1]],b]}
  else{pts=[a,[a[0],b[1]],b]}
  s+='<path id="e'+i+'" d="M'+pts.map(p=>p.join(' ')).join(' L ')+'" fill="none" stroke="#0B1530" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'});
 sv.innerHTML=s;ED.forEach((e,i)=>{const p=document.getElementById('e'+i);const L=p.getTotalLength();LEN[i]=L;p.style.strokeDasharray=L;p.style.strokeDashoffset=L})}
window.onload=()=>init();
function render(t){if(!LEN.length)init();
 SP.forEach((n,i)=>{const e=document.getElementById('n_'+n.id);const a=STATIC?-9:MK[i];const p=ease((t-a)/.45);
  e.style.opacity=p;e.style.transform='scale('+(.94+.06*p)+')';
  const nx=i<SP.length-1?MK[i+1]:END;const on=!STATIC&&t>=MK[i]&&t<nx-.02&&t<END;e.classList.toggle('act',on)});
 ED.forEach((e,i)=>{const a=STATIC?-9:MK[IDX[e.at]];const p=document.getElementById('e'+i);p.style.strokeDashoffset=LEN[i]*(1-ease((t-a)/.5))})}
</script></body></html>'''
    html=TPL.replace('__CSS__',CSS).replace('__N__',str(n)).replace('__Q__',esc(D['q'])).replace('__LEG__',leg).replace('__DIVS__',divs).replace('__MAT__',esc(MATERIA.upper())).replace('__PAGE__',str(page)).replace('__SP__',json.dumps(spec)).replace('__ED__',json.dumps(edges)).replace('__MK__',json.dumps(mk)).replace('__END__',str(LEAD+vd)).replace('__ST__','true' if static else 'false')
    html=html.replace('<span>Pagina 0</span>','')
    anim=None if static else [[0,LEAD+vd+0.3]]
    aud=[('voce',D['voce'],LEAD),('suono','trans.wav',LEAD+vd+1.0)]
    return pack(html,dur,aud,anim,f'MAPPA{n}')
