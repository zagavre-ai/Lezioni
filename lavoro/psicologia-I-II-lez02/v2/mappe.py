from lib import *
from content import MAPS
COL={'c':('#FFDCC6','#C2410C'),'l':('#DCEEFB','#1D4ED8'),'p':('#FFF3BF','#A16207'),'e':('#DDF3E4','#15803D'),'s':('#EBE3F7','#6D28D9')}
LEG=[('c','concetto centrale'),('l','date e sequenze'),('p','parole chiave'),('e','esempi e opere'),('s','conseguenze')]
def geom(m):
    N={n[0]:n for n in m['nodi']};arr=[]
    for (i,t,txt,x,y,w,h,par,lab) in m['nodi']:
        if not par:continue
        P=N[par];px,py,pw,ph=P[3],P[4],P[5],P[6]
        if m is MAPS['MAP8'] and par=='n1':
            arr.append((i,[(100,py+ph),(100,y+h/2),(x,y+h/2)],lab,None));continue
        if abs((y+h/2)-(py+ph/2))<25 and x>px+pw:   # a destra, sulla stessa riga
            arr.append((i,[(px+pw,py+ph/2),(x,y+h/2)],lab,'h'));continue
        x1,y1=px+pw/2,py+ph;x2,y2=x+w/2,y;ym=(y1+y2)/2
        arr.append((i,[(x1,y1),(x1,ym),(x2,ym),(x2,y2)] if abs(x1-x2)>3 else [(x1,y1),(x2,y2)],lab,'v'))
    return N,arr
def page(m,vis,hl,final=False,pag=1):
    N,arr=geom(m);h='<div style="position:absolute;inset:0;background:#fff"></div>'
    h+=f'<div class="bri" style="position:absolute;left:60px;top:30px;width:1180px;font-size:46px;line-height:1.05;color:{BLU}">{E_(m["titolo"])}</div>'
    h+='<div style="position:absolute;right:50px;top:32px;display:flex;gap:16px;font:600 20px Figtree;color:#0B1530;width:640px;flex-wrap:wrap;justify-content:flex-end">'
    for k,t in LEG:
        f,b=COL[k];h+=f'<span style="display:flex;align-items:center;gap:7px"><i style="display:inline-block;width:24px;height:18px;border-radius:4px;border:3px solid {b};background:{f}"></i>{t}</span>'
    h+='</div>'
    svg='<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="26" markerHeight="26" refX="22" refY="13" orient="auto"><path d="M2,3 L24,13 L2,23 z" fill="#0B1530"/></marker></defs>'
    lab='';done=set()
    for (i,pts,l,kind) in arr:
        if i not in vis:continue
        d='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in pts)
        svg+=f'<path d="{d}" fill="none" stroke="#0B1530" stroke-width="5" marker-end="url(#ah)"/>'
        if l and kind=='v':
            sib=[a for a in arr if a[3]=='v' and a[1][0]==pts[0]]  # figli dello stesso genitore
            same=len({a[2] for a in sib})==1
            if same:
                key=(pts[0],l)
                if key in done:continue
                done.add(key);mx=pts[0][0];my=pts[0][1]+ ((pts[1][1]-pts[0][1])/2 if len(pts)>2 else (pts[-1][1]-pts[0][1])/2)
            else:
                mx=pts[-1][0];my=(pts[-2][1]+pts[-1][1])/2
            lab+=f'<div style="position:absolute;left:{mx-210:.0f}px;top:{my-20:.0f}px;width:420px;text-align:center;font:600 28px Figtree;color:#0B1530;line-height:1.1"><span style="background:#fff;padding:2px 8px">{E_(l)}</span></div>'
        elif l and kind=='h':
            mx,my=(pts[0][0]+pts[-1][0])/2,pts[0][1]-26
            lab+=f'<div style="position:absolute;left:{mx-160:.0f}px;top:{my-16:.0f}px;width:320px;text-align:center;font:600 28px Figtree;color:#0B1530;line-height:1.1">{E_(l)}</div>'
        elif l:
            mx,my=(pts[0][0]+pts[-1][0])/2+80,pts[1][1]-26
            lab+=f'<div style="position:absolute;left:{mx-160:.0f}px;top:{my-16:.0f}px;width:320px;text-align:center;font:600 28px Figtree;color:#0B1530;line-height:1.1">{E_(l)}</div>'
    h+=svg+'</svg>'+lab
    for (i,t,txt,x,y,w,hh,par,l) in m['nodi']:
        if i not in vis:continue
        f,b=COL[t];fs=40 if t=='c' else 36
        ring='box-shadow:0 0 0 9px #FFE600,0 10px 24px rgba(11,21,48,.22);' if i==hl else 'box-shadow:0 6px 16px rgba(60,70,90,.18);'
        h+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:{f};border:5px solid {b};border-radius:16px;display:flex;align-items:center;justify-content:center;text-align:center;padding:6px 16px;font:{700 if t in "cp" else 600} {fs}px/1.18 Figtree;color:#0B1530;{ring}">{E_(txt)}</div>'
    h+=foot(pag)
    return h
def make(mid,order,pag=1):
    """order: lista di liste di nodi che compaiono insieme; ritorna nomi png degli stati + finale"""
    m=MAPS[mid];vis=[];names=[];items=[]
    for k,grp in enumerate(order):
        vis=vis+list(grp);n=f'{mid}_s{k}';names.append(n);items.append((n,page(m,list(vis),grp[-1],pag=pag),False))
    n=f'{mid}_fin';names.append(n);items.append((n,page(m,list(vis),None,pag=pag),False))
    shots(items);return names
