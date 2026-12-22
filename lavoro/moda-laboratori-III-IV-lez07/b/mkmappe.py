import sys,io
sys.path.insert(0,'/home/user/w/b')
import mappe,mkdisp
from scenes import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
mkdisp.cover_png(OUT+'cover_mappe.png',mappe=True)
PW,PH=landscape(A4); out=W+'parte2/Mappe_Laboratori_Lez7.pdf'
c=canvas.Canvas(out,pagesize=(PW,PH))
def pag(img,txt):
    c.drawImage(ImageReader(img),0,0,PW,PH); t=c.beginText(20,PH-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    for r in txt.split('\n'):
        if r.strip(): t.textLine(r.strip())
    c.drawText(t); c.showPage()
pag(Image.open(OUT+'cover_mappe.png').convert('RGB'),'MAPPE\nLaboratori tecnologici ed esercitazioni\nConfezionamento')
for a in ['A1','A2','A3','A5','FIN']:
    m=mappe.M[a]; tx=[m['q']]
    def fl(x):
        if isinstance(x,str): yield x
        elif isinstance(x,dict):
            for k,v in x.items():
                if k in('id','cls','x','y','w','s','col'): continue
                yield from fl(v)
        elif isinstance(x,(list,tuple)):
            for v in x: yield from fl(v)
    for n in m['nodes']: tx.extend(fl(n))
    import re
    pag(Image.open(OUT+f'MAP_{a}.png').convert('RGB'),re.sub(r'<li>','\n- ',re.sub(r'</(b|ul|li)>|<ul>|<b>','',re.sub(r'<li>','<li>','\n'.join(tx)))))
c.save(); print(out)
