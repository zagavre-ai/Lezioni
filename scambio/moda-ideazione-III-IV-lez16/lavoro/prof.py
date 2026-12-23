# -*- coding: utf-8 -*-
import json,re,subprocess,os,sys
sys.path.insert(0,'/work/build')
from contenuti import *
from grafica import *
from playwright.sync_api import sync_playwright
B='/work/build'; O='/work/out'; os.makedirs(O+'/st',exist_ok=True); os.makedirs(O+'/pz',exist_ok=True)
segs=json.load(open('/work/trasc.json')); S=json.load(open(B+'/sents_t.json')); P=json.load(open(B+'/piani.json'))
def parole(i):
    out=[];cur=None
    for t,p in segs[i]['parole']:
        if p.startswith(' ') or cur is None:
            cur=[float(t),p.strip()];out.append(cur)
        else: cur[1]+=p
    return out
def tword(i,key):
    for t,w in parole(i):
        if key in w.lower(): return t
DROP={6,8,10,14,17,34,55,75,81,84}
OVR={29:530.0,21:381.5,54:1034.3,68:1518.5,69:1526.8,74:1633.1,76:1662.2,85:1849.2,83:1813.7,44:tword(99,'accessori'),46:tword(101,'acconc'),45:tword(101,'scarp')}
KEY={1:["Barocco","ellissi","chiaroscuro","Controriforma","Caravaggio"],2:["linea ovale","velluto cesellato","peluche","mazzolino fiorito","motivo a S"],3:["casacca","giustacuore","goletta","cravatta","parrucca"],4:["busto (giuppone)","guardinfante","zimarra","mantò","nei finti"],5:["poste","maneghetti","Maria Farnese","Francesco I d'Este","coccarde"],6:["modello spagnolo","modello olandese","modello francese","pellegrina","mantò"],7:["veste unica","maniche gonfie","calze rosse","à la cadenette","polsini inamidati"],8:["giuppone di seta","casacca di sghembo","mantello","brache stratagliate","rose di pizzo"],9:["gorgiera","guardinfante","raso rosso","berretta di perle","lunghe vesti"],10:["rhingrave","cannoni","colletto di cuoio","marsina","faciole"]}
# immagini: (file, tempo sorgente in cui la prof ne parla)  'W:' = acquerello della master
IMG={
1:[("W:IMG_T1_satelliti",20.2),("W:IMG_T1_colonnato",41.9),("W:IMG_T1_chiaroscuro",184.1)],
2:[("W:IMG_T2_ovale",198.9),("s03_0",217.3),("s03_1",236.6),("s04_0",335.7),("s04_1",354.5),("s04_2",369.9)],
3:[("W:IMG_T3_gentiluomo",407.6),("s05_0",430.7),("s05_1",530.0),("s06_2",591.8)],
4:[("s07_0",686.0),("W:IMG_T4_guardinfante",776.1),("s07_1",852.2)],
5:[("s08_2",886.5),("s09_4",951.7),("s09_2",971.0),("s09_3",979.1),("s10_2",1001.5),("s11_1",1091.4),("s11_2",1100.0)],
6:[("s12_2",1137.2),("s12_3",1165.0),("s13_0",1207.0)],
7:[("s13_1",1290.8),("s14_2",1304.3),("s15_2",1350.0),("s13_2",1388.4),("s15_3",1409.7),("s16_2",1477.4)],
8:[("s16_3",1518.5),("s17_2",1612.5)],
9:[("s18_2",1701.5),("s19_2",1813.7),("W:IMG_T9_gorgiera",1849.2)],
10:[("s20_2",1884.9),("s20_3",1920.7)],
}
def imgpath(n):
    if n.startswith('W:'):
        p=f'/work/vox_img/{n[2:]}.png'
        if not os.path.exists(p): mk_segnaposto(p,n[2:])
        return p
    return f'/work/imgp/{n}.png'
def mk_segnaposto(p,nome):
    from PIL import Image,ImageDraw,ImageFont
    os.makedirs(os.path.dirname(p),exist_ok=True)
    im=Image.new('RGB',(900,1100),'#FDFBF5');d=ImageDraw.Draw(im);d.rectangle((20,20,880,1080),outline='#CBD5E1',width=6)
    f=ImageFont.truetype('/root/.fonts/Figtree-Bold.ttf',46);d.text((60,500),'ACQUERELLO IN ARRIVO',font=f,fill='#2060AF');d.text((60,570),nome,font=f,fill='#94A3B8');im.save(p)
def html_runs(runs):
    h=''
    for t,b in runs:
        t=re.sub(r'\s+',' ',t)
        h+=f'<b>{t}</b>' if b and t.strip() else t
    h=h.strip()
    h=re.sub(r'^(<b>)?\s*([a-zà-ù])',lambda m:(m.group(1) or '')+m.group(2).upper(),h)
    h=re.sub(r'[;:]$','.',h)
    h=re.sub(r'\.\s*(</b>)?$',lambda m:'.'+(m.group(1) or ''),h)
    if not re.search(r'[.?!](</b>)?$',h): h+='.'
    return h
def cards_topic(n):
    t0,t1=P[str(n)]['t0'],P[str(n)]['t1']; cs=[]
    if n==1:
        cs.append(dict(t=1.5,h="La lezione tratterà l'evoluzione dell'arte e dell'abbigliamento barocco in Italia durante il Seicento, esaminando le caratteristiche e le <b>influenze straniere</b> sulla moda <b>maschile</b>, <b>femminile</b> e <b>infantile</b> dell'epoca.",idx=-1))
    for i,s in enumerate(S):
        if i in DROP: continue
        t=OVR.get(i,s['t'])
        if t0<=t<t1: cs.append(dict(t=t,h=html_runs(s['runs']),idx=i))
    cs.sort(key=lambda c:c['t'])
    # tempi distinti: almeno 2.5 s tra card
    for a,b in zip(cs,cs[1:]):
        if b['t']<a['t']+2.0: b['t']=a['t']+2.0
    return cs
def out_time(n,t):   # tempo sorgente -> tempo nel pezzo
    acc=0
    for a,b in P[str(n)]['iv']:
        if t<a: return acc
        if t<=b: return acc+(t-a)
        acc+=b-a
    return acc
