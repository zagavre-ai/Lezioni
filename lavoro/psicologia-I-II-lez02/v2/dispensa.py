import sys,os,re
from build import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from PIL import Image
from content import MAPS
def cover(label=None):
    h='<div style="position:absolute;inset:0;background:linear-gradient(135deg,#0B1530 0%,#173674 100%)"></div>'
    h+=f'<div style="position:absolute;left:140px;top:300px;font:700 40px Figtree;letter-spacing:.22em;color:#FFE600">{MAT}</div>'
    if label:h+=f'<div class="bri" style="position:absolute;left:140px;top:210px;font-size:80px;color:#FFE600;letter-spacing:.1em">{label}</div>'
    h+=f'<div class="bri" style="position:absolute;left:140px;top:380px;width:1500px;font-size:112px;line-height:1.02;color:#fff">{E_(TITOLO)}</div>'
    return h
def bgframe():
    p=B+'bgframe.png'
    if not os.path.exists(p):sh(['ffmpeg','-y','-v','error','-ss','9','-i',B+'bg_dark.mp4','-frames:v','1',p])
    return Image.open(p).convert('RGB')
def comp(name):
    im=Image.open(png(name)).convert('RGBA')
    if im.getpixel((5,5))[3]==255:return im.convert('RGB')
    b=bgframe().copy();b.paste(im,(0,0),im);return b
def clean_D():
    items=[]
    for k in range(1,11):
        cs=[c for c in cards() if c['arg']==k-1];pages=[];cur=[]
        for c in cs:
            if cur and (len(cur)==3 or cur[-1]['s']!=c['s']):pages.append(cur);cur=[]
            cur.append(c)
        pages.append(cur)
        for pi,P in enumerate(pages):
            items.append((f'DD{k}_{pi}',slide_html(SLT[P[0]['s']],[x['txt'] for x in P],None,pg(f'D{k}p{pi}'),KW[k-1],prof=False),False))
    shots(items)
def pagine():
    clean_D();shots([('cop_dis',cover(),False),('cop_map',cover('MAPPE'),False)])
    L=[]
    for key,n in sorted(PGN.items(),key=lambda x:x[1]):
        if key=='cop':nm='cop_dis'
        elif key=='ar':nm='ar_end'
        elif re.match(r'T\d+$',key):nm=key
        elif re.match(r'A\d+$',key):nm=key+'_e'
        elif key.startswith('MAP'):nm=key+'_fin'
        elif key.startswith('PL'):nm=key+'_end'
        elif re.match(r'Q\d+$',key):nm=key
        elif key=='SPG':nm='SPG_5'
        elif key=='GL':nm='GL_e'
        elif key=='RF':nm='RF_end'
        elif key=='MF':nm='MF_t'
        elif key=='VER':nm='VER'
        else:
            m=re.match(r'D(\d+)p(\d+)$',key);nm=f'DD{m[1]}_{m[2]}'
        L.append((n,nm))
    return L
def pdf(pages,out,cover_name,cover_txt):
    W,H=landscape(A4);c=canvas.Canvas(out,pagesize=(W,H));c.setTitle(f'{MAT} · {TITOLO}');c.setAuthor('Centro Studi Telesio')
    def put(nm,txt):
        im=comp(nm);jp=B+'tmp/pg_'+nm+'.jpg';im.save(jp,quality=90)
        w=W;h=W*9/16;y=(H-h)/2
        c.drawImage(jp,0,y,w,h)
        t=c.beginText(20,H-30);t.setTextRenderMode(3);t.setFont('Helvetica',9)
        for line in txt.split('\n'):
            if line.strip():t.textLine(line.strip())
        c.drawText(t);c.showPage()
    put(cover_name,cover_txt)
    for n,nm in pages:
        tp=png(nm)[:-4]+'.txt'
        put(nm,open(tp).read() if os.path.exists(tp) else '')
    c.save()
if __name__=='__main__':
    L=pagine();m=[(n,nm) for n,nm in L if n>1]
    pdf(m,B+'dispensa.pdf','cop_dis',f'{MAT}\n{TITOLO}')
    mp=[(n,nm) for n,nm in L if nm.endswith('_fin') and nm.startswith('MAP')]
    pdf(mp,B+'mappe.pdf','cop_map',f'MAPPE\n{MAT}\n{TITOLO}')
    print(len(m),len(mp))
