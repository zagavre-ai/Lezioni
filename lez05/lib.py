import os,json,subprocess,sys
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
CHROME='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
class R:
    def __enter__(self):
        self.p=sync_playwright().start()
        self.b=self.p.chromium.launch(executable_path=CHROME,args=['--no-sandbox','--allow-file-access-from-files'])
        self.pg=self.b.new_page(viewport={'width':1920,'height':1080})
        return self
    def load(self,tpl='tpl.html'):
        self.pg.goto('file://'+HERE+'/'+tpl); self.pg.wait_for_timeout(300)
    def setup(self,st):
        st=dict(st); st.setdefault('logo','file://'+HERE+'/assets/logo.svg')
        self.pg.evaluate('s=>window.setup(s)',st); self.pg.wait_for_timeout(60)
    def shot(self,path,lit,p=1.0,alpha=False):
        self.pg.evaluate('([l,p])=>window.frame(l,p)',[lit,p]); self.pg.screenshot(path=path,omit_background=alpha)
    def heights(self):
        return self.pg.evaluate("Array.from(document.querySelectorAll('.card')).map(e=>e.getBoundingClientRect().height)")
    def __exit__(self,*a): self.b.close(); self.p.stop()
