import os, subprocess, json, math, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,30
NAVY=(11,21,48); BLUE=(32,96,175); YEL=(255,230,0)
FD='/root/.fonts/'
def F(name,size): return ImageFont.truetype(FD+{'bri':'BricolageGrotesque-ExtraBold.ttf','reg':'Figtree-Regular.ttf','med':'Figtree-Medium.ttf','semi':'Figtree-SemiBold.ttf','bold':'Figtree-Bold.ttf','xb':'Figtree-ExtraBold.ttf'}[name],size)
WD='/tmp/w/work/'
LOGO=Image.open(WD+'logo.png').convert('RGBA')
def logo(h):
    w=int(LOGO.width*h/LOGO.height); return LOGO.resize((w,h),Image.LANCZOS)
def text_w(d,t,f): return d.textlength(t,font=f)
def wrap(d,t,f,maxw):
    out=[];cur=''
    for w in t.split(' '):
        c=(cur+' '+w).strip()
        if text_w(d,c,f)<=maxw or not cur: cur=c
        else: out.append(cur);cur=w
    if cur: out.append(cur)
    return out
def spaced(d,xy,t,f,fill,sp=3):
    x,y=xy
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+sp
    return x
def shadow(im,box,r=22,blur=22,off=(0,10),alpha=70):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box; d.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),r,fill=(70,80,100,alpha))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); im.alpha_composite(sh)
def new(bg='white'):
    return Image.new('RGBA',(W,H),(255,255,255,255) if bg=='white' else (0,0,0,0))
def base_white(label,title=None,page=None,materia='PSICOLOGIA',title_lines=None,tsize=84):
    im=new(); d=ImageDraw.Draw(im)
    im.alpha_composite(logo(54),(80,52))
    d.line((80,124,1840,124),fill=(226,232,240),width=2)
    d.line((80,981,1840,981),fill=(226,232,240),width=2)
    spaced(d,(80,1000),materia,F('bold',24),BLUE,4)
    if page: 
        t='Pagina %d'%page; f=F('bold',24); w=sum(d.textlength(c,font=f)+4 for c in t); spaced(d,(1840-w,1000),t,f,BLUE,4)
    if label: spaced(d,(80,146),label.upper(),F('bold',26),BLUE,4)
    y=200
    if title:
        for sz in range(tsize,43,-2):
            f=F('bri',sz); lines=wrap(d,title,f,1290)
            if len(lines)==1: break
        tsize=sz
        for l in lines: d.text((80,y),l,font=f,fill=BLUE); y+=int(tsize*1.08)
        d.rounded_rectangle((80,y+20,165,y+26),3,fill=BLUE); y+=50
    return im,y
def cam_frame(name='Giorgio Mazzotti',role='PROF. DI PSICOLOGIA'):
    """sfondo del riquadro 4:3 (412x309 a x=1428,y=148) con ombra grigia e fascia gialla"""
    im=new('t'); box=(1428,148,1840,457)
    shadow(im,box,22,24,(0,12),90)
    d=ImageDraw.Draw(im); d.rounded_rectangle(box,22,fill=(235,238,244,255))
    band=Image.new('RGBA',(420,118),(0,0,0,0)); bd=ImageDraw.Draw(band)
    bd.rectangle((4,4,415,100),fill=YEL); bd.text((24,16),name,font=F('bri',38),fill=NAVY); bd.text((24,66),role,font=F('bold',23),fill=NAVY)
    band=band.rotate(1.6,resample=Image.BICUBIC,expand=True)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.paste(band.split()[3].point(lambda a:int(a*0.35)),(1428,452)); sh=sh.filter(ImageFilter.GaussianBlur(10)); 
    sh2=Image.new('RGBA',im.size,(70,80,100,0)); sh2.putalpha(sh.split()[0] if False else Image.new('L',im.size,0)); 
    shl=Image.new('RGBA',im.size,(0,0,0,0)); shl.paste(Image.new('RGBA',band.size,(70,80,100,90)),(1428,462),band.split()[3]); shl=shl.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(shl)
    im.alpha_composite(band,(1428,452)); return im
