import sys,json,io,os
sys.path.insert(0,'/home/user/w/b')
from scenes import *
import final,dispensa
from playwright.sync_api import sync_playwright
from PIL import Image
MAT='Laboratori tecnologici ed esercitazioni'
def cover_png(out,mappe=False):
    D={'kind':'cover','tag':MAT.upper(),'title':'Confezionamento','lines':[],'steps':[],'img':W+'vox/img/IMG_COPERTINA.png','imgw':700,'hh':300,'foot':FOOT}
    if mappe: D['title']='<span style="color:#FFE600">MAPPE</span><br>Confezionamento'
    h=open(W+'b/scheda.html').read().replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';')
    f=OUT+('COVER_MAPPE' if mappe else 'COVER_DISP')+'.html'; open(f,'w').write(h)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=dispensa.CH,args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+f); pg.wait_for_timeout(500); pg.evaluate('render(5)'); pg.wait_for_timeout(100); pg.screenshot(path=out); br.close()
if __name__=='__main__':
    n=int(sys.argv[1]); items=final.P1 if n==1 else final.P2
    cover_png(OUT+'cover_disp.png')
    k=dispensa.pagine(items,OUT+'cover_disp.png',MAT,'Confezionamento',W+f'parte{n}/Dispensa_Laboratori_Lez7_Parte{n}.pdf',pagine_titolo_skip=('SIGLA','SIGLA_FIN','COMPITI_INTRO','COVER','COVER_PROF'))
    print('pagine',k)
