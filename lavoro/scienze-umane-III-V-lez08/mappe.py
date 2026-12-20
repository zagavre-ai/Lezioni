# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw
import lib, core, voices, contenuto as c, cards
from lib import font, FB, FR, BR, NOTTE, GIALLO, W, H, wrap_rich, text
COL={'pesca':((255,222,200),(226,120,70)),'giallo':((255,246,190),(205,170,0)),'menta':((208,240,224),(50,150,105)),'lilla':((230,216,247),(125,85,190)),'celeste':((208,230,250),(55,125,200))}
LEG=[('pesca','concetto centrale'),('celeste','date e sequenze'),('giallo','parole chiave'),('menta','esempi e opere'),('lilla','conseguenze')]
PAD=(20,8); LH=42; SZ=34
MAXW={'pesca':780,'giallo':470,'menta':270,'lilla':300,'celeste':300}
MAXW0=dict(MAXW)
MAPW={'POL':{'menta':400,'giallo':480}}
def meas(n,maxw):
    n['_size']=SZ+(6 if n['c']=='pesca' else 0)
    fnm=FB if n['c'] in('pesca','giallo') else FR
    n['_fn']=FB if n['c']=='pesca' else (FB if n['c']=='giallo' else FR)
    ls=wrap_rich([(n['t'].upper() if n['c']=='pesca' else n['t'],n['_fn'])],n['_size'],MAXW[n['c']])
    n['_ls']=ls; f=font(n['_fn'],n['_size'])
    n['_w']=int(max(sum(f.getlength(w)+f.getlength(' ') for w,_ in l)-f.getlength(' ') for l in ls)+2*PAD[0])
    n['_h']=len(ls)*LH+2*PAD[1]
    for lab,kids in n['g']:
        for k in kids: meas(k,maxw)
def span(n):
    gw=[]
    for lab,kids in n['g']: gw.append(sum(span(k) for k in kids)+40*(len(kids)-1))
    kw=sum(gw)+70*(len(gw)-1) if gw else 0
    n['_span']=max(n['_w']+20,kw); return n['_span']
def place(n,left,depth,ys,hmax):
    n['_d']=depth
    x=left; centers=[]
    tot=sum(sum(k['_span'] for k in ks)+40*(len(ks)-1) for _,ks in n['g'])+70*max(0,len(n['g'])-1)
    x=left+(n['_span']-tot)/2 if n['g'] else left
    for lab,kids in n['g']:
        for k in kids:
            place(k,x,depth+1,ys,hmax); x+=k['_span']+40
        x+=30
    if n['g']:
        cs=[k['_cx'] for _,ks in n['g'] for k in ks]; n['_cx']=(min(cs)+max(cs))/2
    else: n['_cx']=left+n['_span']/2
    hmax[depth]=max(hmax.get(depth,0),n['_h'])
def flat(n,out):
    out.append(n)
    for lab,kids in n['g']:
        for k in kids: flat(k,out)
def draw_map(key,m,vis,lit,fade,page):
    """vis: set id nodi visibili; lit: id; fade: dict id->alpha"""
    img=lib.base_white(page,None); d=ImageDraw.Draw(img)
    y=150
    for ln in wrap_rich([(m['dom'],FB)],36,1010):
        d.text((80,y),' '.join(w for w,_ in ln),font=font(FB,36),fill=NOTTE,anchor='lm'); y+=42
    for i,(ck,lab) in enumerate(LEG):
        fc,bc=COL[ck]; x=1130+(i%3)*260 if i<3 else 1130+(i-3)*260; yy=150 if i<3 else 192
        d.rounded_rectangle((x,yy-11,x+28,yy+11),6,fill=fc,outline=bc,width=3); d.text((x+38,yy),lab,font=font(FB,24),fill=NOTTE,anchor='lm')
    root=m['_root']; hm=m['_hm']; ytop=m['_ytop']
    ys={}; yy=ytop
    for dp in sorted(hm): ys[dp]=yy; yy+=hm[dp]+m['_gap']+m['_extra'].get(dp+1,0)
    def nbox(n):
        x0=n['_cx']-n['_w']/2; y0=ys[n['_d']]; return (x0,y0,x0+n['_w'],y0+n['_h'])
    def alpha_of(n): return fade.get(n['_id'],1.0) if n['_id'] in vis else 0
    nodes=[]; flat(root,nodes)
    for n in nodes:
        if n['_id'] not in vis: continue
        a=alpha_of(n); x0,y0,x1,y1=nbox(n)
        # frecce dal padre
        # (disegnate dal padre sotto)
    def edges(n):
        x0,y0,x1,y1=nbox(n); px=n['_cx']; pb=y1
        for gi,(lab,kids) in enumerate(n['g']):
            ks=[k for k in kids if k['_id'] in vis]
            if not ks: continue
            a=min(alpha_of(k) for k in ks); col=NOTTE+(int(255*a),)
            ln=Image.new('RGBA',img.size,(0,0,0,0)); ld=ImageDraw.Draw(ln)
            gx=(min(k['_cx'] for k in kids)+max(k['_cx'] for k in kids))/2
            ytk=ys[kids[0]['_d']]
            ymid=pb+(ytk-pb)*0.42 if lab else pb+(ytk-pb)*0.35
            bus=ytk-30
            if len(n['g'])>1:
                # tronco comune + sbarra fra i gruppi
                gxs=[(min(k['_cx'] for k in ks2)+max(k['_cx'] for k in ks2))/2 for _,ks2 in n['g']]
                ld.line((px,pb,px,pb+28),fill=col,width=4); ld.line((min(gxs+[px]),pb+28,max(gxs+[px]),pb+28),fill=col,width=4)
                ld.line((gx,pb+28,gx,bus if len(kids)>1 or abs(gx-kids[0]['_cx'])>1 else ytk),fill=col,width=4)
            else:
                ld.line((px,pb,px,bus if len(kids)>1 or abs(px-kids[0]['_cx'])>1 else ytk),fill=col,width=4)
                if abs(px-gx)>1: ld.line((px,ymid,gx,ymid),fill=col,width=4)
            if len(kids)>1 or abs(gx-kids[0]['_cx'])>1:
                if len(n['g'])==1 and abs(px-gx)>1: pass
                ld.line((min(k['_cx'] for k in kids),bus,max(k['_cx'] for k in kids),bus),fill=col,width=4)
            for k in ks:
                kx=k['_cx']; ka=int(255*alpha_of(k)); kc=NOTTE+(ka,)
                ld.line((kx,bus if (len(kids)>1 or abs(gx-kx)>1) else ytk-34,kx,ytk-2),fill=kc,width=4)
                ld.polygon([(kx-11,ytk-16),(kx+11,ytk-16),(kx,ytk-1)],fill=kc)
            img.alpha_composite(ln)
            if lab:
                lf=font(FR,34); ly=(pb+bus)/2 if len(n['g'])==1 else (pb+28+bus)/2
                dd=ImageDraw.Draw(img); dd.text((gx+14,ly),lab,font=lf,fill=NOTTE+(int(255*a),),anchor='lm')
        for lab,kids in n['g']:
            for k in kids: edges(k)
    edges(root)
    d=ImageDraw.Draw(img)
    for n in nodes:
        if n['_id'] not in vis: continue
        a=alpha_of(n); x0,y0,x1,y1=nbox(n); fc,bc=COL[n['c']]
        on=(lit==n['_id'])
        if on: fc,bc=(255,236,60),(214,170,0)
        lay=Image.new('RGBA',img.size,(0,0,0,0)); ld=ImageDraw.Draw(lay)
        ld.rounded_rectangle((x0,y0,x1,y1),18,fill=fc+(int(255*a),),outline=bc+(int(255*a),),width=8 if on else 5)
        yy2=y0+PAD[1]
        for l in n['_ls']:
            f=font(n['_fn'],n['_size']); tot=sum(f.getlength(w)+f.getlength(' ') for w,_ in l)-f.getlength(' ')
            cx=(x0+x1)/2-tot/2
            for w,_ in l:
                ww=w.upper() if n['c']=='pesca' else w
                ld.text((cx,yy2),ww,font=f,fill=NOTTE+(int(255*a),)); cx+=f.getlength(w)+f.getlength(' ')
            yy2+=LH
        img.alpha_composite(lay)
    return img
