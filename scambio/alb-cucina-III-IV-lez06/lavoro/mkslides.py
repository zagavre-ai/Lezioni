import json,subprocess,os,sys
from playwright.sync_api import sync_playwright
S=json.load(open('slides.json'));E=json.load(open('edl.json'))
MAT='Laboratorio dei servizi enogastronomici · Settore Cucina'
TIT={'T1':'Alimento, classificazioni e nuove tipologie','T2':'Qualità alimentare e variabili di consumo','T3':'Frodi, agromafie ed etichettatura','T4':'Allergie, intolleranze e celiachia','T5':'Marchi di qualità, sostenibilità e certificazioni','T6':'HACCP e sicurezza alimentare'}
os.makedirs('png',exist_ok=True)
tops=sys.argv[1:] or list(E)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///tmp/claude-0/s/280992848614/scratchpad/lez6/b/html/slide.html');pg.wait_for_timeout(500)
    for k in tops:
        seq=[]  # (png, inizio)
        ss=[s for s in S if s['top']==k]
        for s in ss:
            pg.evaluate('d=>build(d)',{'k':'ARGOMENTO '+k[1]+' · LA PROFESSORESSA SPIEGA','title':TIT[k],'materia':MAT,'pagina':s['pagina'],'kw':s['kw'],'cards':s['html']})
            pg.evaluate('lay(240,22)')
            # stato vuoto prima della prima card
            if s is ss[0] and s['ts'][0]>1.5:
                pg.evaluate('state(-1,-1)'); f=f'png/{k}_{s["id"]}_e.png';pg.screenshot(path=f);seq.append((f,0.0))
            for i,t in enumerate(s['ts']):
                pg.evaluate(f'state({i},{i})');f=f'png/{k}_{s["id"]}_{i}.png';pg.screenshot(path=f)
                seq.append((f,0.0 if (s is ss[0] and i==0 and s['ts'][0]<=1.5) else t))
            # pagina intera (tutte le card, nessuna lampeggiante) per la dispensa
            pg.evaluate(f'state({len(s["ts"])-1},-1)');pg.screenshot(path=f'png/{k}_{s["id"]}_full.png')
        lst=f'png/{k}.txt';D=E[k]['dur']
        with open(lst,'w') as fh:
            for (f,t),nx in zip(seq,[x[1] for x in seq[1:]]+[D]):
                fh.write(f"file '{os.path.abspath(f)}'\nduration {max(0.034,nx-t):.3f}\n")
            fh.write(f"file '{os.path.abspath(seq[-1][0])}'\n")
        json.dump([[f,t] for f,t in seq],open(f'png/{k}_seq.json','w'))
        print(k,len(seq),'stati',flush=True)
    br.close()
