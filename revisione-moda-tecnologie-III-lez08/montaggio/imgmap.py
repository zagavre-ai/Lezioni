import re,json,unicodedata
from PIL import Image
M='/home/user/work/mat'
x=open(M+'/px/lez.xml',encoding='utf8').read()
def nz(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',s)
F=json.load(open(M+'/frasi.json'))
FN=[nz(f['testo']) for f in F]
pages=re.split(r'<page number="(\d+)"[^>]*>',x)[1:]
out=[];cur=0
for pn,body in zip(pages[0::2],pages[1::2]):
    pn=int(pn)
    imgs=[(int(m[0])+min(0,int(m[3])),int(m[1]),int(m[2]),m[4]) for m in re.findall(r'<image top="(-?\d+)" left="(-?\d+)" width="(-?\d+)" height="(-?\d+)" src="([^"]+)"',body)]
    terms=[(int(t),int(l),re.sub('<[^>]+>','',b).strip()) for t,l,b in re.findall(r'<text top="(\d+)" left="(\d+)"[^>]*><b>([^<]+)</b></text>',body)]
    terms=[t for t in terms if len(nz(t[2]))>=4]
    for top,left,w,src in imgs:
        p=M+'/'+src
        im=Image.open(p)
        if (im.width,im.height)==(364,273) or im.height<100 or im.width<250: continue
        # termine precedente più vicino
        cand=[t for t in terms if top-30<=t[0]<=top+250] or [t for t in terms if t[0]<=top+70]
        if not cand: cand=terms[:1]
        if not cand: print("senza termine pag",pn,src);continue
        # il termine più basso sopra l'immagine
        t=min(cand,key=lambda t:abs(t[0]-top)) if any(top-30<=c[0]<=top+250 for c in cand) else max(cand,key=lambda t:t[0])
        out.append({'pag':pn,'img':p,'w':im.width,'h':im.height,'term':t[2],'top':top})
# tempo: prima frase >= cursore che contiene il termine
res=[]
for o in out:
    k=nz(o['term']);found=None
    for i in range(cur,len(F)):
        if k in FN[i]: found=i;break
    if found is None:
        for i in range(0,len(F)):
            if k in FN[i]: found=i;break
    o['frase']=found
    if found is not None: cur=max(cur,found)
    res.append(o)
json.dump(res,open(M+'/imgmap.json','w'),ensure_ascii=False,indent=0)
for o in res:print(o['pag'],o['w'],o['h'],o['term'][:22],o['frase'],F[o['frase']]['t0'] if o['frase'] is not None else None)
