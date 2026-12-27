#!/usr/bin/env python3
"""uso: confronta.py capoN   (dalla cartella scratchpad)
Rende out/capoN.svg a 4x dei pixel nativi del PDF e lo sovrappone a orig/capoN_4x.png.
Scrive cmp/capoN_render.png e cmp/capoN_overlay.png (originale in rosso, SVG in ciano: dove coincidono resta nero/grigio)."""
import sys,subprocess,os
from PIL import Image, ImageChops
n=sys.argv[1]; os.makedirs('cmp',exist_ok=True)
o=Image.open('orig/%s_4x.png'%n).convert('L'); Hn=o.height/4
scale=4*Hn/1080
env=dict(os.environ,NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip())
subprocess.check_call(['node','t/render.js','out/%s.svg'%n,'cmp/%s_render.png'%n,str(scale)],env=env)
r=Image.open('cmp/%s_render.png'%n).convert('L').resize(o.size)
Image.merge('RGB',(r,o,o)).save('cmp/%s_overlay.png'%n)   # rosso = solo SVG chiaro?  (canale R=svg, G/B=originale)
print(n,o.size)
