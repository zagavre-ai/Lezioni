import os, sys, json, shutil, subprocess
sys.path.insert(0,'/home/user/lav/build')
from core import *
import ui
HEAD=lambda sp:('<!doctype html><meta charset=utf-8><style>%s'%ui.CSS+"""
.tile{position:absolute;background:#fff;border:2px solid #D9DEE8;border-radius:22px;padding:22px 28px;box-shadow:0 14px 34px rgba(30,45,80,.10);opacity:0}
.tile h3{font-weight:800;color:#2060AF;line-height:1.1}
.tile p{font-weight:500;line-height:1.22;margin-top:10px}
.tile .n{position:absolute;right:20px;top:18px;width:44px;height:44px;border-radius:50%;background:#E3E6EC;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center;color:#4a5878}
.row{position:absolute;left:80px;width:1760px;display:flex;border-radius:14px;overflow:hidden;border:2px solid #E3E6EC;opacity:0;background:#fff}
.row .l{width:600px;padding:14px 26px;font-weight:800;font-size:38px;color:#2060AF;background:#EEF3FB;display:flex;align-items:center}
.row .r{flex:1;padding:14px 26px;font-weight:600;font-size:36px;line-height:1.2;display:flex;align-items:center}
.th{position:absolute;left:80px;width:1760px;height:56px;background:#0B1530;color:#fff;border-radius:14px 14px 0 0;font-weight:800;font-size:26px;letter-spacing:.18em;display:flex;align-items:center;padding-left:26px}
</style><body>""")+'<img id=logo src="data:image/svg+xml;base64,%s"><div id=hl></div><div id=fl></div>'%ui.LOGO
def page(sp):
    h=HEAD(sp)
    h+='<div class=kick>%s</div><div class=ttl style="font-size:%dpx;width:1700px">%s</div><div class=bar style="top:%dpx"></div>'%(sp['kick'],sp.get('fs',60),sp['title'],188+sp.get('fs',60)*1.04+10)
    h+='<div class=foot style="left:80px">SCIENZE UMANE</div><div class=foot style="right:80px">Pagina %d</div>'%sp['page']
    return h
JS="""
const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
window.draw=function(t){
 const sp=window.SP;
 if(sp.type=='tiles'){
  sp.tiles.forEach((tl,i)=>{const e=document.getElementById('t'+i);const v=E((t-tl.at)/.55);
   const nxt=i+1<sp.tiles.length?sp.tiles[i+1].at:1e9; const act=(t>=tl.at&&t<nxt&&t<sp.endhl);
   e.style.opacity=v*(act?1:.72);e.style.transform='translateY('+((1-v)*46)+'px) scale('+(.96+.04*v)+')';
   e.style.borderColor=act?'#FFE600':'#D9DEE8';e.style.borderWidth=act?'5px':'2px';
   e.querySelector('.n').style.background=act?'#FFE600':'#E3E6EC';e.querySelector('.n').style.color=act?'#0B1530':'#4a5878';});
 }
 if(sp.type=='schema'){
  sp.rows.forEach((r,i)=>{const e=document.getElementById('r'+i);const v=E((t-r.at)/.5);
   const nxt=i+1<sp.rows.length?sp.rows[i+1].at:r.end; const act=(t>=r.at&&t<r.end);
   e.style.opacity=v;e.style.transform='translateX('+((1-v)*-80)+'px)';
   e.style.borderColor=act?'#FFE600':'#E3E6EC';e.style.borderWidth=act?'5px':'2px';e.style.background=act?'#FFF9C2':'#fff';});
 }
}
"""
def render(sp,out,fps=15):
    N=int(round(sp['dur']*fps)); h=page(sp)
    if sp['type']=='tiles':
        cols=sp['cols']; n=len(sp['tiles']); rows=(n+cols-1)//cols
        gx=40; gy=36; x0=80; y0=int(188+sp.get('fs',60)*1.04+50); W_=(1760-gx*(cols-1))//cols; H_=(960-y0-gy*(rows-1))//rows
        for i,tl in enumerate(sp['tiles']):
            r,c=divmod(i,cols); cnt=n-r*cols if r==rows-1 else cols
            # ultima riga centrata
            xs=x0+(c*(W_+gx)) + (((cols-cnt)*(W_+gx))//2 if r==rows-1 else 0)
            h+='<div class=tile id=t%d style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class=n>%d</div><h3 style="font-size:%dpx;padding-right:50px">%s</h3><p style="font-size:%dpx">%s</p></div>'%(i,xs,y0+r*(H_+gy),W_,H_,i+1,sp.get('hs',38),tl['h'],sp.get('ts',34),tl['t'])
    if sp['type']=='schema':
        y0=int(188+sp.get('fs',60)*1.04+50)
        h+='<div class=th style="top:%dpx"><span style="width:600px">DA RICORDARE</span><span>IN BREVE</span></div>'%y0
        rh=(950-y0-56-12*(len(sp['rows'])-1))//len(sp['rows'])
        for i,r in enumerate(sp['rows']):
            h+='<div class=row id=r%d style="top:%dpx;height:%dpx"><div class=l>%s</div><div class=r>%s</div></div>'%(i,y0+56+8+i*(rh+12),rh,r['l'],r['r'])
    open(out+'.html','w').write(h)
    fr=out+'_f'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+out+'.html'); pg.evaluate("document.fonts.ready"); pg.add_script_tag(content=JS); pg.evaluate("s=>{window.SP=s}",sp)
        for n in range(N):
            pg.evaluate("t=>draw(t)",n/fps); pg.screenshot(path=f'{fr}/{n+1:05d}.jpg',type='jpeg',quality=92)
        b.close()
    sh(['ffmpeg','-y','-v','error','-framerate',str(fps),'-i',fr+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(int(round(sp['dur']*30))),'-c:v','libx264','-preset','veryfast','-crf','17',out])
    shutil.rmtree(fr)
    return out
