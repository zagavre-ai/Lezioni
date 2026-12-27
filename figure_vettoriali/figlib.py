"""figlib: cartamodelli in vettoriale.  Coordinate in CENTIMETRI (x a destra, y in basso).
Uso:
    f=Fig('Il tracciato del dietro')
    f.step("chip html", "frase letta dalla voce (numeri in lettere)")  # apre un passo
    f.line((0,0),(0,58)); f.pt('A',0,0,dx=-30,dy=-10); f.curve([(..),(..)]); f.poly([...],closed=True)
    f.text(x,y,'testo'); f.dim(a,b,'23 cm')  # quota
    steps,fr,say = f.build()           # steps: [{svg,chip}], fr: frazioni dei tempi, say: testo della voce
Colori (stile della prof): INK nero-blu per contorni, RED per le trasformazioni (rosso della prof), BLU per i punti,
CEL azzurro tratteggiato per le guide.  Tutto e' auto-adattato a 880x820 px; le scritte dei punti sono 30 px."""
import math
INK='#0B1530'; BLU='#2060AF'; CEL='#7DB4F2'; RED='#D8262B'; GRN='#2E9E6B'
class Fig:
    def __init__(s,title=''):
        s.title=title; s.steps=[]; s.W=880; s.H=820; s.pad=60
    def step(s,chip,say=''):
        s.steps.append(dict(chip=chip,say=say,prims=[]))
    def _add(s,p): s.steps[-1]['prims'].append(p)
    def line(s,a,b,c=INK,w=3,dash=''): s._add(('line',a,b,c,w,dash))
    def poly(s,pts,c=INK,w=3,closed=False,fill='none',dash=''): s._add(('poly',pts,c,w,closed,fill,dash))
    def curve(s,pts,c=INK,w=3,dash='',closed=False): s._add(('curve',pts,c,w,dash,closed))   # curva morbida per i punti dati
    def circle(s,cx,cy,r,c=INK,w=3,dash='',fill='none'): s._add(('circle',cx,cy,r,c,w,dash,fill))
    def arc(s,cx,cy,r,a0,a1,c=INK,w=3,dash=''): s._add(('arc',cx,cy,r,a0,a1,c,w,dash))   # angoli in gradi, 0=destra, 90=giu
    def pt(s,name,x,y,dx=10,dy=-8,c=BLU): s._add(('pt',name,x,y,dx,dy,c))
    def text(s,x,y,t,size=30,c=INK,anchor='start',dx=0,dy=0): s._add(('text',x,y,t,size,c,anchor,dx,dy))
    def dim(s,a,b,label,off=0.0,c=GRN): s._add(('dim',a,b,label,off,c))
    def _bbox(s):
        xs=[];ys=[]
        for st in s.steps:
            for p in st['prims']:
                k=p[0]
                if k in('line',): xs+= [p[1][0],p[2][0]]; ys+=[p[1][1],p[2][1]]
                elif k in('poly','curve'):
                    for q in p[1]: xs.append(q[0]); ys.append(q[1])
                elif k=='circle': xs+=[p[1]-p[3],p[1]+p[3]]; ys+=[p[2]-p[3],p[2]+p[3]]
                elif k=='arc':
                    cx,cy,r,a0,a1=p[1:6]
                    for a in (a0,a1,*range(int(min(a0,a1)),int(max(a0,a1))+1,15)):
                        xs.append(cx+r*math.cos(math.radians(a))); ys.append(cy+r*math.sin(math.radians(a)))
                elif k in('pt','text'): xs.append(p[2] if k=='pt' else p[1]); ys.append(p[3] if k=='pt' else p[2])
                elif k=='dim': xs+=[p[1][0],p[2][0]]; ys+=[p[1][1],p[2][1]]
        return min(xs),min(ys),max(xs),max(ys)
    def build(s):
        x0,y0,x1,y1=s._bbox(); w=max(x1-x0,1e-6); h=max(y1-y0,1e-6)
        S=min((s.W-2*s.pad)/w,(s.H-2*s.pad)/h); s.S=S
        ox=s.W/2-(x0+x1)/2*S; oy=s.H/2-(y0+y1)/2*S+10
        X=lambda x:ox+x*S; Y=lambda y:oy+y*S
        def cr(pts,closed):
            P=[(X(a),Y(b)) for a,b in pts]
            if len(P)<3: return 'M%.1f,%.1f L%.1f,%.1f'%(P[0]+P[-1])
            if closed: Q=[P[-1]]+P+[P[0],P[1]]
            else: Q=[P[0]]+P+[P[-1]]
            d='M%.1f,%.1f'%Q[1]
            for i in range(1,len(Q)-2):
                p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
                c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
                d+=' C%.1f,%.1f %.1f,%.1f %.1f,%.1f'%(c1+c2+p2)
            return d+(' Z' if closed else '')
        out=[]; say=[]
        for st in s.steps:
            g=[]
            for p in st['prims']:
                k=p[0]; da=lambda d:(f' stroke-dasharray="{d}"' if d else '')
                if k=='line':
                    (a,b,c,w,d)=p[1:]; g.append(f'<line x1="{X(a[0]):.1f}" y1="{Y(a[1]):.1f}" x2="{X(b[0]):.1f}" y2="{Y(b[1]):.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{da(d)}/>')
                elif k=='poly':
                    pts,c,w,cl,fi,d=p[1:]; pp=' '.join('%.1f,%.1f'%(X(a),Y(b)) for a,b in pts)
                    g.append(f'<{"polygon" if cl else "polyline"} points="{pp}" fill="{fi}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da(d)}/>')
                elif k=='curve':
                    pts,c,w,d,cl=p[1:]; g.append(f'<path d="{cr(pts,cl)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{da(d)}/>')
                elif k=='circle':
                    cx,cy,r,c,w,d,fi=p[1:]; g.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{r*S:.1f}" fill="{fi}" stroke="{c}" stroke-width="{w}"{da(d)}/>')
                elif k=='arc':
                    cx,cy,r,a0,a1,c,w,d=p[1:]; n=max(8,int(abs(a1-a0)/4)); pts=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
                    pp=' '.join('%.1f,%.1f'%(X(a),Y(b)) for a,b in pts); g.append(f'<polyline points="{pp}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{da(d)}/>')
                elif k=='pt':
                    n,x,y,dx,dy,c=p[1:]; g.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="6" fill="{c}"/><text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" font-family="FigB" font-size="30" fill="{c}">{n}</text>')
                elif k=='text':
                    x,y,t,sz,c,an,dx,dy=p[1:]; g.append(f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" font-family="FigB" font-size="{max(30,sz)}" fill="{c}" text-anchor="{an}">{t}</text>')
                elif k=='dim':
                    a,b,lab,off,c=p[1:]; ax,ay,bx,by=X(a[0]),Y(a[1]),X(b[0]),Y(b[1]); L=math.hypot(bx-ax,by-ay) or 1; nx,ny=-(by-ay)/L,(bx-ax)/L; o=off*S if off else 36
                    ax+=nx*o;ay+=ny*o;bx+=nx*o;by+=ny*o
                    g.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{c}" stroke-width="2"/><text x="{(ax+bx)/2+nx*10:.1f}" y="{(ay+by)/2+ny*10+10:.1f}" font-family="FigB" font-size="30" fill="{c}" text-anchor="middle">{lab}</text>')
            out.append(dict(svg=''.join(g),chip=st['chip']))
            say.append(st['say'])
        L=[max(len(x),20) for x in say]; tot=sum(L); acc=0; fr=[]
        for l in L: fr.append(acc/tot*0.9); acc+=l
        return out,fr,' '.join(x for x in say if x)
