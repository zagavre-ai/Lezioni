import json, sys
sys.path.insert(0,'/home/user/w/b')
from cfg import *
from playwright.sync_api import sync_playwright
def build_slides(page):
    slides=[]
    for arg,title,a,b in BLOCKS:
        cur=[]
        def flush():
            nonlocal cur
            if cur: slides.append({'arg':arg,'title':title,'units':cur}); cur=[]
        for u in sorted([x for x in range(a,b+1) if x not in DROP],key=lambda x:T[x]):
            trial=cur+[u]
            ok=len(trial)<=3
            if ok:
                bot=page.evaluate("d=>setSlide(d)",{'title':title,'title_lines':1 if len(title)<45 else 2,'cards':[card_html(U[x]) for x in trial],'kw':[],'materia':MATERIA,'page':1,'prof':True})
                ok=bot<=985
            if not ok: flush(); cur=[u]
            else: cur=trial
        flush()
    return slides
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file:///home/user/w/b/html/slide.html'); pg.wait_for_timeout(500)
        sl=build_slides(pg)
        json.dump(sl,open('slides.json','w'))
        print(len(sl),'slide')
        for i,s in enumerate(sl): print(i,s['arg'],s['units'],s['title'][:30])
        # test image of three slides
        for k in (0,8,40):
            s=sl[k]
            pg.evaluate("d=>setSlide(d)",{'title':s['title'],'title_lines':1,'cards':[card_html(U[x]) for x in s['units']],'kw':kws([U[x] for x in s['units']]),'materia':MATERIA,'page':k+1,'prof':True})
            pg.evaluate("setState(%d,1,false)"%(len(s['units'])-1))
            pg.screenshot(path=f'test_slide{k}.png')
        br.close()
