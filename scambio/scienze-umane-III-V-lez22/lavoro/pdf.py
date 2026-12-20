import os,io,sys
from mappa import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
import slides as SL, prof
from engine import OUT
def bgframe():
    p=OUT+'/bgf.png'
    if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i','/home/user/w/build/bg.mp4','-frames:v','1',p],check=True)
    return Image.open(p).convert('RGBA')
def cover_page(extra=None):
    im=bgframe(); im.alpha_composite(cover(1e9,with_cam=False,args=False,extra=extra)); return im.convert('RGB')
def page(c,img,texts):
    Wp,Hp=landscape(A4); h=Wp*1080/1920
    b=io.BytesIO(); img.save(b,'JPEG',quality=92); b.seek(0)
    from reportlab.lib.utils import ImageReader
    c.drawImage(ImageReader(b),0,(Hp-h)/2,Wp,h)
    # strato di testo invisibile (modo 3), leggibile dalla sintesi vocale
    t=c.beginText(20,Hp-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    for l in texts: t.textLine(l)
    c.drawText(t); c.showPage()
def slide_texts(k):
    sd=S[k]; L=[sd['t']]
    for lead,text,bul in sd['cards']:
        L.append(((lead or '')+' '+(text or '')).strip())
        for b in (bul or []): L.append('- '+b)
    L.append('Parole chiave: '+', '.join(sd['kw'])); L.append(f"{MATERIA} · Pagina {prof.PAGES[k]}")
    return L
def dispensa(path):
    c=canvas.Canvas(path,pagesize=landscape(A4)); c.setTitle(f"{MATERIA} · {TITOLO} · dispensa")
    page(c,cover_page(),[MATERIA,TITOLO])
    for k,n in sorted(prof.PAGES.items(),key=lambda x:x[1]):
        page(c,SL.render_slide(k,None,n,cam=False,dim=False),slide_texts(k))
    c.save()
def mappe(path):
    c=canvas.Canvas(path,pagesize=landscape(A4)); c.setTitle(f"{MATERIA} · {TITOLO} · mappe")
    page(c,cover_page('MAPPE'),['MAPPE',MATERIA,TITOLO])
    class BB: 
        def T(s,i): return 0
        def cur(s,t): return 99
    page(c,mappa_scene()(100,BB()),["Quali sono le caratteristiche della ricerca in sociologia?","LA RICERCA IN SOCIOLOGIA prevede una fase ideativa e una fase pratica; fa ricorso soprattutto a osservazione, inchiesta, storie di vita e analisi dei documenti."])
    c.save()
if __name__=='__main__':
    dispensa(OUT+'/Scienze_umane_Lez22_dispensa.pdf'); mappe(OUT+'/Scienze_umane_Lez22_mappe.pdf'); print('ok')
