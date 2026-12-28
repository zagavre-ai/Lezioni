import numpy as np, subprocess, json
from PIL import Image
IMG='/home/user/work/voci05/scambio/moda-economia-III-IV-lez05/img/'
SC={'COP':(15.018,'IMG_COPERTINA.png',(1064,134,752,812)),'A1':(210.798,'IMG_A1_livelli.png',None),'A2':(484.819,'IMG_A2_assortimento.png',None),'A3':(857.021,'IMG_A3_stili.png',None),'A4':(1342.537,'IMG_A4_collezione.png',None),'A5':(1667.327,'IMG_A5_ciclo.png',None),'A6':(2238.569,'IMG_A6_marchio.png',None),'A7':(2585.115,'IMG_A7_equity.png',None),'A8':(2845.708,'IMG_A8_cobranding.png',None)}
def bb(a,thr=200):
    m=(a.min(axis=2)<thr); ys,xs=np.where(m); return xs.min(),xs.max(),ys.min(),ys.max()
def frame(v,t,crop):
    x,y,w,h=crop
    d=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v','1','-vf',f'crop={w}:{h}:{x}:{y}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(d,np.uint8).reshape(h,w,3).astype(int)
res={}
for n,(s,f,crop) in SC.items():
    crop=crop or (64,154,872,852)
    o=np.array(Image.open(IMG+f).convert('RGB')).astype(int)
    x0,x1,y0,y1=bb(o); ro=(x1-x0)/(y1-y0)
    r=[]
    for v in ('/home/user/work/v05.mp4','/home/user/work/f05/v2.mp4'):
        a=frame(v,(s+10 if n=='COP' else s+25),crop); x0,x1,y0,y1=bb(a); r.append((x1-x0)/(y1-y0))
    res[n]=(ro,r[0],r[1])
    print(n,'orig L/A %.3f | prima %.3f (%+.1f%%) | dopo %.3f (%+.1f%%)'%(ro,r[0],(r[0]/ro-1)*100,r[1],(r[1]/ro-1)*100))
json.dump(res,open('/home/user/work/f05/misure.json','w'))
