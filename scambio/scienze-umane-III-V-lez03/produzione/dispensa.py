import sys,os,re; sys.path.insert(0,'/home/user/lav/build')
from core import *
import ui, lez, voci, maps, pieces2
from prof import PAGE
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
D=W+'/out'; os.makedirs(D,exist_ok=True); P=TMP+'/dsp'; os.makedirs(P,exist_ok=True)
def lastframe(mp4,out): sh(['ffmpeg','-y','-v','error','-sseof','-0.7','-i',mp4,'-frames:v','1',out]); return out
def cover_only(out,mappe=False):
    h=ui.cover_html(False,lez.TITOLO,[]).replace('<div class=abs style="left:80px;top:500px','<div class=abs style="display:none;left:80px;top:500px')
    if mappe: h=h.replace('SCIENZE UMANE · VIDEOLEZIONE','MAPPE · SCIENZE UMANE · VIDEOLEZIONE')
    h=h.replace('<div class=foot style="right:80px">Pagina 1</div>','')
    open('/tmp/_cv.html','w').write(h)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={'width':1920,'height':1080}); pg.goto('file:///tmp/_cv.html'); pg.evaluate("document.fonts.ready"); pg.screenshot(path=out); b.close()
def pdf(pages,out):
    W_,H_=landscape(A4); c=canvas.Canvas(out,pagesize=(W_,H_))
    for png,txt in pages:
        c.drawImage(png,0,(H_-W_*9/16)/2,width=W_,height=W_*9/16)
        t=c.beginText(20,H_-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
        for line in txt.split('\n'): t.textLine(line)
        c.drawText(t); c.showPage()
    c.save()
def build():
    pages=[]; cover_only(P+'/cover.png'); pages.append((P+'/cover.png',f"Scienze umane\n{lez.TITOLO}"))
    # slide del prof senza riquadro, card tutte leggibili
    ui.CSS=ui.CSS.replace('opacity:.62}','opacity:1}')
    with ui.R() as r:
        for n in (1,2,3,4):
            for s in [x for x in lez.SL if x['arg']==n]:
                png=f'{P}/{s["id"]}.png'; r.slide(s,None,PAGE[s['id']],png,prof=False)
                pages.append((png,s['title']+'\n'+'\n'.join(a+' '+b for a,b in s['cards'])))
            ap=lastframe(f'{TMP}/approf{n}.mp4',f'{P}/ap{n}.png'); t,tl=pieces2.APP[n]
            pages.append((ap,'Approfondimento: '+t+'\n'+'\n'.join(h+': '+x for h,x,_ in tl)))
            pages.append((f'{TMP}/map{n}.mp4_finale.png','Mappa concettuale: '+maps.MAPS[n]['title']+'\n'+' | '.join(b['t']+' '+' '.join(b.get('bul') or []) for b in maps.MAPS[n]['boxes'])))
            sc=lastframe(f'{TMP}/schema{n}.mp4',f'{P}/sc{n}.png'); pages.append((sc,'Pillola di scienze umane: '+lez.ARG[n-1]+'\n'+'\n'.join(voci.V[f'A{n}_S{k}'] for k in range(1,6))))
    gl=lastframe(f'{TMP}/gloss.mp4',P+'/gl.png'); pages.append((gl,'Glossario\n'+'\n'.join(a+': '+b for a,b in pieces2.GLOSS)))
    pages.append((f'{TMP}/map5.mp4_finale.png','Mappa finale: '+maps.MAPS[5]['title']))
    import pieces4
    for k in (1,2,3):
        f=lastframe(f'{TMP}/comp{k}.mp4',f'{P}/comp{k}.png')
        tx=('Compiti\n'+'\n'.join(pieces4.QS[i] for i in ((0,1) if k==1 else (2,3)))) if k<3 else voci.V['COMPITI_FINE']
        pages.append((f,tx))
    pdf(pages,D+'/Scienze_umane_Lez3_dispensa_A4.pdf')
    cover_only(P+'/covermappe.png',True)
    mp=[(P+'/covermappe.png',"MAPPE\nScienze umane\n"+lez.TITOLO)]+[(f'{TMP}/map{n}.mp4_finale.png',maps.MAPS[n]['title']) for n in (1,2,3,4,5)]
    pdf(mp,D+'/Scienze_umane_Lez3_MAPPE_A4.pdf'); print(len(pages),'pagine dispensa')
if __name__=='__main__': build()
