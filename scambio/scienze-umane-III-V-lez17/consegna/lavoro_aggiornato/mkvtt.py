import json,re,sys
sys.path.insert(0,'/home/user/w/b')
OUT='/home/user/w/out/'
tl={n:(t,l) for n,t,l in json.load(open(OUT+'timeline_Parte1.json'))}
TXT={x['nome']:x['testo'] for x in json.load(open('/home/user/w/voci/testi_voci.json'))}
NUM={'milleottocentoquarantotto':'1848','millenovecentonovantacinque':'1995','millenovecentocinquantasette':'1957','millenovecentoventinove':'1929','duemilaotto':'2008','millenovecentoquarantacinque':'1945','millenovecentonovantadue':'1992','duemiladiciotto':'2018','duemilatrenta':'2030','Covid diciannove':'Covid-19','Agenda duemilatrenta':'Agenda 2030'}
FIX=[(r'Ambattimento','Abbattimento'),(r'barere','barriere'),(r'[Ss]tandarizzazione','standardizzazione'),(r"dell'eta\b","dell'età"),(r'comunità economica europea','Comunità Economica Europea'),(r'Comunità Eco\b','Comunità Economica Europea'),(r'\be commerce\b','e-commerce'),(r'World Trade Organization','World Trade Organization'),(r'Partito Comunista','partito comunista'),(r'Wall street','Wall Street'),(r'\bEBM\b','IBM'),(r'pipolare','bipolare'),(r'Glokalization\.?','glocalizzazione.'),(r'\bGeorg\b','George'),(r'skill based technological\.?\s*Tecnological change, scusate, ','skill-biased technological change, '),(r'Trollform','troll farm'),(r'the Elon Musk\.?','Elon Musk.'),(r'Rasuring and Frenchuring','Reshoring e friendshoring'),(r'Rasuring','Reshoring'),(r'slobalization','slowbalization'),(r'Zigmut Ba\b','Zygmunt Bauman'),(r'Zigmund Baumann|Sigmund Baumann|Sigmund Bauman','Zygmunt Bauman'),(r'Ron Robertson','Roland Robertson'),(r'Frédéri Bastiat','Frédéric Bastiat'),(r'Nosotros\.?',''),(r'\bBasic D\.\s*',''),(r'Frandsharing','friendshoring'),(r'milleottocentoquarantotto','1848'),(r'millenovecinquant sette|millenovecentosessantasette','1957'),(r'millonovecinquant sette','1957'),(r'millonovecinque','1957'),(r'millenovecentoscinquantasi','1957'),(r'millenovecento','1900'),(r'\bGUC\b','GVC'),(r'Stevia','stevia'),(r'Visegrad','Visegrád'),(r'Glokalization','glocalizzazione')]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    for a,b in NUM.items(): t=t.replace(a,b)
    return re.sub(r'\s+',' ',t).strip()
def ts(s):
    h=int(s//3600);m=int(s%3600//60);x=s%60
    return f'{h:02d}:{m:02d}:{x:06.3f}'
def chunks(text,t0,t1,maxc=84):
    w=text.split();parts=[];cur=[]
    for x in w:
        if sum(len(y)+1 for y in cur)+len(x)>maxc and cur: parts.append(cur);cur=[]
        cur.append(x)
        if x[-1:] in '.?!' and sum(len(y)+1 for y in cur)>40: parts.append(cur);cur=[]
    if cur: parts.append(cur)
    tot=sum(len(' '.join(p)) for p in parts) or 1;out=[];t=t0
    for p in parts:
        s=' '.join(p);d=(t1-t0)*len(s)/tot;out.append((t,t+d,s));t+=d
    return out
def wrap(s):
    if len(s)<=42: return s
    w=s.split();best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]);m=max(len(a),len(b))
        if best is None or m<best[0]: best=(m,a+'\n'+b)
    return best[1]
cues=[]
asr=json.load(open('/home/user/w/trasc.json'))
for k,pn in (('INTRO','INTRO'),('T1','P1'),('T2','P2'),('T3','P3'),('T4','P4'),('T5','P5')):
    meta=json.load(open(OUT+f'P_{k}.json'));iv=meta['intervalli'];t0p=tl[pn][0]
    def mp(t):
        off=0
        for x,y in iv:
            if t<x: return off
            if t<=y: return off+t-x
            off+=y-x
        return off
    a=iv[0][0];b=iv[-1][1]
    for s in asr:
        if s['inizio']>=a-0.01 and s['fine']<=b+0.2:
            tx=fix(s['testo'])
            if not tx or len(tx)<2: continue
            ps,pe=t0p+mp(s['inizio']),t0p+mp(s['fine'])
            if pe-ps<1.0: pe=ps+1.0
            cues+=chunks(tx,ps,pe)
VO=[('COVER','COPERTINA',0.6),('ARGOMENTI','ARGOMENTI',0.6)]+[(f'AP{i}',f'A{i}_APPROF',0.5) for i in range(1,6)]+[('MAP1','M1',0.6),('MAP2','M2',0.6),('GLOSS','GLOSSARIO',0.5),('RF','RF',0.9)]+[(f'R{i}',f'R{i}',0.9) for i in range(1,6)]
for pn,vn,off in VO:
    segs=json.load(open(f'/home/user/w/vox/{vn}.json'));t0p=tl[pn][0]
    full=TXT[vn].replace('Ripasso. ','') if pn.startswith('R') and pn!='RF' else TXT[vn]
    for a,b in NUM.items(): full=full.replace(a,b)
    # tempi dalla trascrizione della voce, testo dal copione
    ve=segs[0]['inizio'];vf=segs[-1]['fine']
    cues+=chunks(full,t0p+off+ve,t0p+off+vf)
# compiti
ct=json.load(open('/home/user/w/vox/COMPITI_tempi.json'));t0p=tl['COMPITI'][0]
import run_all as R
for i,(c,txt) in enumerate(zip(ct,R.CO[:4])):
    cues+=chunks(re.sub(r'\s+',' ',txt),t0p+0.6+c['inizio_s'],t0p+0.6+c['fine_s'],maxc=84)
cues.sort()
# niente sovrapposizioni
res=[]
for i,(a,b,s) in enumerate(cues):
    if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
    if b-a>0.2: res.append((a,b,s))
with open(sys.argv[1],'w') as f:
    f.write('WEBVTT\n\n')
    for a,b,s in res: f.write(f'{ts(a)} --> {ts(b)}\n{wrap(s)}\n\n')
print(len(res),'cue')
