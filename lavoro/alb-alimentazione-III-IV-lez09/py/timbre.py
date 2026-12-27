# -*- coding: utf-8 -*-
import sys,re,subprocess,json
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
def rms(f,hp,ss=None,t=None):
    c=['ffmpeg','-hide_banner','-nostats']+(['-ss',str(ss),'-t',str(t)] if ss is not None else [])+['-i',f,'-vn','-af',f'highpass=f={hp},astats=metadata=0:reset=0','-f','null','-']
    r=sh(c).stderr; m=re.findall(r'Overall\s*\n(?:.*\n)*?.*RMS level dB: (-?[\d.]+)',r)
    m2=re.findall(r'RMS level dB: (-?[\d.]+)',r)
    return float(m2[-1]) if m2 else None
def ratio(f,**k):
    a=rms(f,4000,**k); b=rms(f,100,**k); return (a-b) if a is not None and b is not None else None,a,b
if __name__=='__main__':
    # sorgente: tutta la lezione (parlato della prof)  |  uscita: file indicato
    src=f'{LAV}/../mat/video.mp4'
    print('originale',ratio(src))
    for f in sys.argv[1:]: print(f,ratio(f))
