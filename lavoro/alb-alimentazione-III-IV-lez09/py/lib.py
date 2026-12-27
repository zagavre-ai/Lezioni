# -*- coding: utf-8 -*-
import os, sys, json, subprocess, re, math, html, threading
import numpy as np
from PIL import Image
W,H,FPS=1920,1080,30
LAV='/tmp/claude-0/s/518906046507/scratchpad/lav'
KIT='/tmp/claude-0/s/518906046507/scratchpad/w/kit'
BLU='#2060AF'; NOTTE='#0B1530'; GIALLO='#FFE600'
MATERIA="Scienza e cultura dell’alimentazione"
DOCENTE="Prof.ssa Piera Caputi"
CSS_FONT="""@font-face{font-family:Fig;src:local("Figtree Regular")}
@font-face{font-family:FigM;src:local("Figtree Medium")}
@font-face{font-family:FigS;src:local("Figtree SemiBold")}
@font-face{font-family:FigB;src:local("Figtree Bold")}
@font-face{font-family:Bri;src:local("Bricolage Grotesque ExtraBold")}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;color:#0B1530;font-family:Fig}
*{box-sizing:border-box}
"""
class Shot:
    def __init__(self):
        from playwright.sync_api import sync_playwright
        self.p=sync_playwright().start()
        self.b=self.p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        self.pg=self.b.new_page(viewport={'width':W,'height':H}); self.css=''
    def png(self,body,out,css='',transparent=False,bg='#fff'):
        doc=f"<html><head><meta charset=utf-8><style>{CSS_FONT}body{{background:{'transparent' if transparent else bg}}}{self.css}{css}</style></head><body>{body}</body></html>"
        self.pg.set_content(doc); self.pg.evaluate("document.fonts.ready")
        self.pg.wait_for_timeout(60)
        self.pg.screenshot(path=out,omit_background=transparent)
        try: open(out[:-4]+'.txt','w').write(self.pg.evaluate('document.body.innerText'))
        except Exception: pass
    def measure(self,body,css='',js="document.body.scrollHeight"):
        doc=f"<html><head><meta charset=utf-8><style>{CSS_FONT}{css}</style></head><body>{body}</body></html>"
        self.pg.set_content(doc); self.pg.evaluate("document.fonts.ready"); return self.pg.evaluate(js)
    def close(self):
        self.b.close(); self.p.stop()
def esc(s): return html.escape(s)
def load(p):
    return np.asarray(Image.open(p).convert('RGB'))
def sh(c,**k): return subprocess.run(c,capture_output=True,text=True,**k)
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout or 0)

class Comp:
    """Sequenza di stati (immagini 1920x1080) con dissolvenze; scrive fotogrammi grezzi su un processo ffmpeg."""
    def __init__(self,states,total,xf=0.25,fade_in=0.35,fade_out=0.35,color=(11,21,48),zoom=None):
        self.st=states  # [(t_inizio, array)]
        self.total=total; self.xf=xf; self.fi=fade_in; self.fo=fade_out; self.col=np.array(color,np.float32)
    def frames(self):
        n=int(round(self.total*FPS)); idx=0; st=self.st
        cache_key=None; cache=None
        for i in range(n):
            t=i/FPS
            while idx+1<len(st) and st[idx+1][0]<=t+1e-9: idx+=1
            a=st[idx][1]
            if idx>0 and t-st[idx][0]<self.xf:
                al=(t-st[idx][0])/self.xf; al=al*al*(3-2*al)
                key=('x',idx,i)
                f=(st[idx-1][1].astype(np.float32)*(1-al)+a.astype(np.float32)*al)
            else:
                key=('s',idx); f=None
            g=1.0
            if self.fi>0 and t<self.fi: g=min(g,t/self.fi)
            if self.fo>0 and t>self.total-self.fo: g=min(g,max(0,(self.total-t)/self.fo))
            if f is None and g>=1.0:
                if cache_key!=key: cache=np.ascontiguousarray(a); cache_key=key
                yield cache
            else:
                base=a.astype(np.float32) if f is None else f
                if g<1.0: base=base*g+self.col*(1-g)
                yield np.clip(base,0,255).astype(np.uint8)
def enc_args(out,crf=19):
    return ['-c:v','libx264','-preset','veryfast','-crf',str(crf),'-maxrate','16M','-bufsize','32M','-pix_fmt','yuv420p','-r','30','-g','60','-keyint_min','60','-sc_threshold','0','-an','-movflags','+faststart',out]
def run_piece(comp,out,extra_in=(),filter_complex=None,maps=None,audio_args=None,aout=None,log=None):
    """comp -> input 0 (rawvideo). Altri input/filtri opzionali. Video: out (mp4 senza audio). Audio: aout (wav) se dato."""
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-']
    cmd+=list(extra_in)
    if filter_complex: cmd+=['-filter_complex',filter_complex]
    cmd+=['-map',maps[0] if maps else '0:v']
    cmd+=enc_args(out)
    if aout:
        cmd+=['-map',maps[1],'-c:a','pcm_s16le','-ar','48000','-ac','2',aout]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=open(log or os.devnull,'w'))
    try:
        for f in comp.frames(): p.stdin.write(f.tobytes())
    finally:
        p.stdin.close(); r=p.wait()
    if r!=0: raise RuntimeError('ffmpeg fallito '+out)
def lufs(f):
    r=sh(['ffmpeg','-v','info','-i',f,'-af','ebur128=peak=true','-f','null','-']).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); p=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)
    return (float(m[-1]) if m else None),(float(p[-1]) if p else None)
