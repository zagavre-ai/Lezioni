import sys,re,html as H; sys.path.insert(0,'/tmp/w/build')
from lezione import *
from content import PEZZI
from prof import ARGT
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-SemiBold.ttf'))
def plain(h): return re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>','',h))).strip()
def rp(h,f):
    with Rend() as r: r.png(h,f)
def stills():
    """lista pagine: (png, [testo invisibile])"""
    os.makedirs(W+'/disp',exist_ok=True); P=[]; n=[0]
    def nuova(): n[0]+=1; return f'{W}/disp/p{n[0]:03d}.png'
    if True:
        # copertina
        f=nuova(); 
        render(W+'/sc/cop.html',dict(k=MATERIA.upper(),title=TITOLO,sub='',items=[],TI=[],img=img('IMG_INTRO'),foot=''),0,f,still=3); P.append((f,[MATERIA,TITOLO]))
        order=[('A0',0)]
        for i in range(1,6):
            ps={1:['A1'],2:['A2a','A2b'],3:['A3'],4:['A4'],5:['A5a','A5b','A5c']}[i]
            order+=[(p,i) for p in ps]
        for pid,arg in order:
            p=PEZZI[pid]
            for tit,kw,cards in p['slides']:
                f=nuova(); k=(f'0{p["arg"]} · {ARGT[p["arg"]]}' if p['arg'] else 'INTRODUZIONE').upper()
                rp(slide(k,tit,[c[0] for c in cards],on=None,kw=kw,pag=n[0],foot_on=False,prof=False),f)
                P.append((f,[k,tit]+[plain(c[0]) for c in cards]+['Parole chiave: '+', '.join(kw)]))
            # dopo l'ultimo pezzo di ogni argomento: mappa e ripasso
            last={1:'A1',2:'A2b',3:'A3',4:'A4',5:'A5c'}.get(arg)
            if pid==last:
                m={1:'M1',2:'M2',3:'M3',5:'M4'}.get(arg)
                if m:
                    f=nuova(); mp=MAPS[m]; ns=max(x['s'] for nd_ in mp['nodes'] for x in nd_['lines'])+1
                    render(W+'/sc/map.html',dict(k=mp['k'],nodes=mp['nodes'],edges=mp['edges'],T=[[i,i+.5] for i in range(ns)]),0,f,still=ns+2); P.append((f,[mp['k']]+[plain(x['x']) for nd_ in mp['nodes'] for x in nd_['lines']]))
                f=nuova(); render(W+'/sc/blue.html',dict(label='RIPASSO',title=ARGOMENTI[arg-1],lines=V[f'S{arg}'],T=[0]*len(V[f'S{arg}']),foot=''),0,f,still=3); P.append((f,['Ripasso',ARGOMENTI[arg-1]]+V[f'S{arg}']))
        # glossario
        f=nuova(); h=''
        for i,c in enumerate(V['GL1'][1:]):
            term,_,df=c.partition(': '); x=60+(i%3)*620; y=130+(i//3)*270
            h+=box(x,y,600,250,f'<div style="font:800 34px Bri;color:#2060AF;margin-bottom:8px">{term}</div><div style="font-size:28px">{df}</div>',0,'#F4F6FA','#CBD5E1',fs=28)
        render(W+'/sc/an.html',dict(k='GLOSSARIO',title='',cap=['']*10,html=h,T=[[0,1]]*10,foot='',nocap=True),0,f,still=3); P.append((f,['Glossario']+V['GL1'][1:]))
        f=nuova(); render(W+'/sc/blue.html',dict(label='RIEPILOGO FINALE',title='Ricapitoliamo la lezione',lines=V['RF1'][1:],T=[0]*5,foot='',small=70),0,f,still=3); P.append((f,['Riepilogo finale']+V['RF1'][1:]))
        f=nuova(); mp=MAPS['MF']; render(W+'/sc/map.html',dict(k=mp['k'],nodes=mp['nodes'],edges=mp['edges'],T=[[i,i+.5] for i in range(6)]),0,f,still=8); P.append((f,[mp['k']]+[plain(x['x']) for nd_ in mp['nodes'] for x in nd_['lines']]))
    return P
def pdf(pagine,out,start=1):
    from reportlab.lib.utils import ImageReader
    Wp,Hp=landscape(A4); c=canvas.Canvas(out,pagesize=(Wp,Hp)); c.setTitle(TITOLO); c.setAuthor('Centro Studi Telesio')
    for k,(png,txts) in enumerate(pagine):
        h=Wp*9/16; y=Hp-h-6
        c.drawImage(ImageReader(png),0,y,Wp,h)
        t=c.beginText(20,y+h-30); t.setFont('Fig',8); t.setTextRenderMode(3)
        for l in txts: t.textLine(l.encode('latin-1','replace').decode('latin-1'))
        c.drawText(t)
        c.setFillColorRGB(0.125,0.376,0.686); c.setFont('Fig',9); c.drawString(20,14,MATERIA); c.drawRightString(Wp-20,14,f'Pagina {k+start}')
        c.showPage()
    c.save()
if __name__=='__main__':
    P=stills(); pdf(P,W+'/Dispensa.pdf')
    # PDF mappe: copertina con MAPPE + mappe
    mp=[(png,t) for png,t in P if t and ('MAPPA' in t[0])]
    f=W+'/disp/cm.png'; render(W+'/sc/cop.html',dict(k='MAPPE<br>'.replace('<br>',' · ')+MATERIA.upper(),title=TITOLO,sub='',items=[],TI=[],img=img('IMG_INTRO'),foot=''),0,f,still=3)
    pdf([(f,['MAPPE',MATERIA,TITOLO])]+mp,W+'/Mappe.pdf'); print(len(P),len(mp))
