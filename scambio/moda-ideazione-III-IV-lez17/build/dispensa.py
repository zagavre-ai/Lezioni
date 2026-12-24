import json,re,os,subprocess,sys,fitz
from PIL import Image
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/work/build')
import costruisci as C
from piano import SEQ,TOT
D='/work/out/dispensa/';F='/work/out/dfr/';os.makedirs(F,exist_ok=True)
PG=json.load(open('/work/build/pagine.json'))
MAT=C.MAT;TIT='Il ’600 europeo'
def strip(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h)).strip()
def frame(src,t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',src,'-frames:v','1','-q:v','2',out],check=True)
def ocr(p):
    return subprocess.run(['tesseract',p,'-','--psm','3','-l','ita'],capture_output=True,text=True).stdout
def covers():
    out={}
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        for nome,mappe in (('cover_dispensa',False),('cover_mappe',True)):
            spec=dict(kind='cover',bg='white',mat=MAT,title=TIT,args=[],at=[],img=C.img('IMG_COPERTINA'))
            pg.goto('file:///work/build/html/blu.html'); pg.evaluate('s=>setScene(s)',spec); pg.wait_for_timeout(300); pg.evaluate('render(5)')
            pg.evaluate("""m=>{[...document.querySelectorAll('div')].forEach(d=>{if(d.children.length==0&&d.textContent.startsWith('Tecnico Sistema Moda'))d.style.display='none'});
              if(m){const e=document.createElement('div');e.textContent='MAPPE';e.style.cssText='position:absolute;left:60px;top:10px;font:800 40px Bri;color:#0B1530;letter-spacing:.2em;z-index:9';document.body.appendChild(e)}}""",mappe)
            pg.wait_for_timeout(200); pg.screenshot(path=F+nome+'.png'); out[nome]=F+nome+'.png'
        br.close()
    return out
def mappe_pdf(out):
    from piano import base
    doc=fitz.open(); W,H=842,595; h=W*1080/1920; r=fitz.Rect(0,(H-h)/2,W,(H+h)/2)
    pg0=doc.new_page(width=W,height=H); pg0.insert_image(r,filename=F+'cover_mappe.png'); pg0.insert_textbox(r,'MAPPE\n'+MAT+'\n'+TIT,fontsize=8,render_mode=3)
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        for i in range(1,6):
            M=C.MAPS[i]; steps=[dict(id=a,t=0.1) for a,_ in M['mk']]
            spec=dict(q=M['q'],root=M['root'],top=M['top'],kids=M['kids'],steps=steps,endAct=0.1,foot=C.foot(base('M'+str(i))),bus=34)
            pg.goto('file:///work/build/html/mappa.html'); pg.evaluate('s=>setMap(s)',spec); pg.wait_for_timeout(300); pg.evaluate('render(50)'); pg.wait_for_timeout(300)
            pg.pdf(path=F+f'map{i}.pdf',width='1920px',height='1080px',print_background=True,page_ranges='1')
            src=fitz.open(F+f'map{i}.pdf'); pp=doc.new_page(width=W,height=H); pp.show_pdf_page(r,src,0)
        br.close()
    doc.set_metadata({'title':f'MAPPE · {MAT} · {TIT}','author':'','creator':''}); doc.save(out,deflate=True)
def pagine():
    L=[]   # (png, testo)
    cv=covers(); L.append((cv['cover_dispensa'],MAT+'\n'+TIT))
    for k,c in SEQ[1:]:
        if k in ('INTRO','A1','A2','A3','A4','A5'):
            key=k; j=json.load(open(f'/work/out/prof_{key}.json')); src=f'/work/out/prof_{key}.mp4'
            dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
            st=j['starts']+[dur-0.2]
            for i in range(c):
                p=F+f'{key}_{i}.png'; frame(src,st[i+1]-0.4,p)
                pp=PG[key]['pages'][i]; txt=PG[key]['title']+'\n'+'\n'.join(strip(x['html']) for x in pp['cards'])+'\nParole chiave: '+', '.join(pp['kw'])
                L.append((p,txt))
        elif c==1: p=D+k+'.png'; L.append((p,ocr(p)))
        else:
            for i in range(1,c+1):
                p=D+f'{k}_{i}.png'
                if not os.path.exists(p): p=D+k+'.png'
                L.append((p,ocr(p)))
    return L,cv
def pdf(L,out,cover=None):
    doc=fitz.open(); W,H=842,595
    for p,t in L:
        pg=doc.new_page(width=W,height=H); h=W*1080/1920; r=fitz.Rect(0,(H-h)/2,W,(H+h)/2)
        im=Image.open(p).convert('RGB'); jp=p[:-4]+'.jpg'; im.save(jp,quality=92); pg.insert_image(r,filename=jp)
        pg.insert_textbox(r,t,fontsize=8,render_mode=3)
    doc.set_metadata({'title':f'{MAT} · {TIT}','author':'','creator':''}); doc.save(out,deflate=True)
if __name__=='__main__':
    L,cv=pagine(); print(len(L),TOT)
    pdf(L,'/work/out/Dispensa_Ideazione_Lez17.pdf'); mappe_pdf('/work/out/Mappe_Ideazione_Lez17.pdf')
