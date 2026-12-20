# -*- coding: utf-8 -*-
import os,sys,json,subprocess,re,hashlib,wave
from PIL import ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
W='/home/user/w'; B=W+'/b'; KIT='/home/user/Lezioni/kit'
OUT=W+'/o'; os.makedirs(OUT,exist_ok=True)
VOX=W+'/vox'; os.makedirs(VOX,exist_ok=True)
FPS=30
def sh(c,check=True,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if check and r.returncode: raise RuntimeError(' '.join(map(str,c))[:300]+'\n'+r.stderr[-1500:])
    return r
def ff(args,check=True): return sh(['ffmpeg','-v','error','-y']+args,check)
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def fr(t): return int(round(t*FPS))
_font=ImageFont.truetype('/root/.fonts/Figtree-Regular.ttf',40)
def nlines(text,width=1220):
    words=text.replace('\n',' ').split(); n=1; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if _font.getlength(t)>width: n+=1; cur=w
        else: cur=t
    return n
def card_h(text): return nlines(text)*51+48
def pack(cards,avail=606):
    out=[];cur=[];h=0
    for c in cards:
        ch=card_h(c[0])
        if cur and (len(cur)>=3 or h+ch>avail): out.append(cur);cur=[];h=0
        cur.append(c);h+=ch
    if cur: out.append(cur)
    return out
