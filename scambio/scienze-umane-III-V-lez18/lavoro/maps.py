import sys,math; sys.path.insert(0,'/tmp/w/b')
from lib import *
def N(t,k='1',g=None,note=None): return dict(t=t,k=k,g=g or [],note=note)
MAPS={
1:dict(q="Che cos'è il lavoro salariato?",root=N("IL LAVORO SALARIATO",'c',[
  ("è",[N("il rapporto tra un lavoratore e un datore di lavoro",'1',[("in cui",[N("il lavoratore vende al datore la propria attività lavorativa in cambio di un compenso in denaro",'2')])])]),
  ("nasce con",[N("la Rivoluzione industriale",'1')]),
  ("implica",[N("una subordinazione professionale, ma non giuridica e personale",'1')])]),
  anchors=["Il lavoro salariato è","il rapporto tra","il lavoratore vende","Nasce con","Implica una"]),
2:dict(q="Come è cambiato e come sta cambiando il lavoro dipendente?",root=N("IL LAVORO DIPENDENTE",'c',[
  ("ha subìto",[N("diverse trasformazioni",'1',[("determinate da",[N("il miglioramento delle condizioni dei lavoratori",'3'),N("la nascita di nuove figure professionali",'3'),N("la crescita del settore terziario, del terzo settore e lo sviluppo dell'IA",'3',note="IA = intelligenza artificiale")])])]),
  ("presenta",[N("alcuni aspetti critici",'1',[("cioè",[N("il rischio di disoccupazione",'4'),N("la precarietà",'4'),N("la mancanza di controllo sulle condizioni del lavoro",'4')])])])]),
  anchors=["Il lavoro dipendente ha","diverse trasformazioni","il miglioramento delle","la nascita di","la crescita del","alcuni aspetti critici","il rischio di","la precarietà","la mancanza di"]),
3:dict(q="Che cos'è il mercato del lavoro?",root=N("IL MERCATO DEL LAVORO",'c',[
  ("è",[N("l'insieme delle contrattazioni che hanno per oggetto qualunque forma di prestazione lavorativa",'1')]),
  ("non segue",[N("la legge della domanda e dell'offerta",'1',[("perché",[N("la forza-lavoro è una «merce» atipica",'2')])])]),
  ("genera",[N("disoccupazione",'1',[("cioè",[N("la condizione degli individui che non trovano un'occupazione anche se sono idonei a svolgere un'attività e desiderano farlo",'2')])])]),
  ("è affiancato da",[N("interventi dello Stato",'1')])]),
  anchors=["Il mercato del lavoro è","l'insieme delle contrattazioni","la legge della domanda","la forza-lavoro è una","disoccupazione, cioè","la condizione degli individui","interventi dello Stato"]),
4:dict(q="Quali sono le risorse e i rischi della flessibilità lavorativa?",root=N("LA FLESSIBILITÀ LAVORATIVA",'c',[
  ("è",[N("caratteristica di un mercato del lavoro in cui una persona si ritrova a cambiare più volte professione",'1'),N("tipica della società globale contemporanea",'1')]),
  ("può essere",[N("una risorsa",'1',[("per",[N("le aziende",'2'),N("i lavoratori che possono scegliere",'2')])]),N("uno svantaggio",'1',[("perché",[N("rende precaria la vita del lavoratore",'4')])])])]),
  anchors=["La flessibilità lavorativa è","una caratteristica di","tipica della società","una risorsa","le aziende","i lavoratori che possono","uno svantaggio","rende precaria"]),
}
FILL={'c':('#FFD6BD','#E8895A'),'1':('#FFF2A8','#D4B800'),'2':('#FFF2A8','#D4B800'),'3':('#CDF0DC','#4DAE78'),'4':('#E3D7F7','#9B7FD1')}
LEGN={'c':'concetto centrale','1':'parole chiave','3':'esempi','4':'conseguenze'}
CSSM='''
body{background:#fff}
.mt{position:absolute;left:60px;top:34px;font-family:'Bricolage Grotesque';font-weight:800;font-size:46px;color:#2060AF;width:1250px;line-height:1.1}
.leg{position:absolute;right:50px;top:30px;font-size:24px;font-weight:600;line-height:1.5}
.leg i{display:inline-block;width:22px;height:22px;border-radius:5px;margin-right:10px;vertical-align:-3px;border:2px solid}
.bx{position:absolute;border:3px solid;border-radius:14px;padding:6px 12px;font-size:34px;line-height:1.2;text-align:center;color:#0B1530;display:flex;align-items:center;justify-content:center;font-weight:600}
.bx.c{font-weight:800;letter-spacing:1px}
.lb{position:absolute;transform:translate(-50%,-50%);background:#fff;padding:0 12px;font-size:30px;color:#0B1530;font-weight:500;z-index:3;white-space:nowrap}
.hid{display:none}
.hl{background:#FFE600!important}
svg{position:absolute;left:0;top:0}
'''
def layout(m):
    ids=[];nodes={}
    def walk(n,d,par=None):
        i=f'n{len(nodes)}'; n['id']=i; n['d']=d; n['par']=par; nodes[i]=n; ids.append(i)
        for lb,kids in n['g']:
            for k in kids: walk(k,d+1,n)
    walk(m['root'],0)
    # foglie
    leaf=[0]
    def pos(n):
        kids=[k for lb,ks in n['g'] for k in ks]
        if not kids: n['cx']=leaf[0]+0.5; leaf[0]+=1; n['span']=1; return
        for k in kids: pos(k)
        n['cx']=sum(k['cx'] for k in kids)/len(kids); n['span']=sum(k['span'] for k in kids)
    pos(m['root']); L=leaf[0]
    X0,X1=60,1860; cw=(X1-X0)/L
    md=max(n['d'] for n in nodes.values())
    for n in nodes.values():
        n['x']=X0+n['cx']*cw
        w=min(n['span']*cw-26, 560 if n['d'] else 640)
        if n['d']==0: w=min(max(len(n['t'])*26+60,420),900)
        n['w']=w
        cpl=max(8,int((w-40)/17.5)); n['lines']=max(1,math.ceil(len(n['t'])/cpl*1.08))
    rowh={d:max(n['lines'] for n in nodes.values() if n['d']==d)*41+26 for d in range(md+1)}
    y=165; ytop={}
    for d in range(md+1):
        ytop[d]=y; y+=rowh[d]+(118 if d<md else 0)
    for n in nodes.values(): n['y']=ytop[n['d']]; n['h']=rowh[n['d']]
    return nodes,ids
