import sys,os,re,json,subprocess
sys.path.insert(0,'/home/user/w/b')
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from slides_def import S,ORDER,PG
import gen_slides as g, run_all as R
from playwright.sync_api import sync_playwright
SL='/home/user/w/slides/';OUT='/home/user/w/out/';CONS='/home/user/w/cons/'
def txt(h): return re.sub(r'\s+',' ',re.sub('<[^>]+>','',h)).replace('\u201c','"').replace('\u201d','"').replace('\u2019',"'").replace('\u00ab','"').replace('\u00bb','"').replace('\u2013','-')
# 1) immagini
def make_images():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
        css='<style>.cam,.strip{display:none!important}</style>'
        for n,s in enumerate(S):
            pg.set_content(css+g.html(s,PG[s[0]],None));pg.evaluate("document.fonts.ready");pg.wait_for_timeout(100);pg.screenshot(path=f"{SL}D_{s[0]}.png")
        # copertina dispensa: solo materia e titolo
        html=f"""<style>{g.CSS}.big{{position:absolute;left:80px;top:330px;width:1700px;font-family:'Bricolage Grotesque';font-weight:800;font-size:120px;line-height:128px;color:#2060AF}}.sub{{position:absolute;left:80px;top:250px;font-weight:700;font-size:34px;letter-spacing:.18em;color:#2060AF}}</style><div class=logo>{g.LOGO}</div><div class=hr></div><div class=sub>SCIENZE UMANE</div><div class=big>La società globale e il suo futuro</div><div class=foot><span>SCIENZE UMANE</span><span>Pagina 1</span></div>"""
        pg.set_content(html);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(100);pg.screenshot(path=SL+'D_cover.png')
        html2=html.replace('<div class=sub>SCIENZE UMANE</div>','<div class=sub>MAPPE · SCIENZE UMANE</div>').replace('Pagina 1','Mappe')
        pg.set_content(html2);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(100);pg.screenshot(path=SL+'D_mcover.png')
        b.close()
    for k,f in (('AP1','K_AP1'),('AP2','K_AP2'),('AP3','K_AP3'),('AP4','K_AP4'),('AP5','K_AP5'),('MAP1','K_MAP1'),('MAP2','K_MAP2'),('GLOSS','K_GLOSS'),('COMPITI','K_COMPITI')):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-sseof','-1.6','-i',OUT+f+'.mp4','-frames:v','1',SL+f'D_{k}.png'],check=True)
def pagina_compiti():
    cards=''.join(f'<div style="border:3px solid #dfe5f0;border-radius:18px;padding:12px 26px;margin-bottom:14px;font-size:29px;line-height:38px;box-shadow:0 8px 24px rgba(60,70,90,.10)"><b style="color:#2060AF;font-family:Bricolage Grotesque;font-size:32px">Compito {i+1}</b><br>{t}</div>' for i,t in enumerate(R.CO[:4]))
    html=f'<style>{g.CSS}</style><div class=logo>{g.LOGO}</div><div class=hr></div><div class=k>Compiti</div><div style="position:absolute;left:80px;top:186px;width:1760px">{cards}</div><div class=foot><span>SCIENZE UMANE</span><span>Pagina {PG["COMPITI"]}</span></div>'
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.set_content(html);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(100);pg.screenshot(path=SL+'D_COMPITI.png');b.close()
def testo_pagina(k):
    if k=='cover': return ['Scienze umane','La società globale e il suo futuro']
    for s in S:
        if s[0]==k: return [txt(s[2])]+[txt(c[0]) for c in s[3]]+['Parole chiave: '+', '.join(s[4])]
    if k.startswith('AP'):
        i=int(k[2]);t,st=R.AP[i];return ['Approfondimento: '+t]+[f'{a}. {b}' for a,b,_ in st]
    if k=='MAP1': return ["Che cos'è la globalizzazione?","La globalizzazione è un insieme di processi che tendono ad accorciare le distanze e unificare il pianeta, i quali hanno come presupposti: le trasformazioni economiche e sociali avviate con l'industrializzazione; la fine della contrapposizione del mondo in due blocchi; la terza Rivoluzione industriale; l'evoluzione dei trasporti e delle comunicazioni."]
    if k=='MAP2': return ["Quali sono le principali dimensioni della globalizzazione?","La globalizzazione è economica, politica, culturale. Economica: imprese multinazionali e delocalizzazione. Politica: organismi internazionali e diffusione della democrazia. Culturale: omogeneizzazione degli stili di vita e incrocio di locale e globale. Vantaggi: agevola le comunicazioni e gli investimenti. Aspetti critici: genera squilibri sociali e ambientali."]
    if k=='GLOSS': return ['Glossario']+[f'{a}: {b}' for a,b in R.GL]
    if k=='COMPITI': return ['Compiti']+[txt(c) for c in R.CO]
    return [k]
def pdf(path,pages,footer_dir=None):
    W,H=landscape(A4);c=canvas.Canvas(path,pagesize=(W,H));c.setTitle('Scienze umane - La società globale e il suo futuro');c.setAuthor('Centro Studi Telesio')
    for img,lines in pages:
        h=W*9/16;c.drawImage(img,0,(H-h)/2,W,h)
        t=c.beginText(20,H-30);t.setTextRenderMode(3);t.setFont('Helvetica',9)
        for l in lines:
            for part in re.findall(r'.{1,150}(?:\s|$)',l): t.textLine(part.strip().encode('latin-1','replace').decode('latin-1'))
        c.drawText(t);c.showPage()
    c.save()
if __name__=='__main__':
    make_images();pagina_compiti()
    pages=[(SL+f'D_{k}.png',testo_pagina(k)) for k in ORDER]
    pdf(CONS+'dispensa_Scienze_umane_Lez17.pdf',pages)
    pdf(CONS+'mappe_Scienze_umane_Lez17.pdf',[(SL+'D_mcover.png',['MAPPE','Scienze umane','La società globale e il suo futuro']),(SL+'D_MAP1.png',testo_pagina('MAP1')),(SL+'D_MAP2.png',testo_pagina('MAP2'))])
    print('ok')
