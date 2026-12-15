import sys,os,re,json,html as H
sys.path.insert(0,'.')
from scn3 import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image
import rend
O=OUT
def textof(name):
    p=f'{O}/{name}.html'
    if not os.path.exists(p): return ''
    s=open(p).read()
    s=re.sub(r'<script.*?</script>','',s,flags=re.S); s=re.sub(r'<style.*?</style>','',s,flags=re.S)
    s=re.sub(r'<(br|/div|/p|/li|/span)>',' ',s); s=H.unescape(re.sub(r'<[^>]+>',' ',s))
    return re.sub(r'\s+',' ',s).strip()
def order():
    G=json.load(open(W+'/groups.json')); L=[('cover_m','cover'),('args_m','args')]
    for k in range(1,6):
        L+=[(f'A{k}_g{i}',f'A{k}_g{i}') for i in range(len(G[f'A{k}']))]
        L+=[(f'appr{k}_m',f'appr{k}'),(f'map{k}_m',f'map{k}'),(f'pil{k}_m',f'pil{k}'),(f'quiz{k}_m',f'quiz{k}')]
    L+=[(f'concl_g{i}',f'concl_g{i}') for i in range(len(G['concl']))]
    L+=[('gloss_m','gloss'),('ripf_m','ripf'),('mapf_m','mapf'),('ver_m','ver'),('comp_m','comp')]
    return L
import subprocess
from PIL import ImageDraw
def tondo(piece):
    f=f'/tmp/_t_{piece}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','60','-i',f'{O}/prof_{piece}.mp4','-frames:v','1',f],check=True)
    im=Image.open(f).convert('RGB').crop((1541,136,1541+228,136+228)); m=Image.new('L',(228,228),0); ImageDraw.Draw(m).ellipse((0,0,227,227),fill=255); return im,m
def build(pairs,outp,mat):
    pw,ph=landscape(A4); c=canvas.Canvas(outp,pagesize=(pw,ph)); c.setTitle(mat); c.setAuthor('')
    for png,txt in pairs:
        im=Image.open(f'{O}/{png}.png').convert('RGB')
        mm=re.match(r'(A\d|concl)_g',png)
        if mm:
            t_,m_=tondo('concl' if mm.group(1)=='concl' else mm.group(1)); im.paste(t_,(1541,136),m_)
            ImageDraw.Draw(im).ellipse((1535,130,1541+228+6,136+228+6),outline='#2060AF',width=5)
        tmp=f'/tmp/_d_{abs(hash(png))}.jpg'
        h=pw*9/16; y=(ph-h)/2
        im.save(tmp,quality=92); c.drawImage(tmp,0,y,pw,h)
        t=textof(txt)
        if t:
            o=c.beginText(20,ph-30); o.setTextRenderMode(3); o.setFont('Helvetica',8)
            for i in range(0,len(t),140): o.textLine(t[i:i+140])
            c.drawText(o)
        c.showPage()
    c.save()
if __name__=='__main__':
    dest=sys.argv[1]; os.makedirs(dest,exist_ok=True)
    pr=order(); build(pr,f'{dest}/Dispensa_Chimica_Coloranti_e_stampe.pdf','Coloranti e stampe')
    # mappe: copertina con MAPPE
    html=cover_html(False,1).replace('<div id="k1">','<div style="position:absolute;left:100px;top:60px;font:800 40px FigB;color:#FFE600;background:#0B1530;padding:6px 22px;border-radius:6px">MAPPE</div><div id="k1">',1)
    open(f'{O}/cover_mappe.html','w').write(html)
    pg=rend.browser().new_page(viewport={'width':1920,'height':1080}); pg.goto('file://'+O+'/cover_mappe.html'); pg.wait_for_timeout(500); pg.evaluate('render(5)'); pg.screenshot(path=O+'/cover_mappe_m.png'); pg.close()
    mp=[('cover_mappe_m','cover')]+[(f'map{k}_m',f'map{k}') for k in range(1,6)]+[('mapf_m','mapf')]
    build(mp,f'{dest}/Mappe_Chimica_Coloranti_e_stampe.pdf','Coloranti e stampe · MAPPE')
