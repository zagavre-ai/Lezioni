"""Foglio dei fotogrammi delle sole scene delle mappe. uso: python3 foglio_mappe.py VIDEO timeline.json USCITA.jpg"""
import json,subprocess,sys,io
from PIL import Image,ImageDraw,ImageFont
V,T,O=sys.argv[1:];P=[]
for n,t,l in json.load(open(T)):
    if n.startswith('MAP') or n in('spiegmap','mapfin'): P+=[(n,t+l*k) for k in(.02,.12,.24,.36,.48,.6,.72,.95)]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18);S=Image.new('RGB',(1920,300*((len(P)+3)//4)),'white');d=ImageDraw.Draw(S)
for i,(n,t) in enumerate(P):
    im=Image.open(io.BytesIO(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',V,'-frames:v','1','-vf','scale=480:270','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout))
    x,y=i%4*480,i//4*300;S.paste(im,(x,y+30));d.text((x+8,y+5),f'{int(t//60)}:{int(t%60):02d}  {n}',fill=(11,21,48),font=f)
S.save(O,quality=85)