def map_html(n,reveal,hl):
    m=MAPS[n]; nodes,ids=layout(m); e=html.escape
    if 'nodes' not in m: m['nodes']=nodes
    svg=[];lab=[];bx=[]
    def vis(i): return '' if i in reveal else ' hid'
    for i in ids:
        nd=nodes[i]; f=FILL[nd['k']]
        bx.append(f'<div class="bx{" c" if nd["k"]=="c" else ""}{vis(i)}{" hl" if i==hl else ""}" style="left:{nd["x"]-nd["w"]/2:.0f}px;top:{nd["y"]}px;width:{nd["w"]:.0f}px;height:{nd["h"]}px;background:{f[0]};border-color:{f[1]}">{e(nd["t"])}</div>')
    for i in ids:
        nd=nodes[i]
        if nd.get('note'): lab.append(f'<div class="{vis(i).strip()}" style="position:absolute;left:{nd["x"]-nd["w"]/2:.0f}px;width:{nd["w"]:.0f}px;top:{nd["y"]+nd["h"]+6}px;text-align:center;font-size:30px;font-weight:700;color:#0B1530">{e(nd["note"])}</div>')
    for i in ids:
        nd=nodes[i]
        if not nd['g']: continue
        y0=nd['y']+nd['h']; gs=[]
        for lb,kids in nd['g']:
            gx=sum(k['x'] for k in kids)/len(kids); gs.append((lb,kids,gx))
        multi=len(gs)>1
        ytr=y0+30
        # tronco
        first=nd['g'][0][1][0]['id']
        s=[]
        def line(x1,y1,x2,y2): s.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')
        def arrow(x,y): s.append(f'<path d="M{x-9:.0f} {y-16:.0f} L{x:.0f} {y:.0f} L{x+9:.0f} {y-16:.0f}" fill="none"/>')
        ylab=y0+58
        for lb,kids,gx in gs:
            kt=kids[0]['y']; s=[]
            def line(x1,y1,x2,y2,s=s): s.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')
            def arrow(x,y,s=s): s.append(f'<path d="M{x-9:.0f} {y-16:.0f} L{x:.0f} {y:.0f} L{x+9:.0f} {y-16:.0f}" fill="none"/>')
            line(nd['x'],y0,nd['x'],ytr)
            if abs(gx-nd['x'])>1: line(nd['x'],ytr,gx,ytr)
            line(gx,ytr,gx,ylab-14)
            shown=any(k['id'] in reveal for k in kids)
            if len(kids)==1:
                line(gx,ylab+14,gx,kt-2); arrow(gx,kt-2)
                svg.append(f'<g class="{"" if shown else "hid"}">'+''.join(s)+'</g>')
            else:
                ybar=kt-34; line(gx,ylab+14,gx,ybar)
                svg.append(f'<g class="{"" if shown else "hid"}">'+''.join(s)+'</g>')
                for k in kids:
                    s2=[]; s2.append(f'<line x1="{gx:.0f}" y1="{ybar:.0f}" x2="{k["x"]:.0f}" y2="{ybar:.0f}"/><line x1="{k["x"]:.0f}" y1="{ybar:.0f}" x2="{k["x"]:.0f}" y2="{kt-2:.0f}"/><path d="M{k["x"]-9:.0f} {kt-18:.0f} L{k["x"]:.0f} {kt-2:.0f} L{k["x"]+9:.0f} {kt-18:.0f}" fill="none"/>')
                    svg.append(f'<g class="{"" if k["id"] in reveal else "hid"}">'+''.join(s2)+'</g>')
            lab.append(f'<div class="lb{"" if shown else " hid"}" style="left:{gx:.0f}px;top:{ylab}px">{e(lb)}</div>')
    used=sorted({nd['k'] for nd in nodes.values()}&set(LEGN),key=lambda k:'c134'.index(k))
    leg='<div class=leg>'+''.join(f'<div><i style="background:{FILL[k][0]};border-color:{FILL[k][1]}"></i>{LEGN[k]}</div>' for k in used)+'</div>'
    return f'<div class=mt>{e(m["q"])}</div>{leg}<svg width=1920 height=1080 stroke="#0B1530" stroke-width="3" fill="none" stroke-linecap="round">{"".join(svg)}</svg>{"".join(lab)}{"".join(bx)}'
if __name__=='__main__':
    jobs=[]
    for n in MAPS:
        nodes,ids=layout(MAPS[n]); write(f'MT{n}',map_html(n,set(ids),None),CSSM); jobs.append(dict(html=f'{B}/html/MT{n}.html',out=f'{B}/png/MT{n}.png'))
        print(n,[(nodes[i]['lines'],round(nodes[i]['w'])) for i in ids], max(nodes[i]['y']+nodes[i]['h'] for i in ids))
    render(jobs)
