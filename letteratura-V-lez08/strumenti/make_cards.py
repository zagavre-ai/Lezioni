import sys,json,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08/build')
import lines as L
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/home/user/Lezioni/kit/caratteri/'
PW,PH=1350,624          # pannello, posto a (60,352)
OX,OY=60,352
CARD_X0,CARD_X1=80-OX,1380-OX   # card 80..1380
CARD_Y0=372-OY
MAXH=528                # altezza max contenuto
def t(h):return int(h[0]*60+float(h[1]))
def T(s):
    m,x=s.split(':');return int(m)*60+float(x)
# chunk: (inizio, [(img,a,b),...], pagina)
CH=[
 ('i6',None,34),
 (T('15:28.4'),[('image11',1,7)],35),(T('15:46.3'),[('image11',8,14)],35),
 (T('16:14.4'),[('image12',1,7)],36),
 (T('16:58.3'),[('image14',1,10)],38),
 (T('17:25.0'),[('image15',1,7)],39),(T('17:42.7'),[('image15',8,14)],39),
 (T('17:57.4'),[('image16',1,6)],40),
 ('i7',None,41),
 (T('20:54.8'),[('image19',1,7)],42),(T('21:05.4'),[('image19',8,15)],42),(T('21:16.8'),[('image19',16,24)],42),
 (T('21:28.8'),[('image20',1,4),('image21',1,4)],43),
 (T('21:39.4'),[('image21',5,11)],44),
 (T('21:49.2'),[('image21',12,15),('image22',1,2)],44),
 (T('21:56.6'),[('image22',3,8)],45),(T('22:04.5'),[('image22',9,15)],45),
 (T('22:14.6'),[('image22',16,16),('image23',1,5)],45),
 (T('22:25.0'),[('image24',1,6)],47),(T('22:37.6'),[('image24',7,13)],47),
 (T('22:47.0'),[('image25',1,7)],48),(T('22:58.6'),[('image25',8,14)],48),
 (T('23:05.8'),[('image26',1,5)],49),(T('23:15.1'),[('image26',6,10)],49),
 (T('23:22.9'),[('image27',1,4),('image28',1,4)],50),
 (T('23:35.0'),[('image28',5,10)],51),
 (T('23:43.2'),[('image28',10,12),('image29',1,4)],51),
 (T('23:51.4'),[('image29',5,11)],52),
]
def piece(name,a,b):
    bs=L.bands(name,gap=2)
    bs=[x for x in bs if x[1]-x[0]>8 or True]
    # scarta artefatti sottili (<6 px) isolati
    bs2=[];
    for s,e in bs:
        if e-s<6 and bs2 and s-bs2[-1][1]<40: bs2[-1]=(bs2[-1][0],e)
        elif e-s<6: continue
        else: bs2.append((s,e))
    bs=bs2
    x0,x1,_,_=L.RECT[name]
    im=Image.open(L.M+name+'.jpg').convert('RGB')
    y0=max(0,bs[a-1][0]-5);y1=bs[b-1][1]+4
    c=im.crop((x0,y0,x1,y1))
    ga=np.asarray(c.convert('L'))
    def lrun(r):
        m=0;c=0
        for v in r:
            c=c+1 if v else 0
            m=max(m,c)
        return m
    rr=np.array([i for i in range(ga.shape[0]) if (ga[i]<215).sum()>200 and lrun(ga[i]<215)>150],dtype=int)
    if len(rr):
        arr=np.asarray(c).copy()
        for yy in rr:arr[max(0,yy-1):yy+2,:,:]=255
        c=Image.fromarray(arr)
    g=np.asarray(c.convert('L'))
    ink=g<150
    # rientro del testo: moda dei bordi sinistri per riga
    lefts=[]
    for s,e in bs[a-1:b]:
        r=ink[s-y0:e-y0+1]
        xs=np.where(r.any(0))[0]
        if len(xs):lefts.append(xs[0])
    lefts=np.array(lefts);ind=int(np.bincount((lefts//6)).argmax()*6)
    xs=np.where(ink.any(0))[0]
    return c,ind,xs[0],xs[-1]
def compose(srcs):
    ps=[piece(*s) for s in srcs]
    # allinea il rientro
    minleft=min(ind-xl for c,ind,xl,xr in ps)  # quanto serve a sinistra rispetto all'indent
    W=0;
    sh=[]
    for c,ind,xl,xr in ps:
        left=ind-xl  # px a sinistra dell'indent
        W=max(W,left+(xr-ind)+4)
    Wt=max(left_ for left_ in [p[1]-p[2] for p in ps])+max(p[3]-p[1] for p in ps)+8
    Lmax=max(p[1]-p[2] for p in ps)
    H=sum(p[0].height for p in ps)+30*(len(ps)-1)
    out=Image.new('RGB',(Lmax+max(p[3]-p[1] for p in ps)+8,H),'white')
    y=0
    for c,ind,xl,xr in ps:
        out.paste(c.crop((xl,0,xr+1,c.height)),(Lmax-(ind-xl),y));y+=c.height+30
    return out
def shadowed_card(content,cw=CARD_X1-CARD_X0,pad=26):
    P=Image.new('RGB',(PW,PH),'white')
    h=content.height+2*pad
    h=max(h,150)
    sh=Image.new('L',(PW,PH),0);d=ImageDraw.Draw(sh)
    d.rounded_rectangle((CARD_X0,CARD_Y0+10,CARD_X1,CARD_Y0+h+10),16,fill=70)
    sh=sh.filter(ImageFilter.GaussianBlur(14))
    grey=Image.new('RGB',(PW,PH),(120,128,145))
    P=Image.composite(grey,P,sh)
    d=ImageDraw.Draw(P)
    d.rounded_rectangle((CARD_X0,CARD_Y0,CARD_X1,CARD_Y0+h),16,fill='white',outline=(255,230,0),width=4)
    P.paste(content,(CARD_X0+(cw-content.width)//2,CARD_Y0+pad))
    return P
def verse_card(srcs):
    c=compose(srcs)
    s=min(1.1,MAXH/c.height,(CARD_X1-CARD_X0-80)/c.width)
    assert s>=0.9,(srcs,s,c.size)
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2))
    c=c.point(lambda v:min(255,int(v*255/236)))
    return shadowed_card(c),s
# ---- schede introduttive (testo vero) ----
def wrap(d,txt,font,maxw):
    out=[];cur=''
    for w in txt.split():
        tt=(cur+' '+w).strip()
        if d.textlength(tt,font=font)<=maxw:cur=tt
        else:out.append(cur);cur=w
    out.append(cur);return out
BLU=(11,21,48);TEL=(32,96,175)
def intro_card(titolo,sub,par,metro,temi):
    fr=ImageFont.truetype(F+'Figtree-Regular.ttf',32);fb=ImageFont.truetype(F+'Figtree-Bold.ttf',32)
    ft=ImageFont.truetype(F+'BricolageGrotesque-ExtraBold.ttf',44);fs=ImageFont.truetype(F+'Figtree-Medium.ttf',30)
    fh=ImageFont.truetype(F+'Figtree-Bold.ttf',30)
    W=1210
    tmp=Image.new('RGB',(W,2000),'white');d=ImageDraw.Draw(tmp)
    y=0
    d.text((0,y),titolo,font=ft,fill=TEL);y+=56
    d.text((0,y),sub,font=fs,fill=BLU);y+=50
    for ln in wrap(d,par,fr,W):d.text((0,y),ln,font=fr,fill=BLU);y+=41
    y+=10
    lm=wrap(d,'METRO '+metro,fr,W)
    for i,ln in enumerate(lm):
        if i==0:
            d.text((0,y),'METRO',font=fb,fill=TEL);x=d.textlength('METRO ',font=fb);d.text((x,y),ln[6:],font=fr,fill=BLU)
        else:d.text((0,y),ln,font=fr,fill=BLU)
        y+=41
    y+=10
    d.text((0,y),'TEMI PRINCIPALI',font=fh,fill=(160,120,10));y+=41
    for tm in temi:
        ls=wrap(d,tm,fr,W-40)
        d.rectangle((0,y+14,14,y+28),fill=(200,160,20))
        for ln in ls:d.text((36,y),ln,font=fr,fill=BLU);y+=41
    return tmp.crop((0,0,W,y+4))
INT={
 'i6':intro_card('La sera fiesolana','da Alcyone',
  "La poesia fu scritta nel giugno del 1899, quando d’Annunzio abitava nella villa della Capponcina, sui colli di Fiesole presso Firenze; fu pubblicata nel novembre dello stesso anno nella “Nuova Antologia”, poi raccolta nel terzo libro delle Laudi (1904).",
  "tre strofe di quattordici versi liberi (in prevalenza endecasillabi, novenari, settenari, quinari) inframezzate da “riprese” di tre versi liberi.",
  ['la personificazione della sera','la musicalità del verso','sensualità e liturgia']),
 'i7':intro_card('La pioggia nel pineto','da Alcyone',
  "Anche questa poesia, composta nell’estate del 1902 o in quella del 1903, è esemplare della straordinaria abilità di d’Annunzio nelle scelte metriche e lessicali presenti in Alcyone. L’ambientazione è Marina di Pisa e la destinataria è Eleonora Duse.",
  "quattro strofe di trentadue versi liberi (ternari, quinari, senari, settenari, ottonari, novenari), con irregolare ricorrere di rime e di assonanze.",
  ['la trasformazione della poesia in musica','la corrispondenza tra la parola poetica e l’essenza segreta delle cose','l’intima fusione tra essere umano e natura','il richiamo di una vita oltreumana']),
}
def foot(n):
    im=Image.new('RGB',(PW,PH),'white')  # non usato
    return n
if __name__=='__main__':
    import os
    os.makedirs('/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08/cards',exist_ok=True)
    meta=[]
    for i,(t0,srcs,pg) in enumerate(CH):
        if srcs is None:
            c=INT[t0];print(t0,c.size)
            card=shadowed_card(c,pad=24);s=1
            if c.height+48>MAXH+30:print('ALTO!',c.height)
        else:
            card,s=verse_card(srcs)
        fn=f'cards/c{i:02d}.png';card.save('/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08/'+fn)
        meta.append((t0,fn,pg,round(s,2)))
        print(i,t0,pg,round(s,2),srcs)
    json.dump(meta,open('/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08/cards/meta.json','w'))
