import re,cv2,numpy as np,subprocess
subprocess.check_call(['python3','/home/user/w/vec/work18/buildC.py'])
o=cv2.imread('/home/user/w/pptx/ppt/media/image18.jpeg')
s=open('/home/user/w/vec/work18/image18_c.svg').read()
els=open('/home/user/w/vec/work18/text_els.svg').read().replace('font-family="Jost"',"font-family=\"Jost, Futura, 'Century Gothic', sans-serif\"")
s='\n'.join(l for l in s.split('\n') if not l.startswith('<text '))
k=s.rindex('</svg>');s=s[:k]+'<g id="titoli">\n'+els+'\n</g>\n'+s[k:]
def col(pts):
    px=np.array([o[int(y),int(x)][::-1] for x,y in pts],float)
    c=np.median(px,axis=0);return '#%02X%02X%02X'%tuple(int(round(v)) for v in c)
def recolor(s,start_marker,vertical_chunk=16,horiz_chunk=40):
    i=s.index(start_marker);j=s.index('</g>',i);blk=s[i:j]
    out=['<g stroke-width="5.2" stroke-linecap="butt">']
    for m in re.finditer(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"/>',blk):
        x1,y1,x2,y2=map(float,m.groups())
        if x1==x2:
            xi=int(round(x1-0.5))
            for ya in range(int(y1),int(y2),vertical_chunk):
                yb=min(ya+vertical_chunk,y2)
                pts=[(xi+dx,y) for dx in (0,1) for y in range(ya,int(yb))]
                out.append(f'<line x1="{x1}" y1="{ya}" x2="{x1}" y2="{yb+0.6 if yb<y2 else yb}" stroke="{col(pts)}"/>')
        else:
            yi=int(round(y1-0.5))
            for xa in range(int(x1),int(x2),horiz_chunk):
                xb=min(xa+horiz_chunk,x2)
                pts=[(x,yi+dy) for dy in (0,1) for x in range(xa,int(xb))]
                out.append(f'<line x1="{xa}" y1="{y1}" x2="{xb+0.6 if xb<x2 else xb}" y2="{y1}" stroke="{col(pts)}"/>')
    return s[:i]+'\n'.join(out)+'\n'+s[j:]
s=recolor(s,'<g stroke="#A96264" stroke-width="5.2">\n<line x1="1356.0"')
open('/home/user/w/vec/image18.svg','w').write(s)
