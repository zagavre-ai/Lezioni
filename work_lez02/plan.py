import json,re,math,subprocess,numpy as np
W='/home/user/w/'
exec(open(W+'prod/prep.py').read().split("doc=fitz.open")[0])  # newt
cards=json.load(open(W+'prod/cards.json'))
MAT='Laboratori tecnologici ed esercitazioni'
MAT_B='Tecnico Sistema Moda · III-IV anno'
B=[0,19.87,467.97,656.77,889.67,1464.77,1706.57,2108.27,2391.47,2936.37,3798.97,4312.5]
TIT=['Il ciclo del lavoro sartoriale','Quanto tessuto serve','Stabilizzare il tessuto','Piegatura e piazzamento','Taglio e imbastitura','Gli elementi del capo','Mercerie e finiture','La cucitura a mano','La macchina per cucire','Lo stiro e la scheda anagrafica']
# confini nuovi, rifiniti sul minimo di energia del parlato pulito
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',W+'prof_clean.mkv','-vn','-ac','1','-f','s16le','-ar','8000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def refine(t):
    best=(9,t)
    for c in np.arange(t-0.8,t+0.8,0.05):
        a=int(c*8000);seg=x[a:a+800]
        if len(seg)<800:continue
        e=float(np.sqrt((seg**2).mean()))
        if e<best[0]:best=(e,c)
    return round(float(best[1]),2)
NB=[0.0]+[refine(newt(b)) for b in B[1:-1]]+[round(len(x)/8000,2)]
print('confini nuovi',NB)
# vincoli carta: altezza stimata
def lines(txt,cpl):return max(1,math.ceil(len(txt)/cpl))
def height(c,w):  # w px
    cpl=(w-66)/19.5
    return lines(c['text'],cpl)*60+44+18
for c in cards:
    k=max(i for i in range(10) if c['t']>=B[i+1]-0.01) if c['t']>=B[1] else -1
args=[[] for _ in range(10)]
for c in cards:
    for i in range(10):
        if B[i+1]-0.01<=c['t']<B[i+2]-0.01:args[i].append(c);break
# diagrammi vettoriali
for c in cards:
    if c['page']==8 and 'piegatur' in c['text'].lower() and not any(d.get('wide') for d in cards):c['wide']='img/diag_piegatura.svg'
for c in cards:
    if c['page']==10 and 'cintura' in c['text'].lower() and not any(d.get('wide')==d_ for d in cards for d_ in ['img/diag_cintura.svg']):c['wide']='img/diag_cintura.svg'
slides=[]
for i,cs in enumerate(args):
    cur=[];hs=0;sl=[]
    for c in cs:
        has=any(q.get('img') for q in cur) or c.get('img')
        w=880 if has else 1340
        h=sum(height(q,w) for q in cur)+height(c,w)
        lim=860 if not c.get('wide') else 430
        wide=c.get('wide') or any(q.get('wide') for q in cur)
        if wide:lim=440
        if cur and (len(cur)>=3 or h>lim or (c.get('wide') and cur)):
            sl.append(cur);cur=[]
        cur.append(c)
    if cur:sl.append(cur)
    slides.append(sl)
# tempi slide (nuovi, relativi all'inizio del pezzo D)
D=[]
for i,sl in enumerate(slides):
    t0=NB[i+1];t1=NB[i+2]
    L=[]
    for j,cs in enumerate(sl):
        s=t0 if j==0 else max(t0,cs[0]['tn']-0.35)
        e=t1 if j+1==len(sl) else max(t0,sl[j+1][0]['tn']-0.35)
        L.append({'start':round(s-t0,3),'end':round(e-t0,3),'cards':[{'t':round(c['tn']-s,3),'text':c['text'],'img':c.get('img'),'wide':c.get('wide'),'page':c['page']} for c in cs]})
    D.append({'arg':i+1,'titolo':TIT[i],'t0':t0,'t1':t1,'slides':L})
    print(i+1,'slide',len(L),'durata',round(t1-t0),'max slide',max(round(s['end']-s['start']) for s in L))
json.dump({'NB':NB,'D':D,'MAT':MAT,'MAT_B':MAT_B,'TIT':TIT},open(W+'prod/plan.json','w'),ensure_ascii=False)
