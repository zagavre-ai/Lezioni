import json,sys,os,base64
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
F='/home/user/Lezioni/kit/caratteri/'
LOGO=base64.b64encode(open('/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg','rb').read()).decode()
COL={'root':('#FFD9C2','#E8873F'),'key':('#FFF3B0','#D9B800'),'def':('#CFF0DC','#3FAF7A'),'seq':('#CFE8FA','#3B8FD0'),'cons':('#E3D9F5','#8A63C9')}
LEG={'root':'concetto centrale','key':'parole chiave','def':'esempi e definizioni','seq':'date e sequenze','cons':'conseguenze'}
CSS=("@font-face{font-family:BG;font-weight:800;src:url('file://"+F+"BricolageGrotesque-ExtraBold.ttf')}"
"@font-face{font-family:FG;font-weight:500;src:url('file://"+F+"Figtree-Medium.ttf')}@font-face{font-family:FG;font-weight:700;src:url('file://"+F+"Figtree-Bold.ttf')}"
"*{box-sizing:border-box;margin:0;padding:0}body{width:1920px;height:1080px;background:#fff;font-family:FG;color:#0B1530;position:relative;overflow:hidden}"
".logo{position:absolute;left:60px;top:30px;height:50px}.tit{position:absolute;left:60px;top:96px;width:1560px;font-family:BG;font-weight:800;font-size:42px;line-height:1.08;color:#2060AF}"
".leg{position:absolute;right:50px;top:30px;display:flex;flex-direction:column;gap:6px;align-items:flex-start}.leg div{font-weight:700;font-size:21px;display:flex;align-items:center;gap:10px}.leg i{width:26px;height:18px;border-radius:5px;border:3px solid;display:inline-block}"
".n{position:absolute;transform:translate(-50%,-50%);text-align:center;font-weight:700;font-size:36px;line-height:1.18;padding:14px 16px;border-radius:18px;border:4px solid;display:none}"
".n.root{font-weight:800;letter-spacing:.03em;text-transform:uppercase}.n.act{box-shadow:0 0 0 8px #FFE600,0 10px 30px rgba(60,70,90,.3)}"
".lb{position:absolute;transform:translate(-50%,-50%);background:#fff;font-weight:500;font-size:34px;color:#0B1530;padding:0 12px;display:none}"
"svg{position:absolute;left:0;top:0}")
def page(m):
    leg=''.join(f'<div><i style="background:{COL[k][0]};border-color:{COL[k][1]}"></i>{LEG[k]}</div>' for k in m['legend'])
    nodes=''.join(f'<div class="n {n["kind"]}" id="{n["id"]}" style="left:{n["cx"]}px;top:{n["cy"]}px;width:{n["w"]}px;background:{COL[n["kind"]][0]};border-color:{COL[n["kind"]][1]}">{n["text"]}</div>' for n in m['nodes'])
    return f"""<!doctype html><meta charset=utf-8><style>{CSS}</style><body><img class=logo src="data:image/svg+xml;base64,{LOGO}"><div class=tit>{m['title']}</div><div class=leg>{leg}</div>
<svg width=1920 height=1080 id=sv><defs><marker id=ar markerWidth=12 markerHeight=12 refX=9 refY=6 orient=auto markerUnits=userSpaceOnUse><path d="M0,0 L12,6 L0,12 z" fill="#0B1530"/></marker></defs></svg>{nodes}<div id=lbs></div>
<script>const M={json.dumps(m)};
function R(id){{const e=document.getElementById(id),r=e.getBoundingClientRect();return {{x:r.left,y:r.top,w:r.width,h:r.height,cx:r.left+r.width/2,cy:r.top+r.height/2,b:r.bottom,t:r.top}}}}
let E=[];
document.fonts.ready.then(()=>{{
 for(const n of M.nodes) document.getElementById(n.id).style.display='block';
 const sv=document.getElementById('sv');
 for(const t of M.trees){{const p=R(t.p);
  for(const c of t.ch){{const q=R(c);let pts;
   if(t.horiz){{pts=[[p.x+p.w,p.cy],[q.x,q.cy]];}}
   else if(Math.abs(p.cx-q.cx)<3) pts=[[p.cx,p.b],[q.cx,q.t-2]];
   else pts=[[p.cx,p.b],[p.cx,t.bus],[q.cx,t.bus],[q.cx,q.t-2]];
   const pl=document.createElementNS('http://www.w3.org/2000/svg','polyline');pl.setAttribute('points',pts.map(a=>a.join(',')).join(' '));pl.setAttribute('fill','none');pl.setAttribute('stroke','#0B1530');pl.setAttribute('stroke-width','4');pl.setAttribute('marker-end','url(#ar)');pl.id='e_'+c;pl.style.display='none';sv.appendChild(pl);
   const lab=(t.labels||{{}})[c]; if(lab){{const d=document.createElement('div');d.className='lb';d.id='l_'+c;d.textContent=lab[0];d.style.left=(lab[1]!=null?lab[1]:q.cx)+'px';d.style.top=(lab[2]!=null?lab[2]:(t.bus-0))+'px';document.body.appendChild(d)}}
  }}
  if(t.tlabel){{const d=document.createElement('div');d.className='lb';d.id='tl_'+t.p+t.ch[0];d.textContent=t.tlabel[0];d.style.left=t.tlabel[1]+'px';d.style.top=t.tlabel[2]+'px';d.dataset.for=t.ch.join(',');document.body.appendChild(d)}}
 }}
 for(const n of M.nodes) document.getElementById(n.id).style.display='none';
 window.ready=true;}});
window.show=function(vis,act){{
 for(const n of M.nodes){{const e=document.getElementById(n.id);e.style.display=vis.includes(n.id)?'block':'none';e.classList.toggle('act',act.includes(n.id));
  const pe=document.getElementById('e_'+n.id);if(pe)pe.style.display=vis.includes(n.id)?'block':'none';
  const l=document.getElementById('l_'+n.id);if(l)l.style.display=vis.includes(n.id)?'block':'none';}}
 document.querySelectorAll('[id^=tl_]').forEach(d=>{{d.style.display=d.dataset.for.split(',').some(c=>vis.includes(c))?'block':'none'}});
}}
</script>"""
def render(m,out):
    os.makedirs(out,exist_ok=True); open(out+'/p.html','w').write(page(m)); files=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+out+'/p.html');pg.wait_for_function('window.ready===true')
        for i,st in enumerate(m['steps']):
            pg.evaluate('([v,a])=>show(v,a)',[st['vis'],st['act']]); pg.screenshot(path=f'{out}/s{i}.png'); files.append(f'{out}/s{i}.png')
        b.close()
    return files
def steps(order):
    """order: lista di liste di id mostrati ad ogni passo; l'ultimo stato = tutto, senza attivo"""
    S=[];vis=[]
    for grp in order:
        vis=vis+grp; S.append({'vis':list(vis),'act':list(grp)})
    S.append({'vis':list(vis),'act':[]}); return S
