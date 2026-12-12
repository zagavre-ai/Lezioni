# -*- coding: utf-8 -*-
# Dispensa A4 orizzontale e PDF delle mappe, dai fotogrammi del video finale (stesse slide, stesso ordine).
import json, os, subprocess, sys, html
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from ordine import PAG
import monta_prof as MP
import scene_all as SA
MAT=SA.MATERIA
def frame(V,t,o):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-q:v','2',o],check=True)
def pagine(tl):
    st={n:(s,d) for n,s,d in tl}; P={}   # pagina -> (tempo nel video, testo invisibile)
    TV=json.load(open('contenuti_cache.json'))
    P[1]=(st['COP'][0]+st['COP'][1]-0.5,[MAT,'Lana']+SA.ARG)
    for k in range(1,5):
        P[PAG[f'T{k}']]=(st[f'T{k}'][0]+4.0,[f'Argomento {k}',SA.ARG[k-1]])
        P[PAG[f'Q{k}']]=(st[f'Q{k}'][0]+4.0,[f'Quiz · argomento {k}',SA.ARG[k-1],SA.QSUB])
    for n in ('D1a','D1b','D2a','D2b','D3','D4a','D4b'):
        sl,dur=MP.piani_slide(n); s0=st[n][0]
        for k,s in enumerate(sl):
            end=sl[k+1]['start'] if k+1<len(sl) else dur
            txt=[]
            for c in s['cards']:
                import re; txt.append(re.sub('<[^>]+>','',c['html']))
            P[PAG[n]+k]=(s0+end-0.45,[SA.ARG[int(MP.P[n]['arg'][1])-1]]+txt)
    for c,v in (('A2','A2_ARRICCIATURA'),('A3','A3_SCALDA'),('A5','A5_AUTOACCENSIONE'),('A6','A6_FIBRE_NOBILI')):
        P[PAG[c]]=(st[c][0]+st[c][1]-1.2,['Approfondimento']+TV[v])
    for k in range(1,5):
        P[PAG[f'S{k}']]=(st[f'S{k}'][0]+st[f'S{k}'][1]-1.3,['Ripasso',SA.ARG[k-1]]+TV[f'S{k}'][1:])
        P[PAG[f'M{k}']]=(st[f'M{k}'][0]+st[f'M{k}'][1]-1.5,[TV[f'M{k}'][0]])
    P[PAG['MF']]=(st['MF'][0]+st['MF'][1]-1.5,['La lana: mappa finale'])
    # elenchi a pagine da 3 righe: tempo = fine della terza riga del gruppo
    for nome,pg,key,off in (('GL','GL','GL1',1.0),('RF','RF','RF1',1.0)):
        w,D,s_,real=SA.V(key); T=TV[key]; n=len(s_); per=3; righe=list(range(1,n))
        for g in range((len(righe)+per-1)//per):
            last=righe[min(len(righe),(g+1)*per)-1]
            fine=(s_[last+1] if last+1<n else D)+off
            P[PAG[pg]+g]=(st[nome][0]+fine-0.3,[nome]+[T[i] for i in righe[g*per:(g+1)*per]])
    P[PAG['VF']]=(st['VF'][0]+st['VF'][1]-1.0,['Verifica di sbarramento','Nove domande, almeno l’80%'])
    w,D,s_,real=SA.V('COMPITI'); T=TV['COMPITI']; n=len(s_); off=0.6
    G=[(1,2),(3,5),(6,7),(8,10),(11,11)]
    for g,(a,b) in enumerate(G):
        fine=(s_[b+1] if b+1<n else D)+off
        P[PAG['COMPITI']+g]=(st['CO'][0]+fine-0.2,['Compiti']+T[a:b+1])
    return P
def pdf(V,tl,out,mappe=False):
    P=pagine(tl); os.makedirs('out/pg',exist_ok=True)
    W,H=landscape(A4); c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle('Lana · '+MAT); c.setAuthor(''); c.setSubject(MAT)
    nums=sorted(P) if not mappe else [PAG[f'M{k}'] for k in range(1,5)]+[PAG['MF']]
    ih=W*1080/1920; y0=(H-ih)/2
    def pag(num,t,testo):
        f=f'out/pg/p{num:03d}.jpg'; frame(V,t,f)
        c.drawImage(f,0,y0,W,ih)
        to=c.beginText(5,H-12); to.setTextRenderMode(3); to.setFont('Helvetica',6)
        for r in testo: r=html.unescape(r); to.textLine(r[:150].encode('latin-1','replace').decode('latin-1'))
        c.drawText(to); c.showPage()
    if mappe:
        # copertina identica a quella delle slide con in più MAPPE
        import scene_all as S
        from core import Browser
        d={'dark':1,'kick':'MAPPE','title':'Lana','tsize':170,'ttop':140,'sub':MAT,'stop':400,'ltop':520,'lsize':40,'lwidth':1700,
           'lines':[{'html':a,'t0':0,'t1':99,'always':True} for a in SA.ARG],'foot':''}
        with Browser() as B:
            B.load('scene/kscene.html'); B.pg.evaluate("d=>setData(d)",d); B.pg.evaluate("render(30)"); B.pg.screenshot(path='out/pg/cop_mappe.png')
        Image.open('out/pg/cop_mappe.png').convert('RGB').save('out/pg/cop_mappe.jpg',quality=92)
        c.drawImage('out/pg/cop_mappe.jpg',0,y0,W,ih)
        to=c.beginText(5,H-12); to.setTextRenderMode(3); to.setFont('Helvetica',6)
        for r in ['MAPPE',MAT,'Lana']: to.textLine(r)
        c.drawText(to); c.showPage()
    for num in nums: pag(num,*P[num])
    c.save(); return len(nums)
if __name__=='__main__':
    V=sys.argv[1]; tl=json.load(open('out/timeline_raw.json'))
    print(pdf(V,tl,sys.argv[2],mappe=(len(sys.argv)>3 and sys.argv[3]=='mappe')))
