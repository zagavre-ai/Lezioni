import json,re,fitz,bisect
W='/home/user/w/'
S=json.load(open(W+'prod/sents.json'));A={int(k):v[0] for k,v in json.load(open(W+'prod/align.json')).items()}
K=json.load(open(W+'prod/keep.json'));cuts=K['cuts']
def newt(t):
    return t-sum(min(b,t)-a for a,b in cuts if a<t)
doc=fitz.open(W+'mat/Lezione.2.-.Sartoria.pdf')
# immagini per pagina (escludo logo 364x273 in basso a destra)
PI={}
for pi,pg in enumerate(doc):
    L=[]
    for im in pg.get_images(full=True):
        x=im[0];r=pg.get_image_rects(x)
        pix=fitz.Pixmap(doc,x)
        if pix.width<200 or (pix.width==364 and pix.height in(273,182)):continue
        if pi==33:continue
        for rr in r[:1]:L.append((f'img/p{pi+1:02d}_{x}.png',rr.y0,rr.y1,rr.x0,rr.x1))
    PI[pi+1]=L
cards=[]
for si,(pg,txt) in enumerate(S):
    if si not in A:continue
    pgo=doc[pg-1];key=' '.join(txt.split()[:4])
    r=pgo.search_for(key);y=r[0].y0 if r else None
    img=None
    if y is not None and PI.get(pg):
        best=None
        for f,y0,y1,x0,x1 in PI[pg]:
            d=0 if y0-8<=y<=y1+8 else min(abs(y-y0),abs(y-y1))
            if best is None or d<best[0]:best=(d,f)
        if best[0]<45:img=best[1]
    cards.append({'si':si,'page':pg,'text':txt,'t':A[si],'tn':newt(A[si]),'img':img})
cards.sort(key=lambda c:c['t'])
json.dump(cards,open(W+'prod/cards.json','w'),ensure_ascii=False,indent=0)
print(len(cards),'carte;con immagine',sum(1 for c in cards if c['img']))
for c in cards:
    if c['img']:print(round(c['t']),c['page'],c['img'],c['text'][:50])