def prepara(key):
    m=c.MAPPE[key]; root=m['root']
    for g_,mg_ in ((1,1),(1,.85),(.9,.85),(.8,.85)):
        MAXW.update(MAXW0); MAXW['giallo']=int(MAXW0['giallo']*g_); MAXW['menta']=int(MAXW0['menta']*mg_); MAXW.update(MAPW.get(key,{}))
        meas(root,0); span(root); hm={}; place(root,0,0,None,hm)
        nodes_=[]; flat(root,nodes_)
        wt=max(n['_cx']+n['_w']/2 for n in nodes_)-min(n['_cx']-n['_w']/2 for n in nodes_)
        th=sum(hm.values())+70*(len(hm)-1)
        if wt<=1790 and th<=755: break
    # centra nell'area
    nodes=[]; flat(root,nodes)
    minx=min(n['_cx']-n['_w']/2 for n in nodes); maxx=max(n['_cx']+n['_w']/2 for n in nodes)
    wtot=maxx-minx; sc=1.0
    off=(W-wtot)/2-minx
    for i,n in enumerate(nodes): n['_cx']+=off; n['_id']=i
    gap=70
    toth=sum(hm.values())+gap*(len(hm)-1)
    m['_root']=root; m['_hm']=hm; m['_gap']=gap; m['_ytop']=max(232,int(232+(975-232-toth)/2))
    ex={}
    for n in nodes:
        if len(n['g'])>1: ex[n['_d']+1]=50
    m['_extra']=ex; toth+=sum(ex.values()); m['_ytop']=max(232,int(232+(975-232-toth)/2))
    m['_toth']=toth; m['_wtot']=wtot; m['_n']=len(nodes)
    return m
def mappa(key,page):
    m=prepara(key); v=voices.info('M_'+key); nodes=[]; flat(m['_root'],nodes)
    assert len(nodes)==len(v['starts']),(key,len(nodes),len(v['starts']))
    off=1.0; D=off+v['dur']+0.5+4.0; vis=set(); st=[]
    st.append((0,core.save_state(draw_map(key,m,set(),None,{},page),f'w_m{key}_0')))
    for i,n in enumerate(nodes):
        t=off+v['starts'][i]-0.05
        for j,al in enumerate((0.35,0.7)):
            st.append((t+j*0.06,core.save_state(draw_map(key,m,vis|{i},i,{i:al},page),f'w_m{key}_{i}_{j}')))
        vis=vis|{i}
        st.append((t+0.12,core.save_state(draw_map(key,m,vis,i,{},page),f'w_m{key}_{i}_h')))
    tend=off+v['dur']+0.3
    st.append((tend,core.save_state(draw_map(key,m,vis,None,{},page),f'w_m{key}_fin')))
    audio=[(cards.TRS,0,-6),(v['path'],off,0),(cards.TRS,tend,-9),(cards.TRS,tend+1.7,-12),(cards.TRS,tend+3.3,-12)]
    return core.piece('mappa_'+key,D,st,base='white',audio=audio),m
