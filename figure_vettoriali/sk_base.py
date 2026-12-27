"""sk_base: aiuti comuni per i cartamodelli delle gonne (argomenti 5-8).  Coordinate locali in cm:
origine = punto A del tracciato base (centro vita, in alto), x verso il FIANCO, y verso il basso.
RFig specchia la x (mirror=True) cosi' il centro sta a destra come nei disegni della prof."""
from figlib import *
import math
CY='#5BC5F2'; CYD='#00B0EB'; WHT='#FFFFFF'; GRY='#6B7280'; PINK='#F4B8B8'

class RFig(Fig):
    def __init__(s,title='',mirror=False):
        super().__init__(title); s.mirror=mirror; s._rt=[]
    def M(s,p): return (-p[0],p[1]) if s.mirror else (p[0],p[1])
    def step(s,chip,say=''):
        super().step(chip,say); s._rt.append([])
    def line(s,a,b,c=INK,w=3,dash=''): super().line(s.M(a),s.M(b),c,w,dash)
    def poly(s,pts,c=INK,w=3,closed=False,fill='none',dash=''): super().poly([s.M(p) for p in pts],c,w,closed,fill,dash)
    def curve(s,pts,c=INK,w=3,dash='',closed=False): super().curve([s.M(p) for p in pts],c,w,dash,closed)
    def smooth(s,pts,c=INK,w=3,dash='',closed=False,n=10,fill='none'):
        """curva morbida campionata (permette il riempimento)"""
        q=cr_sample(pts,n,closed); super().poly([s.M(p) for p in q],c,w,closed,fill,dash)
    def pt(s,name,x,y,dx=10,dy=-8,c=BLU): super().pt(name,s.M((x,y))[0],y,dx,dy,c)
    def text(s,x,y,t,size=30,c=INK,anchor='start',dx=0,dy=0): super().text(s.M((x,y))[0],y,t,size,c,anchor,dx,dy)
    def circle(s,cx,cy,r,c=INK,w=3,dash='',fill='none'): super().circle(s.M((cx,cy))[0],cy,r,c,w,dash,fill)
    def dim(s,a,b,label,off=0.0,c=GRN): super().dim(s.M(a),s.M(b),label,off,c)
    def rtext(s,x,y,t,ang=-90,c=WHT,size=30):
        """scritta ruotata (ang gradi, -90 = dal basso verso l'alto), centrata in (x,y)"""
        s._rt[-1].append((s.M((x,y)),t,ang,c,size))
    def scissors(s,x,y,ang=0,k=1.0):
        """forbici stilizzate (come nei disegni della prof): due lame incrociate e due anelli"""
        c=math.cos(math.radians(ang)); sn=math.sin(math.radians(ang))
        R=lambda u,v:(x+k*(u*c-v*sn),y+k*(u*sn+v*c))
        s.line(R(-1.2,-0.5),R(1.2,0.5),GRY,2); s.line(R(-1.2,0.5),R(1.2,-0.5),GRY,2)
        s.circle(*R(-1.5,0.8),0.35*k,GRY,2); s.circle(*R(-1.5,-0.8),0.35*k,GRY,2)
    def build(s):
        rts=s._rt; s._rt=[[] for _ in rts]
        out=super().build()
        x0,y0,x1,y1=s._bbox(); S=s.S
        ox=s.W/2-(x0+x1)/2*S; oy=s.H/2-(y0+y1)/2*S+10
        for st,items in zip(out[0],rts):
            for (p,t,ang,c,sz) in items:
                X=ox+p[0]*S; Y=oy+p[1]*S
                st['svg']+=f'<text transform="translate({X:.1f},{Y:.1f}) rotate({ang})" font-family="FigB" font-size="{sz}" fill="{c}" text-anchor="middle" dominant-baseline="central">{t}</text>'
        s._rt=rts
        return out

