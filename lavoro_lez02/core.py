# -*- coding: utf-8 -*-
import json, subprocess, os, glob, hashlib
from playwright.sync_api import sync_playwright
EXE=glob.glob('/opt/pw-browsers/chromium-1243/*/chrome')[0]
FPS=30
def fa(t): return round(t*FPS)/FPS
class Browser:
    def __enter__(self):
        self.p=sync_playwright().start(); self.b=self.p.chromium.launch(executable_path=EXE,args=['--no-sandbox'])
        self.pg=self.b.new_page(viewport={'width':1920,'height':1080}); return self
    def __exit__(self,*a): self.b.close(); self.p.stop()
    def load(self,html): self.pg.goto('file://'+os.path.abspath(html)); self.pg.wait_for_timeout(300)
    def shot(self,path): self.pg.screenshot(path=path)
def frame_times(events,dur,pre=0.1,post=0.7):
    """istanti da rendere a 30 fps: finestre attorno agli eventi; il resto è tenuto fermo"""
    pts=set([0.0])
    for e in events:
        a=max(0,e-pre); b=min(dur,e+post); k=int(a*FPS)
        while k/FPS<=b: pts.add(k/FPS); k+=1
    pts.add(max(0,dur-1/FPS)); return sorted(pts)
def scrivi_concat(frames,dur,lista):
    """frames: [(t,png)] ordinati; durata di ogni png = fino al successivo; ultimo fino a dur"""
    with open(lista,'w') as f:
        for i,(t,p) in enumerate(frames):
            nxt=frames[i+1][0] if i+1<len(frames) else dur
            d=max(1/FPS,round((nxt-t)*FPS)/FPS)
            f.write(f"file '{os.path.abspath(p)}'\nduration {d:.5f}\n")
        f.write(f"file '{os.path.abspath(frames[-1][1])}'\n")
