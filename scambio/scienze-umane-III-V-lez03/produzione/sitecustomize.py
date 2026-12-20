try:
    from playwright.sync_api import BrowserType
    _l=BrowserType.launch
    def launch(self,*a,**k):
        k.setdefault('executable_path','/opt/pw-browsers/chromium'); k['args']=list(k.get('args',[]))+['--no-sandbox']
        return _l(self,*a,**k)
    BrowserType.launch=launch
except Exception: pass