def cr_sample(pts,n=10,closed=False):
    P=list(pts)
    if closed: Q=[P[-1]]+P+[P[0],P[1]]
    else: Q=[P[0]]+P+[P[-1]]
    out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        for k in range(n):
            t=k/n; u=1-t
            out.append((u**3*p1[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t**3*p2[0], u**3*p1[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t**3*p2[1]))
    if not closed: out.append(P[-1])
    return out

def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def dist(a,b): return math.hypot(b[0]-a[0],b[1]-a[1])
def along(a,b,d):
    L=dist(a,b); return (a[0]+(b[0]-a[0])*d/L,a[1]+(b[1]-a[1])*d/L)
def inter(p1,p2,p3,p4):
    """intersezione delle rette p1p2 e p3p4"""
    x1,y1=p1;x2,y2=p2;x3,y3=p3;x4,y4=p4
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    a=x1*y2-y1*x2; b=x3*y4-y3*x4
    return ((a*(x3-x4)-(x1-x2)*b)/d,(a*(y3-y4)-(y1-y2)*b)/d)

# ---- gonna base a tubo (misure del PDF, taglia 42): UA=21, semivita 34, semibacino 47
UA=21.0
def base(kind):
    """punti del tracciato base (origine A, x verso il fianco).  kind='dietro'|'davanti'"""
    d=(kind=='dietro')
    BD=23.0 if d else 24.0; F1x=19.5; A1y=1.5 if d else 1.0; dart=3.0 if d else 2.0; dl=12.0 if d else 10.0
    P=dict(BD=BD,A=(0,0),A1=(0,A1y),F1=(F1x,0),B=(0,UA-3),D=(BD,UA-3),C=(0,58.0),E=(BD,58.0),E1=(BD-1,58.0),dart=dart,dl=dl)
    side=[(F1x,0),(F1x+(BD-F1x)*0.33,4),(F1x+(BD-F1x)*0.72,9),(F1x+(BD-F1x)*0.93,13.5),(BD,UA-3)]
    P['side']=side
    G=lerp(P['A1'],P['F1'],0.5); H=(BD/2,UA-3.0); P['G']=G; P['H']=H
    u=along(G,H,1.0); u=(u[0]-G[0],u[1]-G[1])
    tx,ty=F1x,-A1y; tl=math.hypot(tx,ty); tx,ty=tx/tl,ty/tl
    P['G1']=(G[0]-tx*dart/2,G[1]-ty*dart/2)   # lato centro
    P['G2']=(G[0]+tx*dart/2,G[1]+ty*dart/2)   # lato fianco
    P['I']=(G[0]+u[0]*dl,G[1]+u[1]*dl)
    return P

def side_curve_pts(P,upto_y=None):
    """curva del fianco da F1 al bacino D (poi retta)"""
    return P['side']

# ---- utilita' geometriche comuni
def side_samples(P,n=14): return cr_sample(P['side'],n)
def x_at_y(P,y,n=40):
    """x del fianco (curva + tratto verticale) all'altezza y"""
    if y>=UA-3: return P['BD']
    S=cr_sample(P['side'],n)
    for a,b in zip(S,S[1:]):
        if a[1]<=y<=b[1]:
            t=(y-a[1])/(b[1]-a[1]) if b[1]!=a[1] else 0
            return a[0]+(b[0]-a[0])*t
    return S[-1][0]
def rot(p,c,a):
    ca,sa=math.cos(a),math.sin(a); x,y=p[0]-c[0],p[1]-c[1]
    return (c[0]+x*ca-y*sa,c[1]+x*sa+y*ca)
def ang(c,p): return math.atan2(p[1]-c[1],p[0]-c[0])
def shift(pts,ox,oy): return [(x+ox,y+oy) for x,y in pts]
def curve_line_inter(samples,p,q):
    """prima intersezione della poli-linea 'samples' con la retta pq"""
    for a,b in zip(samples,samples[1:]):
        da=(q[0]-p[0])*(a[1]-p[1])-(q[1]-p[1])*(a[0]-p[0]); db=(q[0]-p[0])*(b[1]-p[1])-(q[1]-p[1])*(b[0]-p[0])
        if da==0: return a
        if da*db<0:
            t=da/(da-db); return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    return None
def lab(f,name,p,ox,oy,size=30):
    """punto con scritta spostata di (ox,oy) cm e filo di richiamo"""
    f.pt('',p[0],p[1],0,0); f.text(p[0]+ox,p[1]+oy,name,size,BLU,'middle',0,10)
    f.line(p,(p[0]+ox*0.8,p[1]+oy+(0.9 if oy<0 else -0.9)),BLU,1.5)
