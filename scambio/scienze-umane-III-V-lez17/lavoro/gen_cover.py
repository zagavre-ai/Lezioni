import sys; sys.path.insert(0,'/home/user/w/b')
from gen_slides import CSS,LOGO
from playwright.sync_api import sync_playwright
ARG=["Le radici storiche della globalizzazione","L'ambito economico: commercio, produzione e finanza","L'ambito politico e culturale","Luci e ombre della globalizzazione e crisi ambientale","Pace, incertezza del cittadino e tendenze future"]
def cover(box):
    w='1300px' if box else '1760px'
    items=''.join(f'<div class=ar><i>{n+1}</i>{a}</div>' for n,a in enumerate(ARG))
    cam=("<div class=cam></div><div class=strip><div class=n>Giorgio Mazzotti</div><div class=m>Prof. di Scienze umane</div></div>" if box else '')
    return f"""<style>{CSS}
.big{{position:absolute;left:80px;top:230px;width:{w};font-family:'Bricolage Grotesque';font-weight:800;font-size:112px;line-height:118px;color:#2060AF}}
.sub{{position:absolute;left:80px;top:160px;font-weight:700;font-size:30px;letter-spacing:.18em;color:#2060AF}}
.args{{position:absolute;left:80px;top:{540 if box else 520}px;width:{w}}}
.ar{{font-size:38px;line-height:46px;margin-bottom:14px;font-weight:600;display:flex;gap:18px}}
.ar i{{font-style:normal;font-weight:800;background:#FFE600;border-radius:50%;width:46px;height:46px;text-align:center;flex:none}}
</style><div class=logo>{LOGO}</div><div class=hr></div><div class=sub>SCIENZE UMANE</div>
<div class=big>La società globale e il suo futuro</div><div class=args>{items}</div>{cam}
<div class=foot><span>SCIENZE UMANE</span><span>Pagina 1</span></div>"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
    for n,bx in (('cover_box',1),('cover_nobox',0)):
        pg.set_content(cover(bx));pg.evaluate("document.fonts.ready");pg.wait_for_timeout(150);pg.screenshot(path=f'/home/user/w/slides/{n}.png')
