"""Geometria comune dei cartamodelli della gonna (aiuto per fig_t1..fig_t4). Coordinate in cm."""
import math
from figlib import *
AZ='#5BC5F2'      # azzurro delle sagome della prof
GR='#7A7F8A'      # grigio dei contorni sottili
UA=21.0

def cr_sample(pts,n=16,closed=False):
    """Campiona la stessa curva morbida (Catmull-Rom) che disegna figlib.curve."""
    P=list(pts)
    if len(P)<3: return P
    Q=([P[-1]]+P+[P[0],P[1]]) if closed else ([P[0]]+P+[P[-1]])
    out=[Q[1]]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        for k in range(1,n+1):
            t=k/n; u=1-t
            out.append((u**3*p1[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t**3*p2[0], u**3*p1[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t**3*p2[1]))
    return out

def rot(p,c,th):
    """ruota il punto p attorno a c di th radianti (positivo = orario sullo schermo, y in basso)"""
    dx,dy=p[0]-c[0],p[1]-c[1]; s,co=math.sin(th),math.cos(th)
    return (c[0]+co*dx-s*dy, c[1]+s*dx+co*dy)

def geo(kind,dart=None,ilen=None,bulge=0.0):
    """Punti del tracciato base. kind='dietro' (A a destra, specchiato come nel disegno della prof) o 'davanti' (A a sinistra)."""
    d=(kind=='dietro')
    BD=23.0 if d else 24.0; f1=19.5; a1=1.5 if d else 1.0
    if dart is None: dart=3.0 if d else 2.0
    if ilen is None: ilen=UA-9 if d else UA-11
    m=(lambda p:(BD-p[0],p[1])) if d else (lambda p:p)
    L=math.hypot(f1,a1)
    def waist(s): return (s*f1, a1*(1-s)-bulge*4*s*(1-s))
    sA=0.5-dart/2/L; sF=0.5+dart/2/L
    G=waist(0.5); gA=waist(sA); gF=waist(sF); H=(BD/2,18.0)
    vx,vy=H[0]-G[0],H[1]-G[1]; l=math.hypot(vx,vy); I=(G[0]+vx/l*ilen,G[1]+vy/l*ilen)
    off0=BD-f1
    # profilo del fianco F1->D: forma DEDOTTA dal disegno della prof (misurata a 3x sull'originale, scarto max 0,05 cm dietro / 0,1 cm davanti)
    ea,eb=(2.0,-0.2) if d else (2.15,-0.4)
    def sideoff(y):
        u=max(0.0,1-y/18.0); return off0*u**ea*(1+eb*u)/(1+eb)
    side=[(BD-sideoff(18.0*k/24),18.0*k/24) for k in range(25)]      # da F1 (y=0) a D (y=18)
    P=dict(kind=kind,BD=BD,m=m,dart=dart,ilen=ilen,f1=f1,a1=a1,waist=lambda s:m(waist(s)),sA=sA,sF=sF)
    P.update(A=m((0,0)),B=m((0,18)),C=m((0,58)),D=m((BD,18)),E=m((BD,58)),F=m((BD,0)),F1=m((f1,0)),A1=m((0,a1)),E1=m((BD-1,58)),
             G=m(G),H=m(H),I=m(I),side=[m(p) for p in side])
    if d: P.update(G1=m(gF),G2=m(gA))
    else: P.update(G1=m(gA),G2=m(gF))
    # vita da A1 a F1 (punti in ordine unmirrored s=0..1) con la ripresa: restituisce liste per i due tratti
    def seg(s0,s1,n=8): return [m(waist(s0+(s1-s0)*i/n)) for i in range(n+1)]
    P['waistA']=seg(0,sA)      # da A1 verso la ripresa (lato A)
    P['waistF']=seg(sF,1)      # dalla ripresa a F1 (lato F)
    P['waist_all']=seg(0,1,24)
    return P

def contorno(P,hem='E1'):
    """Contorno chiuso della sagoma (senza chiusura della ripresa): lista di punti, in senso orario sullo schermo."""
    d=P['kind']=='dietro'
    pts=[]
    if d:   # A1 (destra) -> sinistra: A1..G2 ; ripresa ; G1..F1 ; fianco ; fondo ; centro
        pts+=P['waistA']; pts+=[P['I']]; pts+=P['waistF']
        pts+=P['side'][1:]; pts+=[P[hem],P['C']]
    else:   # davanti: A1 (sinistra) -> destra
        pts+=P['waistA']; pts+=[P['I']]; pts+=P['waistF']
        pts+=P['side'][1:]; pts+=[P[hem],P['C']]
    return pts

# ---- scritte ruotate (figlib non ruota): si aggiungono dopo build() ----
class Rot:
    def __init__(s): s.items=[]
    def add(s,f,x,y,t,size=30,c='#fff',angle=-90):
        s.items.append((len(f.steps)-1,x,y,t,size,c,angle))
    def build(s,f):
        steps,fr,say=f.build()
        x0,y0,x1,y1=f._bbox(); S=f.S; ox=f.W/2-(x0+x1)/2*S; oy=f.H/2-(y0+y1)/2*S+10
        for i,x,y,t,size,c,a in s.items:
            steps[i]['svg']+=f'<text transform="translate({ox+x*S:.1f},{oy+y*S:.1f}) rotate({a})" font-family="FigB" font-size="{size}" fill="{c}" text-anchor="middle" dy="0.35em">{t}</text>'
        return steps,fr,say
