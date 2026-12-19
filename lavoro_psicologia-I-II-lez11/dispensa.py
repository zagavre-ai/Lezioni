import sys, os, json, subprocess
sys.path.insert(0,'/tmp/w/b')
import dati, dati2, htmlgen as H
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
D='/tmp/w/b/dsp'; os.makedirs(D,exist_ok=True); OUT='/tmp/w/out'
def a4(pdfs,out):
    w=PdfWriter()
    for f in pdfs:
        s=PdfReader(f).pages[0]; W,Hh=float(s.mediabox.width),float(s.mediabox.height)
        k=842/W; pg=PageObject.create_blank_page(None,842,595)
        pg.merge_transformed_page(s,Transformation().scale(k).translate(0,(595-Hh*k)/2)); w.add_page(pg)
    w.write(out)
def mk(pages,out):
    jobs=[]
    for i,h in enumerate(pages):
        hp=f'{D}/{os.path.basename(out)}_{i}.html'; open(hp,'w').write(h); jobs.append({'html':hp,'pdf':hp[:-5]+'.pdf'})
    json.dump(jobs,open(D+'/j.json','w'))
    env=dict(os.environ,NODE_PATH=subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip())
    subprocess.run(['node','/tmp/w/b/pdf.js',D+'/j.json'],check=True,env=env)
    a4([j['pdf'] for j in jobs],out)
# dispensa: copertina + slide nell'ordine del video
order=[]
for k in range(0,5):
    for t,s,l in dati.D[k]['ev']:
        if s not in order: order.append(s)
pages=[H.cover(False)]
for i,s in enumerate(order):
    S=dati.S[s]; pages.append(H.slide(S[1],S[2],None,i+2,S[3],sotto=dati.SOTTO.get(s,''),arg=S[0],box=False))
mk(pages,OUT+'/Psicologia_Lez11_dispensa.pdf')
# mappe
cv=H.cover(False).replace("Psicologia · Videolezione","<span style='font-size:48px;color:#0B1530;letter-spacing:.2em'>MAPPE</span> · Psicologia · Videolezione")
mp=[cv]+[H.mappa(dati2.MAPPE[n],len(dati2.MAPPE[n]['N']),None) for n in range(1,6)]
mk(mp,OUT+'/Psicologia_Lez11_mappe.pdf')
print(len(order),'slide')
