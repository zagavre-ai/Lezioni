import sys,os,json,re;sys.path.insert(0,'/home/user/w/lib')
from plan import *
from covers import cover
from maps import MAPS,fit,draw_node,connector,COL
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D='/home/user/w/out/';TMP=WK+'pdf/';os.makedirs(TMP,exist_ok=True)
pdfmetrics.registerFont(TTFont('Fig',FD+'Figtree-Regular.ttf'))
P=clean_pages();seen={};pages=[]
nextp=2
for T in TOPICS:
    for w in T['win']:
        cards=P[w[2]]['cards']
        if w[3] is not None:cards=[cards[i] for i in w[3]]
        gi=pack([c['t'] for c in cards]);idx=0
        for gk,g in enumerate(gi):
            key=(w[2],tuple(w[3]) if w[3] else None,gk)
            if key not in seen:
                seen[key]=nextp
                im=frame_white('%02d · %s'%(T['n'],T['nome']),P[w[2]]['titolo'],nextp,None,prof=False)
                intro=cards[idx]['intro'];y=330
                if intro:ImageDraw.Draw(im).text((80,y-6),intro,font=FM(30),fill=MUTE);y+=44
                for c in g:y+=draw_card(im,80,y,1760,c,'plain')+22
                f=TMP+'p%02d.png'%nextp;im.convert('RGB').save(f)
                pages.append((f,[P[w[2]]['titolo']]+g));nextp+=1
            idx+=len(g)
def A4pdf(path,items):
    c=canvas.Canvas(path,pagesize=landscape(A4));W_,H_=landscape(A4)
    for f,texts in items:
        c.drawImage(f,0,(H_-W_*9/16)/2,W_,W_*9/16)
        t=c.beginText(20,H_-40);t.setTextRenderMode(3);t.setFont('Fig',9)
        for x in texts:
            for l in re.findall(r'.{1,120}(?:\s|$)',x):t.textLine(l.strip())
        c.drawText(t);c.showPage()
    c.save()
cv=cover(False).convert('RGB');cv.save(TMP+'cover.png')
A4pdf(D+'Scienze_umane_Lez12_dispensa_A4.pdf',[(TMP+'cover.png',['Scienze umane','NORME, ISTITUZIONI, DEVIANZE E CONTROLLO','Argomenti']+['%d. %s'%(i+1,a) for i,a in enumerate(__import__('covers').ARGS)])]+pages)
# mappe
def static_map(n,nome):
    q,nodes=MAPS[n];N,mw=fit(nodes)
    im=frame_white('Mappa · %s'%nome,None,0,None,prof=False);d=ImageDraw.Draw(im)
    d.text((80,200),q,font=BR(52),fill=NAVY);d.rounded_rectangle((80,276,165,282),3,fill=BLUE)
    used=sorted({v['kind'] for v in N.values()},key=lambda k:list(COL).index(k))
    items=[(COL[k][0],COL[k][1],COL[k][2]) for k in used];wt=[56+int(FM(24).getlength(l))+30 for _,_,l in items];x=1840-sum(wt)
    for (fl,ed,lab),w in zip(items,wt):
        d.rounded_rectangle((x,152,x+34,180),6,fill=fl,outline=ed,width=3);d.text((x+46,150),lab,font=FM(24),fill=NAVY);x+=w
    for v in N.values():
        if v['par']:
            c,box=connector(N,v);im.alpha_composite(c,(box[0],box[1]))
    for v in N.values():
        a=draw_node(v,False);im.alpha_composite(a,(int(v['cx']-a.width/2),int(v['y']-20)))
    return im,q,[v['text'] for v in N.values()]
ARG=__import__('covers').ARGS
mp=[]
# cover MAPPE
cm=cover(False)
d=ImageDraw.Draw(cm);d.rounded_rectangle((80,150,400,190),8,fill=YEL);spaced(d,(100,153),'MAPPE',FB(30),NAVY,8)
cm.convert('RGB').save(TMP+'cover_mappe.png');mp.append((TMP+'cover_mappe.png',['MAPPE','Scienze umane','NORME, ISTITUZIONI, DEVIANZE E CONTROLLO']))
for n in range(1,7):
    im,q,tx=static_map(n,ARG[n-1]);f=TMP+'m%d.png'%n;im.convert('RGB').save(f);mp.append((f,[q]+tx))
A4pdf(D+'Scienze_umane_Lez12_MAPPE_A4.pdf',mp)
print(len(pages)+1,'pagine dispensa',len(mp),'pagine mappe')
