import json
C=json.load(open('cards.json')); P=json.load(open('pezzi.json'))
C={int(k):v for k,v in C.items()}
# correzioni manuali dei tempi
for i in (2,3,4,5,6,7,8,9,10,12,17,18,20,21,22):
    seg_first={2:22.05,3:221.0,4:334.34,5:495.4,6:591.5,7:632.5,8:692.77,9:860.1,10:912.5,12:1225.67,17:1595.14,18:1761.0,20:1944.0,21:2045.5,22:2108.9}[i]
    C[i]['cards'][0]['t']=min(C[i]['cards'][0]['t'],seg_first)
c21=C[21]['cards']; c21[1]['t']=2071.4; c21[2]['t']=2076.7; c21[3]['t']=2082.7; c21[4]['t']=2093.9
TIT={2:"La storia dei popoli islamici",3:"Eleganza, copricapo e calzature",4:"Le vesti femminili",5:"La corte imperiale",6:"Le armature storiche",7:"L'influenza sulla moda contemporanea",
8:"La Cina e la dinastia Song",9:"Il Chao-Fu",10:"Il Fu Tou e l'abbigliamento femminile",11:"Le dinastie Yuan e Ming",12:"Le sopravvesti Ming e l'Europa",13:"I ruoli sociali e gli abiti cerimoniali",
14:"Gli abiti della cultura cinese",15:"Abiti femminili della dinastia Song",17:"Il Giappone: periodi Muromachi ed Edo",18:"Il kimono",19:"Le parti del kimono",20:"Nobiltà, samurai e accessori",21:"Furisode e uchikake",22:"L'influenza sulla moda contemporanea"}
MODE={2:'side',3:'below',4:'side',5:'below',6:'side',7:'side',8:'side',9:'side',10:'side',11:'side',12:'none',13:'side',14:'full',15:'full',17:'none',18:'side',19:'side',20:'side',21:'side',22:'side'}
IMGS={2:['img_s2_0.jpg'],3:['img_s3_0.png','img_s3_1.png','img_s3_2.png'],4:['img_s4_0.jpg'],5:['img_s5_0.jpg'],6:['img_s6_0.png','img_s6_1.png'],7:['img_s7_0.jpg'],8:['img_s8_0.jpg'],9:['img_s9_0.jpg'],10:['img_s10_0.jpg'],11:['img_s11_0.jpg'],12:[],13:['img_s13_0.png','img_s13_1.png'],14:['img_s14_0.jpg'],15:['img_s15_0.jpg'],17:[],18:['img_s18_0.png'],19:['img_s19_0.jpg'],20:['img_s20_0.jpg','img_s20_1.png'],21:['img_s21_0.jpg'],22:['img_s22_0.jpg']}
BUD={'side':(380,3),'below':(330,2),'none':(700,3)}
# intervalli di slide per i pezzi
SL=[(2,22),(3,221),(4,333),(5,495),(6,589),(7,632),(8,692),(9,860),(10,912),(11,1048),(12,1224),(13,1410),(14,1513),(15,1562),(17,1595),(18,1759),(19,1884),(20,1932),(21,2043),(22,2108)]
def kw(i):
    out=[]
    for k in C[i]['kw'] if i in C else []:
        k=k.strip().strip(',.;')
        if 2<len(k)<=26 and k.lower() not in [x.lower() for x in out] and not k[0].islower() or (2<len(k)<=26 and k.lower() not in [x.lower() for x in out]): out.append(k)
    return out[:5]
PL=[]
for nome,v in P.items():
    a,b=v['start'],v['fine']
    # carte nel pezzo
    items=[]
    for i in sorted(C):
        for c in C[i]['cards']:
            if a-0.3<=c['t']<b-0.5: items.append((i,c['t'],c['testo']))
    items.sort(key=lambda x:x[1])
    chunks=[]
    for i,t,tx in items:
        bud,mx=BUD[MODE[i]]
        if chunks and chunks[-1]['slide']==i and len(chunks[-1]['cards'])<mx and sum(len(x[1]) for x in chunks[-1]['cards'])+len(tx)<=bud: chunks[-1]['cards'].append((t,tx))
        else: chunks.append(dict(slide=i,cards=[(t,tx)]))
    # slide solo immagine
    for i,t0 in SL:
        if MODE[i]=='full' and a-0.3<=t0<b: chunks.append(dict(slide=i,cards=[(t0,'')]))
    chunks.sort(key=lambda c:c['cards'][0][0])
    for c in chunks: c['kw']=kw(c['slide']) 
    PL.append(dict(pezzo=nome,start=a,fine=b,chunks=chunks))
    print(nome,len(chunks))
json.dump(dict(PL=PL,TIT=TIT,MODE=MODE,IMGS=IMGS),open('piano_prof.json','w'),ensure_ascii=False,indent=1)
