from build_prof import *
cs=[c for c in C if c['arg']==2];sl=group(cs,0)
s=sl[0]
sc={'label':'ARGOMENTO 2 · NORD-OVEST','title':s[0]['reg'],'materia':MAT,'pagina':5,'kw':keywords(s,s[0]['reg']),'circle':True,'y0':200,
 'cards':[{'t':i*8+1,'html':card_html(c['testo'])} for i,c in enumerate(s)],'dur':30,'fineT':29}
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080});pg.goto('file:///work/prod/prof.html');pg.wait_for_timeout(300)
    pg.evaluate('s=>setScene(s)',sc);pg.evaluate('render(18)');pg.screenshot(path='t1.png')
    import time;t=time.time()
    for i in range(10):pg.evaluate('render(%f)'%(i/30));pg.screenshot(path='t1b.png')
    print('s/frame',(time.time()-t)/10)
