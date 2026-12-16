import json,subprocess,os
from PIL import Image
from pypdf import PdfWriter,PdfReader
P=json.load(open('disp/pages.json'));W,H=2339,1654
os.makedirs('disp/a4',exist_ok=True);w=PdfWriter()
for i,f in enumerate(P):
    im=Image.open(f).convert('RGB');bg=im.getpixel((5,5))
    h=round(im.height*W/im.width);im=im.resize((W,h),Image.LANCZOS)
    c=Image.new('RGB',(W,H),bg);c.paste(im,(0,(H-h)//2));o=f'disp/a4/{i:03d}.jpg';c.save(o,quality=90,dpi=(200,200))
    subprocess.run(['tesseract',o,f'disp/a4/{i:03d}','-l','ita','--dpi','200','pdf'],capture_output=True,check=True)
    r=PdfReader(f'disp/a4/{i:03d}.pdf');w.add_page(r.pages[0])
w.add_metadata({'/Title':'Made in Italy - Laboratorio dei servizi enogastronomici - Settore Cucina'})
w.write('disp/Dispensa.pdf')
