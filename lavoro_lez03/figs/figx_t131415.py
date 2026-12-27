"""Helper locale per fig_t13/14/15: testo ruotato e archi campionati (si appoggia a figlib, non lo modifica)."""
import math
from figlib import *
BLUE_FILL='#5BC5F2'
def arcpts(cx,cy,r,a0,a1,n=None):
    n=n or max(12,int(abs(a1-a0)))
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
class XFig(Fig):
    def __init__(s,t=''):
        Fig.__init__(s,t); s.rt=[]
    def vdim(s,x,ya,yb,label,side=-1,c=GRN):
        s.line((x,ya),(x,yb),c,2)
        for y in (ya,yb): s.line((x-0.8,y),(x+0.8,y),c,2)
        s.text(x+side*1.2,(ya+yb)/2,label,30,c,'end' if side<0 else 'start',0,10)
    def hdim(s,xa,xb,y,label,side=1,c=GRN,gap=1.2,after=False):
        s.line((xa,y),(xb,y),c,2)
        for x in (xa,xb): s.line((x,y-0.8),(x,y+0.8),c,2)
        if after: s.text(max(xa,xb)+1.2 if xb>xa else min(xa,xb)-1.2,y,label,30,c,'start' if xb>xa else 'end',0,10)
        else: s.text((xa+xb)/2,y+side*gap,label,30,c,'middle',0,10 if side>0 else -4)
    def rtext(s,x,y,t,ang=0,size=30,c='#FFFFFF'):
        s.rt.append((len(s.steps)-1,x,y,t,ang,size,c))
    def build(s):
        steps,fr,say=Fig.build(s)
        x0,y0,x1,y1=s._bbox(); S=s.S
        ox=s.W/2-(x0+x1)/2*S; oy=s.H/2-(y0+y1)/2*S+10
        for (i,x,y,t,ang,size,c) in s.rt:
            px=ox+x*S; py=oy+y*S
            steps[i]['svg']+=f'<text transform="translate({px:.1f},{py:.1f}) rotate({ang})" font-family="FigB" font-size="{size}" fill="{c}" text-anchor="middle" dominant-baseline="central">{t}</text>'
        return steps,fr,say

def crpts(pts,n=14,closed=False):
    """punti campionati sulla stessa curva morbida di figlib (Catmull-Rom uniforme)"""
    P=list(pts); Q=[P[-1]]+P+[P[0],P[1]] if closed else [P[0]]+P+[P[-1]]
    out=[Q[1]]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        for k in range(1,n+1):
            t=k/n; u=1-t
            out.append((u**3*p1[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t**3*p2[0],u**3*p1[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t**3*p2[1]))
    return out
