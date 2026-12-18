import os,json,subprocess,html,hashlib,sys
from conf import *
E_=html.escape
FD='/root/.fonts/'
CSS="""@font-face{font-family:'Bricolage Grotesque';src:url(file://%sBricolageGrotesque-ExtraBold.ttf);font-weight:800}
@font-face{font-family:'Figtree';src:url(file://%sFigtree-Regular.ttf);font-weight:400}
@font-face{font-family:'Figtree';src:url(file://%sFigtree-SemiBold.ttf);font-weight:600}
@font-face{font-family:'Figtree';src:url(file://%sFigtree-Bold.ttf);font-weight:700}
*{box-sizing:border-box;margin:0;padding:0}html,body{width:1920px;height:1080px;overflow:hidden;font-family:'Figtree',sans-serif;color:#0B1530}
.bri{font-family:'Bricolage Grotesque';font-weight:800}"""%(FD,FD,FD,FD)
NOTTE='#0B1530';BLU='#2060AF';GIALLO='#FFE600'
def sh(c,**k):return subprocess.run(c,shell=isinstance(c,str),check=True,**k)
def dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def wr(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True);open(path,'w').write(txt)
def shots(items):
    """items: [(nome_base, html, transparent)] -> png in B+'png/'; salta quelli che esistono"""
    os.makedirs(B+'png',exist_ok=True);L=[]
    for n,h,tr in items:
        p=B+'png/'+n+'.png'
        if os.path.exists(p) and os.path.exists(p[:-4]+'.txt'):continue
        hp=B+'html/'+n+'.html';wr(hp,'<!doctype html><meta charset=utf-8><style>'+CSS+('html,body{background:transparent}' if tr else '')+'</style><body>'+h)
        L.append([hp,p,tr])
    if L:
        wr(B+'lista.json',json.dumps(L))
        subprocess.run(['node',B+'shot.js',B+'lista.json'],check=True,env=dict(os.environ,NODE_PATH='/opt/node22/lib/node_modules'))
def png(n):return B+'png/'+n+'.png'
# ---------- elementi comuni
def foot(pag,dark=False):
    c='#9DB4E0' if dark else BLU
    return f'<div style="position:absolute;left:80px;bottom:26px;font:700 24px Figtree;color:{c};letter-spacing:.06em">{MAT} · Pagina {pag}</div>'
def fascia_prof():
    return ('<div style="position:absolute;left:1428px;top:148px;width:412px;height:309px;box-shadow:0 14px 34px rgba(60,70,90,.35);background:#ddd"></div>'
            '<div style="position:absolute;left:1428px;top:457px;width:412px;height:78px;background:#FFE600;display:flex;flex-direction:column;justify-content:center;align-items:center;box-shadow:0 8px 20px rgba(60,70,90,.25)">'
            '<div style="font:800 28px Figtree;color:#0B1530">Giorgio Mazzotti</div><div style="font:700 22px Figtree;color:#0B1530">Prof. di Psicologia</div></div>')
def keywords(kw):
    h='<div style="position:absolute;left:1428px;top:575px;width:412px"><div style="font:700 22px Figtree;letter-spacing:.12em;color:#2060AF;margin-bottom:12px">PAROLE CHIAVE</div>'
    for k in kw[:5]:h+=f'<div style="font:600 28px Figtree;background:#EEF3FB;border-left:8px solid #2060AF;border-radius:8px;padding:8px 14px;margin-bottom:10px">{E_(k)}</div>'
    return h+'</div>'
def slide_html(tit,cards,act,pag,kw,prof=True):
    """cards: lista di testi (max 3); act: indice acceso o None"""
    h=f'<div style="position:absolute;inset:0;background:#fff"></div>'
    h+=f'<div class="bri" style="position:absolute;left:80px;top:52px;width:1290px;font-size:60px;line-height:1.05;color:{BLU}">{E_(tit)}</div>'
    h+='<div style="position:absolute;left:80px;top:250px;width:1290px;display:flex;flex-direction:column;gap:34px">'
    for i,t in enumerate(cards):
        on=(i==act);dim=(act is not None and not on)
        bd='6px solid #FFE600' if on else '2px solid #D7DEEA'
        sh_='0 10px 26px rgba(70,80,100,.28)' if on else '0 4px 12px rgba(70,80,100,.12)'
        dot=('<div style="position:absolute;left:-16px;top:-16px;width:32px;height:32px;border-radius:50%;background:#FFE600;border:4px solid #0B1530"></div>' if on else '')
        h+=(f'<div style="position:relative;padding:22px 34px;background:#fff;border:{bd};border-radius:18px;box-shadow:{sh_};font:600 40px/1.3 Figtree;opacity:{0.5 if dim else 1}">{dot}{E_(t)}</div>')
    h+='</div>'
    if prof:h+=fascia_prof()+keywords(kw)
    h+=foot(pag)
    return h
# ---------- parole del docente
W=[]
for _l in open(D+'pk.jsonl'):W+=json.loads(_l)['w']
def wend(i):
    t,w=W[i];e=t+max(0.25,0.06*len(w))+0.05
    if i+1<len(W):e=min(e,W[i+1][0]-0.02)
    return e
def edges(a,b):
    """[a,b] allargato nel silenzio attorno alla frase: ritorna (inizio,fine,pre-silenzio,post-silenzio)"""
    i=next(k for k,(t,w) in enumerate(W) if t>=a-0.01);t0=W[i][0]
    j=max(k for k,(t,w) in enumerate(W) if t<b-0.01)
    pe=wend(i-1) if i>0 else 0
    na=max(pe+0.03,t0-0.4)
    le=wend(j);nb=min((W[j+1][0]-0.05) if j+1<len(W) else le+0.5,le+0.5)
    return na,nb,t0-na,nb-le,i,j
