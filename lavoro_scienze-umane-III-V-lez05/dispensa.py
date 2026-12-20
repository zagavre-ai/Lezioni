import sys,os,json,subprocess
sys.path.insert(0,'/home/user/work/b')
from prof import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import cards as CD
pdfmetrics.registerFont(TTFont('Fig','/home/user/Lezioni/kit/caratteri/Figtree-Medium.ttf'))
PW,PH=landscape(A4);SC=PW/1920
OUTD='/home/user/work/deliver'
def profstill(t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',SRC,'-frames:v','1','/home/user/work/v/fr.png'],check=True)
    im=Image.open('/home/user/work/v/fr.png').convert('RGB')
    c=im.crop((841,338,841+184,338+138)).resize((412,309),Image.LANCZOS)
    m=Image.open(MASK).convert('L');return c,m
def page_img(sid,tt):
    k,tit,lab,ids,pg=SUBS[sid];kws=[]
    for i in ids:
        for w in CD.C[i][1]:
            if w not in kws: kws.append(w)
    bg=lib.slide(lab,tit,[CD.C[i][0] for i in ids],'plain',pg,kws[:5])
    c,m=profstill(tt,None);bg.paste(c,(1428,148),m);return bg
def invis(cv,x,y,s,size=11):
    t=cv.beginText(x,y);t.setTextRenderMode(3);t.setFont('Fig',size);t.textLine(s);cv.drawText(t)
def build_dispensa(path):
    cv=canvas.Canvas(path,pagesize=(PW,PH));cv.setTitle('Lo sguardo antropologico su parentela, famiglia, genere');cv.setAuthor('Centro Studi Telesio')
    imh=1080*SC;y0=(PH-imh)/2
    pages=[]
    cov=lib.cover(False,None);cov.save('/home/user/work/png/cover_disp.png')
    pages.append(('/home/user/work/png/cover_disp.png',['SCIENZE UMANE · VIDEOLEZIONE',lib.TITOLO]+['ARGOMENTI']+lib.ARGS+['SCIENZE UMANE','Pagina 1']))
    times={0:50,1:130,2:410,3:470,4:600,5:790,6:870,7:1150,8:1500,9:1580,10:1700,11:1760,12:1790}
    # tempi di prima apparizione (sorgente) per i fotogrammi del prof
    first={0:60,1:140,2:405,3:440,4:560,5:800,6:880,7:1180,8:1500,9:1590,10:1700,11:1740,12:1790,13:1700,14:1750}
    for sid,(k,tit,lab,ids,pg) in enumerate(SUBS):
        bg=page_img(sid,first.get(sid,100));f='/home/user/work/png/disp_%02d.png'%sid;bg.save(f)
        txts=[lab.upper(),tit]+[CD.C[i][0].replace('**','') for i in ids]+[w for i in ids for w in CD.C[i][1]]+['Giorgio Mazzotti','PROF. DI SCIENZE UMANE','SCIENZE UMANE','Pagina %d'%pg]
        pages.append((f,txts))
    for f,txts in pages:
        cv.drawImage(f,0,y0,width=PW,height=imh)
        y=PH-y0-30
        for s in txts:
            invis(cv,40,y,s[:200]);y-=14
        cv.showPage()
    cv.save()
def build_mappe(path):
    import maps
    cv=canvas.Canvas(path,pagesize=(PW,PH));cv.setTitle('MAPPE · Lo sguardo antropologico su parentela, famiglia, genere')
    imh=1080*SC;y0=(PH-imh)/2
    # copertina con scritta MAPPE
    cov=lib.cover(False,None).convert('RGBA')
    im=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(im)
    txt(d,(1840-tw('MAPPE',font(BRI,150),8),180),'MAPPE',font(BRI,150),TEL,sp=8) if False else None
    x=1840-tw('MAPPE',font(BRI,170),6);txt(d,(x,420),'MAPPE',font(BRI,170),TEL,sp=6)
    cov.alpha_composite(down(im) if False else im.resize((W,H),Image.LANCZOS));cov.convert('RGB').save('/home/user/work/png/cover_mappe.png')
    files=['/home/user/work/png/cover_mappe.png']
    for mid in ['MAP1','MAP2','MAP3','MAP4','MAPF']:
        M=maps.MAPS[mid];N=M['nodes'];E=maps.edge_layers(M)
        im=maps.down(maps.static_layer(M,0)).convert('RGBA')
        for k,n in N.items():
            l,d=maps.newlayer();maps.draw_box(l,d,n)
            if k in E: im.alpha_composite(E[k])
            im.alpha_composite(maps.down(l))
        f='/home/user/work/png/mappa_%s.png'%mid;im.convert('RGB').save(f);files.append(f)
    for i,f in enumerate(files):
        cv.drawImage(f,0,y0,width=PW,height=imh)
        if i==0: txts=['MAPPE','SCIENZE UMANE',lib.TITOLO]
        else:
            M=maps.MAPS[['MAP1','MAP2','MAP3','MAP4','MAPF'][i-1]];txts=[M['titolo']]+[n[0] for n in M['nodes'].values()]
        y=PH-y0-30
        for s in txts: invis(cv,40,y,s);y-=14
        cv.showPage()
    cv.save()
if __name__=='__main__':
    os.makedirs(OUTD,exist_ok=True)
    build_dispensa(OUTD+'/Scienze_umane_dispensa_A4.pdf');build_mappe(OUTD+'/Scienze_umane_MAPPE_A4.pdf');print('ok')
