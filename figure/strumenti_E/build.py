import sys, json, math
def build(jpath, mpath, out, title):
    d=json.load(open(jpath)); m=json.load(open(mpath))
    W,H=d['w'],d['h']; s=1080.0/H
    f=lambda v: ('%.2f'%(v*s)).rstrip('0').rstrip('.')
    pt=lambda p: f(p[0])+' '+f(p[1])
    o=[]
    o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" font-family="Figtree, sans-serif">'%(f(W),f(H),f(W),f(H)))
    o.append('<title>%s</title>'%title)
    o.append('<rect width="100%" height="100%" fill="#fff"/>')
    lw=m.get('line_w',0.65)*s
    o.append('<g fill="none" stroke="%s" stroke-width="%.2f" stroke-linejoin="round" stroke-linecap="round">'%(m.get('line_col','#8f8f8f'),lw))
    for p in d['polys']:
        if m.get('drop_bottom') and min(q[1] for q in p)>H-3: continue
        o.append('<path d="M'+' L'.join(pt(q) for q in p)+'"/>')
    o.append('</g>')
    if d.get('icons'):
        o.append('<path fill="%s" fill-rule="evenodd" d="'%m.get('icon','#8c8c8c')+' '.join('M'+' L'.join(pt(q) for q in p)+' Z' for p in d['icons'])+'"/>')
    o.append('<g fill="%s" stroke="%s" stroke-width="%.2f" stroke-linejoin="round">'%(m.get('blue','#5cc4f1'),m.get('piece_stroke','#8a9aa6'),lw))
    for p in d['pieces']:
        o.append('<path d="M'+' L'.join(pt(q) for q in p)+' Z"/>')
    o.append('</g>')
    if d['dashes']:
        o.append('<g fill="none" stroke="%s" stroke-width="%.2f">'%(m.get('pink','#eb4e58'),lw*1.6))
        for q in d['dashes']:
            o.append('<path d="M'+' L'.join(pt(r) for r in q)+'"/>')
        o.append('</g>')
    o.append('<g fill="none" stroke="%s" stroke-width="%.2f">'%(m.get('grain','#7d97a6'),lw*1.1))
    gs=sorted([[g[0],min(g[1],g[3]),g[2],max(g[1],g[3])] for g in d['grains']],key=lambda g:(round(g[0]/4),g[1]))
    mg=[]
    for g in gs:
        if mg and abs(mg[-1][0]-g[0])<4 and g[1]-mg[-1][3]<=40:
            mg[-1][3]=max(mg[-1][3],g[3]); mg[-1][2]=g[2]
        else: mg.append(g)
    for i,g in enumerate(mg):
        g=[g[0],g[1],g[2],g[3]]
        o.append('<path d="M%s L%s"/>'%(f(g[0])+' '+f(g[1]),f(g[2])+' '+f(g[3])))
    for g in m.get('grain_add',[]):
        o.append('<path d="M%s L%s"/>'%(f(g[0])+' '+f(g[1]),f(g[2])+' '+f(g[3])))
    o.append('</g>')
    items=[]
    byid={str(t['id']):t for t in d['texts']}
    for k,v in m['text'].items():
        if '+' in k:
            ts=[byid[i] for i in k.split('+')]
            bb=[min(t['bbox'][0] for t in ts),min(t['bbox'][1] for t in ts),max(t['bbox'][2] for t in ts),max(t['bbox'][3] for t in ts)]
            items.append((k,dict(bbox=bb,kind=ts[0]['kind'],color=ts[0]['color']),v))
        else: items.append((k,byid[k],v))
    # split clusters: '#A B' -> separate words proportionally
    items2=[]
    for k,t,st in items:
        if st.startswith('#'):
            ws=st[1:].split(' '); x0,y0,x1,y1=t['bbox']; n=sum(len(w) for w in ws); pos=x0; wid=x1-x0
            for i,w in enumerate(ws):
                ww=wid*len(w)/n
                items2.append((k+'_'+str(i),dict(bbox=[pos,y0,pos+ww,y1],kind=t['kind'],color=t['color']),w)); pos+=ww
        else: items2.append((k,t,st))
    # line-consistent sizes for gray captions
    def metr(t,st):
        top=0.72 if any(c in st for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789bdfhklt') else 0.52
        bot=0.22 if any(c in st for c in 'gjpqy') else 0
        return top,bot
    lines={}
    for k,t,st in items2:
        if t['kind']=='out' and not st.startswith('^') and not (t['color'][2]-t['color'][0]>60):
            top,bot=metr(t,st); x0,y0,x1,y1=t['bbox']
            lines.setdefault(round((y0+y1)/2/6),[]).append((k,(y1-y0)/(top+bot),y1-bot*(y1-y0)/(top+bot)))
    lsz={}
    for key,v in lines.items():
        szs=sorted(z for _,z,_ in v if True); 
        base=sorted(b for _,_,b in v)
        for k,z,b in v: lsz[k]=(szs[len(szs)//2],base[len(base)//2])
    for k,t,st in items2:
        rot=st.startswith('^'); st=st.lstrip('^')
        x0,y0,x1,y1=t['bbox']
        if 'ovr' in m and k in m['ovr']: 
            ov=m['ovr'][k]; x0,y0,x1,y1=ov
        # enforce min font size 22 (view units)
        top_=0.72 if any(c in st for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789bdfhklt') else 0.52
        bot_=0.22 if any(c in st for c in 'gjpqy') else 0
        dim=(x1-x0) if rot else (y1-y0)
        szn=dim/(top_+bot_)
        if szn*s<22.5 and not (k in lsz) and len(st)<=3:
            f_=22.5/s/szn; cx,cy=(x0+x1)/2,(y0+y1)/2
            hw,hh=(x1-x0)/2*f_,(y1-y0)/2*f_
            x0,x1,y0,y1=(x0,x1,cy-hh,cy+hh) if (len(st)>3 and not rot) else (cx-hw,cx+hw,cy-hh,cy+hh)
        top=0.72 if any(c in st for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789bdfhklt') else 0.52
        bot=0.22 if any(c in st for c in 'gjpqy') else 0
        if t['kind']=='in': col='#ffffff'
        elif t['color'][2]-t['color'][0]>60: col=m.get('cyan','#02b7ee')
        else: col=m.get('textcol','#737373')
        wt=m.get('weight',{}).get(k,'400')
        if rot:
            sz=(x1-x0)/(top+bot)
            cx=(x0+x1)/2; 
            # baseline on right side for rotate(-90): glyph top points left
            bx=x0+top*sz
            L=y1-y0
            o.append('<text transform="translate(%s %s) rotate(-90)" font-size="%s" fill="%s" textLength="%s" lengthAdjust="spacingAndGlyphs" font-weight="%s">%s</text>'%(f(bx),f(y1),f(sz),col,f(L),wt,st))
        else:
            sz=(y1-y0)/(top+bot)
            by=y1-bot*sz
            if k in lsz and top==0.52 and bot==0: sz,by=lsz[k]
            o.append('<text x="%s" y="%s" font-size="%s" fill="%s" textLength="%s" lengthAdjust="spacingAndGlyphs" font-weight="%s">%s</text>'%(f(x0),f(by),f(sz),col,f(x1-x0),wt,st))
    if m.get('bottom_line'): o.append('<path d="M0 %s L%s %s" stroke="%s" stroke-width="%.2f" fill="none"/>'%(f(H-0.5),f(W),f(H-0.5),m['bottom_line'],s))
    o.append('</svg>')
    open(out,'w').write('\n'.join(o))
    print(out,len('\n'.join(o)))
if __name__=='__main__': build(*sys.argv[1:5])
