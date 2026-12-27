import sys, json, os, io, re
sys.path.insert(0,'/home/user/work/build')
import render, contenuti as C
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from PIL import Image
OUT='/home/user/work/build/out'
TLS={};VID=''
def strip(h): return re.sub(r'<[^>]+>','',h or '')
def pages_of(parte):
    P=json.load(open(f'{OUT}/pagine_Parte{parte}.json'))['pagine']; res=[]
    for p in P:
        if p.get('prof'):
            sc=p['screens']; d=p['data']
            for i,s in enumerate(sc):
                nx=sc[i+1]['t0'] if i+1<len(sc) else 1e9
                txt=' '.join(strip(c['html']) for c in d['cards'] if s['t0']-0.3<=c['t']<nx-0.3)
                res.append(dict(html='prof.html',data=dict(d,page0=p['n']+0),t=s['t'],testo=d['title']+'. '+txt,n=p['n']+i,piece=p.get('piece')))
        else: res.append(dict(html=p['html'],data=p['data'],t=p['t'],testo=strip(p.get('testo','')),n=p['n'],cover=p.get('cover')))
    return res
def build(parte,pdf,pages,titolo_cover=None):
    w,h=landscape(A4); c=canvas.Canvas(pdf,pagesize=(w,h)); c.setTitle('Lavorazione'); c.setAuthor('')
    for k,pa in enumerate(pages):
        png=f'{OUT}/_d{parte}_{k:03d}.jpg'
        if pa.get('img'): src=pa['img']
        else:
            if not os.path.exists(png):
                render.snapshot(pa['html'],pa['data'],pa['t'],png+'.png'); im=Image.open(png+'.png').convert('RGB')
                if pa.get('piece') and pa['piece'] in TLS:
                    import subprocess
                    fr=f'{png}.vf.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{TLS[pa['piece']]+pa['t']:.3f}",'-i',VID,'-frames:v','1',fr],check=True)
                    im.paste(Image.open(fr).convert('RGB').crop((1600,160,1740,300)),(1600,160)); os.remove(fr)
                im.save(png,quality=92); os.remove(png+'.png')
            src=png
        iw=w; ih=w*9/16; c.drawImage(src,0,(h-ih)/2,iw,ih)
        t=c.beginText(8,h/2); t.setTextRenderMode(3); t.setFont('Helvetica',8)
        for line in re.findall(r'.{1,150}(?:\s|$)',pa['testo'] or ''): t.textLine(line.encode('latin-1','replace').decode('latin-1'))
        c.drawText(t); c.showPage()
    c.save(); print(pdf,len(pages))
if __name__=='__main__':
    parte=int(sys.argv[1]); pg=pages_of(parte)
    VID=f'{OUT}/Laboratori_Lez16_Parte{parte}_1080p.mp4'; TLS={n:t for n,t,_ in json.load(open(f'{OUT}/timeline_Parte{parte}.json'))}
    build(parte,f'{OUT}/Dispensa_Lavorazione_Parte{parte}.pdf',pg)