def chips(im,title,items,y0=596):
    """Parole chiave (max 5) nella colonna destra"""
    d=ImageDraw.Draw(im); spaced(d,(1428,y0),title.upper(),F('bold',24),BLUE,4); y=y0+46
    for t in items[:5]:
        f=F('semi',28); lines=wrap(d,t,f,350); h=len(lines)*36+20
        d.rounded_rectangle((1428,y,1840,y+h),14,fill=(240,245,252),outline=(190,208,232),width=2)
        for i,l in enumerate(lines): d.text((1448,y+10+i*36),l,font=f,fill=NAVY)
        y+=h+10
    return y
# ---- card di testo (frase intera)
def card_h(d,text,fs=40,w=1305,lh=1.5):
    f=F('reg',fs); lines=wrap(d,text,f,w-2*34-20); return int(len(lines)*fs*lh)+44
def draw_card(im,x,y,text,state,fs=40,w=1305,lh=1.5,lead_bold=True):
    """state: 'dim' | 'lit' ; lead-in (fino ai due punti) in grassetto"""
    d=ImageDraw.Draw(im); f=F('reg',fs); fb=F('bold',fs)
    lead,rest=(text.split(':',1)+[''])[:2] if (lead_bold and ':' in text[:70]) else ('',text)
    lead=(lead+':') if lead else ''
    words=[(w_,fb) for w_ in lead.split(' ') if w_]+[(w_,f) for w_ in rest.split(' ') if w_]
    maxw=w-2*34-20; lines=[];cur=[];cw=0;sp=d.textlength(' ',font=f)
    for wd,ff in words:
        ww=d.textlength(wd,font=ff)
        if cur and cw+sp+ww>maxw: lines.append(cur);cur=[(wd,ff,ww)];cw=ww
        else: cur.append((wd,ff,ww)); cw+= (sp if len(cur)>1 else 0)+ww
    if cur: lines.append(cur)
    h=int(len(lines)*fs*lh)+44
    lit=state=='lit'
    if lit: shadow(im,(x,y,x+w,y+h),18,16,(0,6),60)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+w,y+h),18,fill=(255,255,255,255) if lit else (248,250,253,255),outline=YEL if lit else (222,229,240),width=7 if lit else 2)
    if lit: d.ellipse((x+22,y+h//2-11,x+44,y+h//2+11),fill=YEL,outline=(200,170,0),width=2)
    tc=NAVY if lit else (120,130,150)
    for i,l in enumerate(lines):
        cx=x+34+20; cy=y+22+int(i*fs*lh)
        for wd,ff,ww in l:
            d.text((cx,cy),wd,font=ff,fill=tc if not (not lit and ff is fb) else (100,112,135)); cx+=ww+sp
    return h
# ---- fondo blu scuro animato (immagine grande da far scorrere)
def dark_bg():
    p=WD+'png/darkbg.png'
    if os.path.exists(p): return p
    import random; random.seed(7)
    im=Image.new('RGB',(2400,1400),(11,21,48)); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for c,(x,y,r,col) in enumerate([(500,400,520,(32,96,175,120)),(1800,300,420,(60,120,210,90)),(1300,1000,600,(32,96,175,100)),(300,1100,380,(255,230,0,28)),(2100,1100,300,(80,140,230,70))]):
        d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    ov=ov.filter(ImageFilter.GaussianBlur(160)); im=im.convert('RGBA'); im.alpha_composite(ov); im.convert('RGB').save(p); return p
# ---- scena: composizione ffmpeg
_n=[0]
def crop_ov(png):
    """png RGBA a tutto schermo -> (file ritagliato, x, y)"""
    im=Image.open(png) if isinstance(png,str) else png
    bb=im.split()[3].getbbox()
    if not bb: return None
    c=im.crop(bb); h=hashlib.md5(c.tobytes()).hexdigest()[:12]; p=WD+'png/o_%s.png'%h
    if not os.path.exists(p): c.save(p)
    return p,bb[0]&~1,bb[1]&~1,c.size
def scene(out,dur,bg='white',ov=(),audio=(),cam=None,fade_in=0.35,fade_out=0.35,fcolor=None,pan=True):
    """ov: [(RGBA Image o path, t_in, t_out|None, fade)] ; audio: [(wav, t, vol, fadems)] ; cam: (file video 412x309, ...)"""
    inp=[];fc=[];n=0
    if bg=='white': inp+=['-f','lavfi','-t','%.3f'%dur,'-i','color=c=white:s=%dx%d:r=%d'%(W,H,FPS)]; cur='[0:v]'
    else:
        inp+=['-loop','1','-framerate',str(FPS),'-t','%.3f'%dur,'-i',dark_bg()]
        fc.append("[0:v]crop=1920:1080:x='240+200*sin(t/9)':y='160+120*cos(t/11)'[b0]"); cur='[b0]'
    n=1; ovc=0
    for k,(img,t0,t1,fd) in enumerate(ov):
        c=crop_ov(img)
        if not c: continue
        p,x,y,sz=c
        inp+=['-loop','1','-framerate',str(FPS),'-t','%.3f'%(dur),'-i',p]
        lab='[o%d]'%k
        if fd>0: fc.append('[%d:v]format=rgba,fade=t=in:st=%.3f:d=%.3f:alpha=1%s'%(n,t0,fd,lab))
        else: fc.append('[%d:v]format=rgba%s'%(n,lab))
        en="gte(t,%.3f)"%t0 if t1 is None else "between(t,%.3f,%.3f)"%(t0,t1)
        fc.append("%s%soverlay=x=%d:y=%d:enable='%s':format=auto:eof_action=pass[v%d]"%(cur,lab,x,y,en,k)); cur='[v%d]'%k; n+=1
    if cam:
        inp+=['-i',cam]; fc.append("%s[%d:v]overlay=x=1428:y=148:shortest=0:eof_action=pass[vc]"%(cur,n)); cur='[vc]'; camidx=n; n+=1
    col=fcolor or ('white' if bg=='white' else '0x0B1530')
    fl=[]
    if fade_in>0: fl.append('fade=t=in:st=0:d=%.3f:color=%s'%(fade_in,col))
    if fade_out>0: fl.append('fade=t=out:st=%.3f:d=%.3f:color=%s'%(dur-fade_out,fade_out,col))
    fc.append('%s%s[vout]'%(cur,','.join(fl) if fl else 'null'))
    ai=[];ac=[]
    if cam:
        ac.append('[%d:a]aformat=sample_rates=48000:channel_layouts=stereo[acam]'%camidx); ai.append('[acam]')
    for k,(wav,t,vol,fm) in enumerate(audio):
        inp+=['-i',wav]; i=n; n+=1
        f='[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=%.3f'%(i,vol)
        if fm: f+=',afade=t=in:d=%.3f'%(fm/1000.)
        if fm: 
            d_=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout.strip() or 0)
            f+=',afade=t=out:st=%.3f:d=%.3f'%(max(0,d_-fm/1000.),fm/1000.)
        f+=',adelay=%d|%d'%(int(t*1000),int(t*1000))
        ac.append(f+'[a%d]'%k); ai.append('[a%d]'%k)
    if ai:
        fc+=ac; fc.append('%samix=inputs=%d:normalize=0:duration=longest,apad,atrim=0:%.3f[aout]'%(''.join(ai),len(ai),dur))
    else:
        inp+=['-f','lavfi','-t','%.3f'%dur,'-i','anullsrc=r=48000:cl=stereo']; fc.append('[%d:a]anull[aout]'%n)
    cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t','%.3f'%dur,
         '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r',str(FPS),'-g','60','-c:a','pcm_s16le','-ar','48000',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit('ffmpeg fallito '+out)
    return out
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
