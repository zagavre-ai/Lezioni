# Coda del video lez12 Parte 1: intro Compiti + compiti del docente (card gialle) + riga di chiusura.
# uso: python3 -I coda.py tempi.json out_video.mp4     (tempi in secondi dall'inizio della coda)
import sys,json,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
K='/home/user/Lezioni/kit/caratteri/'
W,H=1920,1080
T=json.load(open(sys.argv[1]));OUT=sys.argv[2]
COMP=json.load(open(T['compiti_json']))
def F(n,s):return ImageFont.truetype(K+n,s)
ref=Image.open(T['ref_frame']).convert('RGB')
# logo bianco ricavato dal fotogramma della scheda (canale rosso su fondo blu)
lg=np.asarray(ref.crop((70,40,270,112))).astype(np.float32)
al=np.clip((lg[:,:,0]-14)/200,0,1)
LOGO=np.zeros((72,200,4),np.float32);LOGO[:,:,:3]=255;LOGO[:,:,3]=al*255
LOGO=Image.fromarray(LOGO.astype(np.uint8),'RGBA')
Y=(255,230,0)
def lab(d,x,y,t,size=26,fill=Y,sp=6):
    f=F('Figtree-ExtraBold.ttf',size)
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill);x+=d.textlength(ch,font=f)+sp
def wrap(d,t,f,w):
    out=[];cur=''
    for p in t.split(' '):
        c=(cur+' '+p).strip()
        if d.textlength(c,font=f)<=w:cur=c
        else:out.append(cur);cur=p
    out.append(cur);return out
def base():
    im=Image.new('RGBA',(W,H),(0,0,0,0));im.alpha_composite(LOGO,(80,40));return im
def header(im,title='Gli esercizi da svolgere'):
    d=ImageDraw.Draw(im);lab(d,80,152,'DOPO LA LEZIONE')
    d.text((80,196),title,font=F('BricolageGrotesque-ExtraBold.ttf',68),fill=(255,255,255))
    d.rectangle((80,284,170,290),fill=Y)
def card(im,y,n,text,active,size=40,x0=80,x1=1840,pad=26):
    d=ImageDraw.Draw(im,'RGBA');f=F('Figtree-Regular.ttf',size)
    lines=wrap(d,text,f,x1-x0-170);lh=int(size*1.5);h=len(lines)*lh+2*pad
    lay=Image.new('RGBA',(W,H),(0,0,0,0));dl=ImageDraw.Draw(lay)
    a=255 if active else 160
    dl.rounded_rectangle((x0,y,x1,y+h),radius=18,fill=(255,255,255,40 if active else 18),outline=(255,230,0,255) if active else (255,255,255,70),width=5 if active else 2)
    cx,cy=x0+56,y+pad+lh//2
    dl.ellipse((cx-22,cy-22,cx+22,cy+22),fill=(255,230,0,255) if active else (255,255,255,90))
    nf=F('Figtree-ExtraBold.ttf',26);dl.text((cx,cy),str(n),font=nf,fill=(11,21,48,255) if active else (255,255,255,230),anchor='mm')
    for i,l in enumerate(lines):dl.text((x0+110,y+pad+i*lh),l,font=f,fill=(255,255,255,a))
    im.alpha_composite(lay);return y+h
def slide(active,pair):
    im=base();header(im);y=330
    for n in pair:
        y=card(im,y,n,COMP[n-1],n==active)+26
    return im
def intro():
    im=base();d=ImageDraw.Draw(im);lab(d,80,520,'DOPO LA LEZIONE')
    d.text((80,560),'Compiti',font=F('BricolageGrotesque-ExtraBold.ttf',92),fill=(255,255,255))
    d.text((80,690),'Esercizi da svolgere',font=F('Figtree-SemiBold.ttf',40),fill=(255,255,255))
    d.text((80,750),'Li trovi qui sotto, sulla pagina. Svolgili con calma dopo il video.',font=F('Figtree-Regular.ttf',34),fill=(255,255,255,235));return im
def closing():
    im=base();header(im);d=ImageDraw.Draw(im)
    lay=Image.new('RGBA',(W,H),(0,0,0,0));dl=ImageDraw.Draw(lay)
    f=F('Figtree-SemiBold.ttf',52);lines=wrap(dl,T['chiusura_testo'],f,1500);lh=80;h=len(lines)*lh+70
    y=420;dl.rounded_rectangle((80,y,1840,y+h),radius=22,fill=(255,255,255,40),outline=(255,230,0,255),width=6)
    dl.ellipse((120,y+44,150,y+74),fill=(255,230,0,255))
    for i,l in enumerate(lines):dl.text((190,y+35+i*lh),l,font=f,fill=(255,255,255,255))
    im.alpha_composite(lay);return im
def pm(im):
    a=np.asarray(im).astype(np.float32)/255;a[:,:,:3]*=a[:,:,3:4];return a
ST={'intro':pm(intro()),'A1':pm(slide(1,(1,2))),'A2':pm(slide(2,(1,2))),'B3':pm(slide(3,(3,4))),'B4':pm(slide(4,(3,4))),'CL':pm(closing())}
# sequenza: (stato, inizio) ; transizione di dur d prima dell'inizio
SEQ=[('intro',0.0,0.0)]+[tuple(x) for x in T['seq']]   # (stato, t_inizio_transizione, durata)
TOT=T['totale']
sig=np.asarray(Image.open(T['sigla_frame']).convert('RGB')).astype(np.float32)
SG=T['sigla_dissolve']
yy,xx=np.mgrid[0:270,0:480].astype(np.float32);xx*=4;yy*=4
BL=[(300,200,520,1.0,0.07,0.9),(1500,160,640,0.8,0.05,2.1),(1000,760,700,0.9,0.06,4.0),(1750,800,500,0.5,0.045,5.5),(500,900,600,0.4,0.05,1.3)]
lo=np.array([5,18,47],np.float32);hi=np.array([10,56,128],np.float32)
def bg(t):
    s=np.zeros((270,480),np.float32)
    for cx,cy,r,a,sp,ph in BL:
        x=cx+260*np.sin(t*sp*2+ph);y=cy+120*np.cos(t*sp*1.6+ph*1.7)
        s+=a*np.exp(-(((xx-x)**2+(yy-y)**2)/(2*r*r)))
    s=np.clip(s,0,1)
    im=lo+(hi-lo)*s[:,:,None]
    return np.asarray(Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR)).astype(np.float32)
def ov(t):
    cur=SEQ[0][0];prev=None;w=1.0
    for i,(s,t0,d) in enumerate(SEQ):
        if t>=t0:
            if t<t0+d and i>0:prev=SEQ[i-1][0];cur=s;w=(t-t0)/d
            else:cur=s;prev=None;w=1
    if prev is None:return ST[cur]
    return ST[prev]*(1-w)+ST[cur]*w
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60','-threads','2','-r','30',OUT],stdin=subprocess.PIPE)
n=int(round(TOT*30))
for i in range(n):
    t=i/30;b=bg(t);o=ov(t)
    fr=b*(1-o[:,:,3:4])+o[:,:,:3]*255
    if t<SG:
        w=t/SG;fr=sig*(1-w)+fr*w
    enc.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
enc.stdin.close();enc.wait();print('frames',n)
