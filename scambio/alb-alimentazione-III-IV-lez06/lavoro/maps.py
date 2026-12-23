import json, sys, math
from PIL import ImageFont
sys.path.insert(0,'.')
from maps_data import MAPS
FR='/root/.fonts/Figtree-Regular.ttf'; FB='/root/.fonts/Figtree-Bold.ttf'; BR='/root/.fonts/BricolageGrotesque-ExtraBold.ttf'
COL={'pes':('#FFDCC6','#C2410C'),'pag':('#FFF3BF','#A16207'),'men':('#DDF3E4','#15803D'),'cel':('#DCEEFB','#1D4ED8'),'lil':('#EBDDF7','#7E22CE')}
def wrap(text,font,maxw):
    words=text.split(' '); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if font.getlength(t)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def layout(m,f):
    fr=ImageFont.truetype(FR,f); fb=ImageFont.truetype(FB,f); fh=ImageFont.truetype(BR,f)
    lh=int(f*1.15); pad=11
    nodes=[]  # dict: id,kind,x,y,w,h,lines,c,k
    HX=420; HW=340; SX=800; SW=1860-SX
    # sub dims
    br_layout=[]
    for bi,b in enumerate(m['br']):
        hl=wrap(b['t'],fh,HW-2*pad-8)
        subs=[]
        for s in b['subs']:
            maxw=900
            bl=[]
            for t in s['b']:
                bl.append(wrap(t,fr,maxw-2*pad-30))
            hh=wrap(s['h'],fb,maxw-2*pad) if s['h'] else []
            w=max([fb.getlength(x) for x in hh]+[fr.getlength(x)+30 for ls in bl for x in ls]+[100])+2*pad+26
            nlines=len(hh)+sum(len(x) for x in bl)
            subs.append({'s':s,'hl':hh,'bl':bl,'w':min(maxw,int(w)),'h':nlines*lh+2*pad})
        # righe
        rows=[];cur=[];cw=0
        for s in subs:
            if cur and cw+24+s['w']>SW: rows.append(cur);cur=[];cw=0
            cur.append(s); cw+=s['w']+(24 if len(cur)>1 else 0)
        if cur: rows.append(cur)
        rh=[max(s['h'] for s in r) for r in rows]
        bh=max(sum(rh)+14*(len(rows)-1), len(hl)*lh+2*pad)
        br_layout.append({'b':b,'hl':hl,'rows':rows,'rh':rh,'h':bh})
    tot=sum(x["h"] for x in br_layout)+18*(len(br_layout)-1)
    return br_layout,tot,lh,pad,(HX,HW,SX,SW)
def build(mid):
    m=MAPS[mid]
    for f in range(36,29,-1):
        brl,tot,lh,pad,(HX,HW,SX,SW)=layout(m,f)
        if tot<=830: break
    y0=176+max(0,(860-tot)//2)
    nodes=[];lines=[]
    # root
    rf=ImageFont.truetype(BR,f+4)
    rl=wrap(m['root']['t'],rf,330-2*pad)
    rh=len(rl)*int((f+4)*1.2)+2*pad
    ry=176+(860-rh)//2
    nodes.append({'id':'N0','x':60,'y':ry,'w':330,'h':rh,'cls':'pes','lines':rl,'head':True,'k':m['root']['k'],'fs':f+4})
    y=y0; nid=1
    for bl in brl:
        b=bl['b']; hh=len(bl['hl'])*lh+2*pad; by=y+(bl['h']-hh)//2
        hid=nid; nid+=1
        nodes.append({'id':f'N{hid}','x':HX,'y':by,'w':HW,'h':hh,'cls':b['c'],'lines':bl['hl'],'head':True,'k':b['k'],'fs':f,'parent':'N0'})
        yy=y; 
        for r,rhh in zip(bl["rows"],bl["rh"]):
            x=SX
            for s in r:
                sid=nid; nid+=1
                nodes.append({'id':f'N{sid}','x':x,'y':yy,'w':s['w'],'h':rhh,'cls':s['s']['c'],'hl':s['hl'],'bl':s['bl'],'k':s['s']['k'],'fs':f,'parent':f'N{hid}','head':False})
                x+=s['w']+24
            yy+=rhh+14
        y+=bl["h"]+18
    return m,nodes,f,lh,pad
def html(mid,cues,total,final_hold=4.0):
    m,nodes,f,lh,pad=build(mid)
    byid={n['id']:n for n in nodes}
    # connettori: path elbow da genitore a figlio
    paths=[]
    for n in nodes:
        if 'parent' not in n: continue
        p=byid[n['parent']]
        x1=p['x']+p['w']; y1=p['y']+p['h']/2; x2=n['x']; y2=n['y']+n['h']/2
        xm=(x1+x2)/2 if p['id']=='N0' else x1+(x2-x1)*0.5
        if x2<=x1+10:  # sub nella stessa riga, non primo: collega dall'alto
            xm=x2+n['w']/2; paths.append((n['id'],f'M{x1-0:.0f},{y1:.0f}'))
            continue
        paths.append((n['id'],f'M{x1:.0f},{y1:.0f} H{xm:.0f} V{y2:.0f} H{x2:.0f}'))
    # i sub oltre il primo di riga: linea orizzontale dal precedente
    for i,n in enumerate(nodes):
        if 'parent' in n and n['parent'] and not n['head']:
            prev=nodes[i-1]
            if not prev['head'] and prev['y']==n['y'] and prev['parent']==n['parent']:
                paths=[q for q in paths if q[0]!=n['id']]
                paths.append((n['id'],f"M{prev['x']+prev['w']:.0f},{prev['y']+prev['h']/2:.0f} H{n['x']:.0f}"))
    nd=[]
    for n in nodes:
        c=COL[n['cls']]
        if n['head']:
            body=''.join(f'<div class="ln">{l}</div>' for l in n['lines'])
            st=f"font:400 {n['fs']}px/{int(n['fs']*1.2 if n['id']=='N0' else lh)}px Bri;text-align:center"
        else:
            body=''.join(f'<div class="ln hd">{l}</div>' for l in n['hl'])
            for ls in n['bl']:
                for i,l in enumerate(ls): body+=f'<div class="ln b{1 if i==0 else 0}">{l}</div>'
            st=f"font:400 {n['fs']}px/{lh}px Fig"
        nd.append({'id':n['id'],'x':n['x'],'y':n['y'],'w':n['w'],'h':n['h'],'bg':c[0],'bd':c[1],'body':body,'st':st+f";padding:{max(2,pad-4)}px {pad+2}px"})
    D={'nodes':nd,'paths':paths,'cues':cues,'total':total,'titolo':m['titolo'],'f':f}
    return D,f
TEMPLATE=open('/tmp/claude-0/s/579334707190/scratchpad/prod/map_tpl.html').read() if False else None
