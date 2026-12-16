import json,os,re,sys,hashlib
from playwright.sync_api import sync_playwright
cards=json.load(open('cards_al.json')); slides=json.load(open('slides.json'))
OUT='/tmp/claude-0/s/954063192707/scratchpad/png'; os.makedirs(OUT,exist_ok=True)
def kws(s):
    out=[]
    for i in s['cards']:
        for m in re.findall(r'<b>(.*?)</b>',cards[i]['html']):
            m=re.sub('<[^>]+>','',m).strip(' ,;.')
            if 3<=len(m)<=26 and m.lower() not in [o.lower() for o in out]: out.append(m[0].upper()+m[1:])
    return out[:5]
def state(sl,k,p,page):
    cs=[]
    for j,i in enumerate(sl['cards']):
        st='hid' if j>k else ('on' if j==k else 'dim')
        cs.append(dict(html=cards[i]['html'],state=st,p=(p if j==k else None)))
    return dict(title=sl['h'],lead=sl['lead'],cards=cs,kw=kws(sl),page=page)
FR=[0.25,0.5,0.75]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080}); pg.goto('file:///tmp/claude-0/s/954063192707/scratchpad/mk/slide.html'); pg.wait_for_timeout(500)
    n=0
    for sl in slides:
        for k in range(len(sl['cards'])):
            for p in FR+[None]:
                f=f"{OUT}/s{sl['id']:03d}_{k}_{'' if p is None else int(p*100)}.png"
                if os.path.exists(f): continue
                pg.evaluate("S=>draw(S)",state(sl,k,p,sl['id']+1)); pg.screenshot(path=f); n+=1
    br.close()
print('png',n)
