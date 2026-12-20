# -*- coding: utf-8 -*-
# Genera tutte le pagine HTML e i lavori di rendering
from common import *
import ui,lez,slides
H=ui.H
PG=W+'/pg'; os.makedirs(PG,exist_ok=True)
if not os.path.exists(PG+'/logo.svg'): sh(['cp',B+'/logo.svg',PG+'/logo.svg'])
JOBS=[]
def add(html,out,js=None,transparent=False):
    JOBS.append(dict(html=html,out=out,js=js,transparent=transparent))
def write(name,h):
    p=PG+'/'+name+'.html'; open(p,'w').write(h); return p
def cover(cam,args=True,mappe=False):
    h=ui.head('''
.ct{position:absolute;left:80px;top:230px;width:1290px;font-family:'Bricolage Grotesque';font-weight:800;font-size:112px;line-height:1.02;color:#0B1530}
.ct em{font-style:normal;background:#FFE600;padding:0 14px;border-radius:10px}
.sub{position:absolute;left:80px;top:178px;font-weight:700;font-size:30px;letter-spacing:.2em;color:#2060AF}
.ar{position:absolute;left:80px;top:690px;width:1290px}
.ar div{font-size:40px;font-weight:600;margin-bottom:16px;padding-left:26px;border-left:8px solid #FFE600}
.ar h4{font-size:26px;letter-spacing:.16em;color:#2060AF;margin-bottom:16px}
''')+'<body class="white"><img class="logo" src="logo.svg"><div class="hl"></div><div class="sub">SCIENZE UMANE</div>'
    h+='<div class="ct">Storia e protagonisti <em>dell\u2019antropologia</em></div>'
    if args: h+='<div class="ar"><h4>ARGOMENTI</h4>%s</div>'%''.join('<div>%s</div>'%H(a) for a in lez.ARGS)
    if mappe: h+='<div style="position:absolute;left:80px;top:640px;font-family:Bricolage Grotesque;font-weight:800;font-size:96px;color:#2060AF;letter-spacing:.08em">MAPPE</div>'
    if cam: h+='<div class="cam"></div><div class="band"><div class="n">Giorgio Mazzotti</div><div class="m">Prof. di Scienze umane</div></div>'
    h+='<div class="foot"></div><div class="fl">Scienze umane</div></body>'
    return h
# ---------- schermate del prof
APPAGE={}
SCREENS={}   # chiave -> lista di dict(title,cards(list of (text,t_local)),png=[...],pagina)
pagina=[1]
def build_prof_pages(trs):
    for ai,a in enumerate(['A1','A2','A3'],1):
        s0=slides.CLIPS[a][0]
        scr=[]
        for sc in slides.S[a]:
            for sub in pack(sc['cards']):
                cards=[]
                for text,ph,aft in sub:
                    t=0.0 if ph is None else trs.t(ph,aft-6,aft+45)-s0-0.35
                    cards.append((text,max(0.0,t)))
                scr.append(dict(title=sc['title'],kw=sc['kw'],cards=cards))
        # anticipa: se la prima card di una schermata nuova arriva dopo l'ultima, ok. tempi crescenti
        last=-1
        for s in scr:
            for i,(tx,t) in enumerate(s['cards']):
                if t<=last: s['cards'][i]=(tx,last+0.5); t=last+0.5
                last=t
        for k,s in enumerate(scr):
            s['pagina']=pagina[0]; pagina[0]+=1
            kick='%02d \u00b7 %s'%(ai,lez.ARGS[ai-1])
            name='%s_s%02d'%(a,k)
            h=ui.page_slide(kick,s['title'],[c[0] for c in s['cards']],s['kw'],s['pagina'])
            hp=write(name,h); s['html']=hp; s['pngs']=[]
            for i in range(len(s['cards'])):
                o=PG+'/%s_c%d.png'%(name,i); add(hp,o,'setLit(%d)'%i); s['pngs'].append(o)
            o=PG+'/%s_all.png'%name; add(hp,o,'setLit(0,true)'); s['all']=o
        SCREENS[a]=scr
        APPAGE[ai]=pagina[0]; pagina[0]+=1
    # copertina
    for cam in (0,1):
        hp=write('cover%d'%cam,cover(cam)); add(hp,PG+'/cover%d.png'%cam)
    add(write('cover_d',cover(0,False)),PG+'/cover_d.png'); add(write('cover_m',cover(0,False,True)),PG+'/cover_m.png')
def flush():
    global JOBS
    jj=[j for j in JOBS if not os.path.exists(j['out'])]
    if jj:
        json.dump(jj,open(PG+'/jobs_tmp.json','w'))
        r=subprocess.run(['node',B+'/render.js',PG+'/jobs_tmp.json'],capture_output=True,text=True)
        if r.stdout.strip(): print(r.stdout.strip())
        if r.returncode: raise RuntimeError(r.stderr[-800:])
    JOBS=[]
