import sys, numpy as np, potrace
from PIL import Image, ImageFilter
def layers(im):
    a=np.asarray(im.convert('RGB')).astype(int); R,G,B=a[...,0],a[...,1],a[...,2]
    mx=a.max(2); mn=a.min(2); sat=mx-mn
    L={}
    L['blu']=(B>200)&(R<150)&(G>120)&(G<225)&(sat>90)
    L['azz']=(B>200)&(R>120)&(R<200)&(G>180)&(sat>40)&~L['blu']
    L['rosa']=(R>200)&(G<170)&(B>120)&(sat>60)
    L['rosachiaro']=(R>230)&(G>190)&(G<225)&(B>200)&(sat>20)&(sat<60)
    L['verde']=(G>170)&(R<200)&(B<200)&(G-R>25)&(G-B>15)
    L['grigio']=(sat<12)&(mx>150)&(mx<225)
    L['linee']=(mx<110)&(sat<80)
    L['fili']=(R>180)&(G<140)&(B<140)
    return L
COL={'blu':'#6FC9F6','azz':'#A9DCF7','rosa':'#F29CC4','rosachiaro':'#F8CFE2','verde':'#A8D5A8','grigio':'#C9CED6','linee':'#0B1530','fili':'#D9534F'}
def trace(mask,scale,minarea):
    bm=potrace.Bitmap(~mask); pl=bm.trace(turdsize=minarea,alphamax=1.0,opticurve=True,opttolerance=0.3)
    d=''
    for c in pl:
        s=c.start_point; d+='M%.2f,%.2f'%(s.x/scale,s.y/scale)
        for seg in c.segments:
            if seg.is_corner: d+='L%.2f,%.2f L%.2f,%.2f'%(seg.c.x/scale,seg.c.y/scale,seg.end_point.x/scale,seg.end_point.y/scale)
            else: d+='C%.2f,%.2f %.2f,%.2f %.2f,%.2f'%(seg.c1.x/scale,seg.c1.y/scale,seg.c2.x/scale,seg.c2.y/scale,seg.end_point.x/scale,seg.end_point.y/scale)
        d+='Z'
    return d
def vec(fn,out,S=4):
    im=Image.open(fn).convert('RGB'); w,h=im.size
    big=im.resize((w*S,h*S),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    L=layers(big); svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="100%%" height="100%%" fill="#fff"/>'%(w,h,w,h)]
    for k in ['grigio','verde','rosachiaro','azz','rosa','blu','fili','linee']:
        m=L[k]
        if m.sum()<50: continue
        d=trace(m,S,(30 if k=='linee' else 60)*S//2)
        svg.append('<path fill="%s" fill-rule="evenodd" d="%s"/>'%(COL[k],d))
    svg.append('</svg>'); open(out,'w').write(''.join(svg))
if __name__=='__main__': vec(sys.argv[1],sys.argv[2])
