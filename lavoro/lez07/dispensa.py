# Dispensa A4 orizzontale identica al video (un fotogramma per pagina, estratto dal video FINALE) + strato di testo invisibile
import sys,os,re,json,subprocess
sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from scene_piano import *
from slides import slides_di
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'))
def sp(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h)).strip()
def frames_txt(d):
    out=[];t=0.0
    for l in open(d+'/frames.txt').read().split('\n'):
        if l.startswith("file "): fn=l[6:-1]
        elif l.startswith('duration '): out.append((fn.split('/')[-1][:-4],t)); t+=float(l.split()[1])
    return out,t
def fine_slide(fr,tot,si,prefix=''):
    for nm,t in fr:
        if nm.startswith(f's{si+1}_') or nm.startswith(f'{si+1}_'): return t
    return tot
def pagine_parte(P,tl,br):
    """-> lista di (testo, t_assoluto)"""
    L=P1 if P=='P1' else P2; res=[]
    st={n:(t,l) for n,t,l in tl}
    from slides import FU
    for n in L:
        key={'GLOSS':'GL1','VERIFICA':'VF','FINALE':'FIN'}.get(n,n)
        S0,ln=st[key]
        if n in ('SIGLA','FINALE'): continue
        if n=='D0': continue
        if n in PROF_SLIDES:
            pezzo=[p for p in __import__('piano').PEZZI if p[0]==n][0]
            pg=br.pagina('slide.html'); sl=slides_di(pg,pezzo[2],pezzo[3],ARGS[pezzo[1]]); pg.close()
            fr,tot=frames_txt(f'/work/pezzi/{n}')
            for si,cards in enumerate(sl):
                te=fine_slide(fr,tot,si)-0.15
                res.append((ARGS[pezzo[1]]+'. '+' '.join(sp(f['testo']) for f in cards),S0+te))
        elif n.startswith('AP') or n in ('SPIEGONE','GLOSS','COMPITI'):
            if n.startswith('AP'): s=ap_spec(n); items,larg,tit=s['items'],s['larg'],s['titolo']
            elif n=='SPIEGONE': items,larg,tit=spiegone_items(),960,'Ripasso della prima parte'
            elif n=='GLOSS': items,larg,tit=gloss_items(),1330,'Glossario'
            else: items,larg,tit=compiti_items(),1330,'Compiti'
            pg=br.pagina('slide.html'); gr=slides_gruppi(pg,items,larg,tit); pg.close()
            fr,tot=frames_txt(f'/work/kore/{n}')
            for si,idx in enumerate(gr):
                te=fine_slide(fr,tot,si)-0.15
                res.append((tit+'. '+' '.join(sp(items[i]['h']) for i in idx),S0+te))
        elif n=='COVER': res.append(('Fibre sintetiche. '+' '.join(ARGS.values()),S0+ln-0.3))
        elif n[0]=='T' and n[1:].isdigit(): res.append((f'Argomento {n[1:]}. {ARGS[int(n[1:])]}',S0+ln-0.6))
        elif n.startswith('RIPFIN'): res.append(('Ripasso finale. '+' '.join(sp(f) for f in T['RIPFIN'][1:]),S0+ln-0.5))
        elif n.startswith('RIP'): res.append((f'Ripasso. {ARGS[int(n[3:])]}. '+' '.join(sp(f) for f in T[n][1:]),S0+ln-0.5))
        elif n=='MAPFIN':
            tt=inizi('MAPFIN'); ends=[tt[2]-0.3,tt[3]-0.3,tt[4]-0.3,ln-0.5]
            for k in range(4): res.append(('Mappa. '+ARGS[k+1],S0+ends[k]))
        elif n.startswith('MAP'):
            k=int(n[3:]); m=[x for x in json.load(open('/home/user/Lezioni/lavoro/lez07/mappe.json')) if x['id']==k][0]
            res.append(('Mappa. '+m['domanda']+' '+' '.join(sp(T[n][i]) for i in range(1,len(T[n]))),S0+ln-0.5))
        elif n[0]=='Q' and n[1:].isdigit(): res.append((f'Quiz {n[1:]}. {ARGS[int(n[1:])]}. Cinque domande: per continuare serve almeno l\'80%.',S0+ln-0.4))
        elif n=='VERIFICA': res.append(("Verifica di sbarramento. Dodici domande sull'intera lezione. Per superarla serve almeno l'80%.",S0+ln-0.4))
        elif n=='CIN': res.append(('Compiti. Svolgi gli esercizi della lezione.',S0+ln-0.4))
    return res
def pdf(imgs,testi,cover,out):
    W,Hh=landscape(A4); c=canvas.Canvas(out,pagesize=(W,Hh)); c.setTitle('Dispensa · Fibre sintetiche'); h=W*1080/1920; y=(Hh-h)/2
    for k,(im,tx) in enumerate(zip(imgs,testi)):
        c.drawImage(ImageReader(im),0,y,W,h)
        t=c.beginText(20,Hh-30); t.setTextRenderMode(3); t.setFont('Fig',9)
        for l in re.findall(r'.{1,150}(?:\s|$)',tx): t.textLine(l.strip())
        c.drawText(t); c.showPage()
    c.save()
