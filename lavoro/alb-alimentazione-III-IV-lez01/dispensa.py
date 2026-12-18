# Dispensa A4 orizzontale e PDF delle mappe: pagine identiche al video + strato di testo invisibile.
import sys, os, json, re, subprocess, html
sys.path.insert(0,'/tmp/w/eng')
import parts, spec, scene as S, slides
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
W='/tmp/w'; P=f'{W}/pezzi'; SC=S.SC; OUT=f'{W}/uscita'; PG=f'{W}/pagine_png'; os.makedirs(PG,exist_ok=True)
def txt_from_html(f):
    t=open(f).read(); t=re.sub(r'<style.*?</style>|<script.*?</script>','',t,flags=re.S); t=re.sub(r'<[^>]+>','\n',t)
    return [x.strip() for x in html.unescape(t).split('\n') if x.strip()]
def frame(mp4,t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',mp4,'-frames:v','1',out],check=True)
def pages(parte):
    L=[]   # (png, [testi], è_mappa)
    for kind,a,pg in parts.manifest(parte):
        if kind in ('sigla','sigla_finale','prof0'): continue
        if kind=='prof':
            sl=[(i,x) for i,x in enumerate([x for x in spec.S if x[0]==a])]
            for si,x in sl:
                n=len(x[4]); d=f'{slides.ST}/a{a}'
                L.append((f'{d}/s{si:02d}_{n}.png',[x[1]]+[c[1] for c in x[4]],False))
            continue
        nm=f'{kind}{a if a is not None else ""}'; j=json.load(open(f'{P}/{nm}.json')); d=j['durata']
        t={'titolo':3.5,'quiz':4.0,'cover':d-1.0,'mappa':d-1.5}.get(kind,d-1.5)
        png=f'{PG}/{nm}.png'; frame(j['v'],t,png)
        h=f'{SC}/{nm}.html'; tx=txt_from_html(h) if os.path.exists(h) else [nm]
        L.append((png,tx,kind=='mappa'))
    return L
def cover_png(mappe):
    imgf=f'{W}/img_acq/IMG_COPERTINA.png'; imgf=imgf if os.path.exists(imgf) else None
    h=S.cover_html(1,imgf,prof=False)
    h=re.sub(r'<div id="li">.*?</div></div>','<div id="li"></div>',h,flags=re.S)
    if mappe: h=h.replace('<div id="s1">','<div id="mp" style="position:absolute;left:100px;top:420px;font:800 64px Bri;color:#2060AF">MAPPE</div><div id="s1" style="display:none">')
    h=h.replace('<div class="foot">','<div class="foot" style="display:none">')
    h=h.replace('function render(t){','function render(t){t=99;')
    slides.render_states([('dcover_m' if mappe else 'dcover',h)],PG)
    return f'{PG}/'+('dcover_m' if mappe else 'dcover')+'.png'
def pdf(L,out,cover):
    pw,ph=landscape(A4); c=canvas.Canvas(out,pagesize=(pw,ph)); c.setTitle(spec.MATERIA+' · '+spec.TITOLO)
    ih=pw*1080/1920; y=(ph-ih)/2
    for png,tx,_ in [(cover,[spec.MATERIA,spec.TITOLO]+(['MAPPE'] if 'dcover_m' in cover else []),False)]+L:
        c.drawImage(png,0,y,pw,ih)
        o=c.beginText(20,ph-30); o.setTextRenderMode(3); o.setFont('Helvetica',8)
        for t in tx: o.textLine(t)
        c.drawText(o); c.showPage()
    c.save()
if __name__=='__main__':
    parte=int(sys.argv[1]); L=pages(parte)
    pdf(L,f'{OUT}/Dispensa_A4_Parte{parte}.pdf',cover_png(False))
    M=[x for x in L if x[2]]
    if M: pdf(M,f'{OUT}/Mappe_A4_Parte{parte}.pdf',cover_png(True))
    print('dispensa',len(L),'pagine; mappe',len(M))
