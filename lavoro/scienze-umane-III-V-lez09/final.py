import sys, os, json, re, subprocess
sys.path.insert(0,'/home/user/work/b')
from eng import *
from align import *
from slides import *
TL=json.load(open(B+'/timeline_raw.json'))
VT={v['nome']:v['testo'] for v in json.load(open(B+'/testi_voci.json'))}
OUTD=B+'/consegna'; os.makedirs(OUTD,exist_ok=True)
NOME='Scienze_umane_Lez9_Parte1_1080p.mp4'
FIX=[('Obes','Hobbes'),('Hobes','Hobbes'),('Obbes','Hobbes'),('Hobs','Hobbes'),('Wright Mills','Wright Mills'),('Comte','Comte'),('Weber','Weber'),('pòlis','pòlis'),('polis','pòlis'),('baciale','baciale'),('A valutatività','a-valutatività'),('a valutatività','a-valutatività'),('avalutatività','a-valutatività'),('valutabilità','a-valutatività'),('Positivism','Positivism')]
def fmt(t):
    h,r=divmod(t,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
def cues_from_text(text,t0,ts,D):
    """frasi -> cue; ts tempi relativi delle frasi"""
    S=sentences(text);out=[]
    for k,(s,i) in enumerate(S):
        a=t0+ts[k]; b=t0+(ts[k+1] if k+1<len(S) else D)
        parts=[s]
        if len(s)>84:
            parts=re.split(r'(?<=,)\s+',s); merged=[]
            for p in parts:
                if merged and len(merged[-1])+len(p)<80: merged[-1]+=' '+p
                else: merged.append(p)
            parts=merged
        tot=sum(len(p) for p in parts); x=a
        for p in parts:
            y=x+(b-a)*len(p)/tot; out.append((x,y-0.05,p)); x=y
    return out
def wrap(p):
    if len(p)<=42: return p
    w=p.split(); l1='';
    for k,x in enumerate(w):
        if len(l1)+len(x)>44 and k>0: return l1.strip()+'\n'+' '.join(w[k:])
        l1+=x+' '
    return p
def subs():
    P=json.load(open(B+'/piani.json'))
    src=json.load(open(W+'/tr/lez9.json')); src=src['segmenti'] if isinstance(src,dict) else src
    cues=[]
    scen={('D0' if n=='P0' else n):(t,l) for n,t,l in TL}
    VM={'C0_copertina':('W0_BENVENUTO',1.0),'C2_argomenti':('W1_ARGOMENTI',0.9),'Z1_glossario':('Z1_GLOSSARIO',1.8),'Z2_ripasso':('Z2_RIPASSO',1.8),'Z3_mappafinale':('Z3_MAPPAFINALE',0.8),'VERIFICA':('Z4_VERIFICA',2.6),'Z5_compiti':('Z5_COMPITI',1.0)}
    for k in (1,2,3,4):
        VM[f'AP{k}']=(f'A{k}_APPROF',0.8);VM[f'M{k}']=(f'A{k}_MAPPA',0.8);VM[f'P{k}_pillola']=(f'A{k}_PILLOLA',1.8)
    for n,(vn,lead) in VM.items():
        if n not in scen: continue
        t,l=scen[n];text=VT[vn];S=sentences(text)
        ts,D,real=char_times(vn,text,[i for _,i in S])
        cues+=cues_from_text(text,t+lead,ts,D)
    # prof: trascrizione sorgente, tempi spostati sul video finale
    for nome,key in (('D0','P0'),('D1','T1'),('D2','T2'),('D3','T3'),('D4','T4')):
        a,b=P[key]; t0=scen[nome][0]
        for s in src:
            if s['fine']<a or s['inizio']>b: continue
            txt=s['testo']
            for x,y in FIX: txt=txt.replace(x,y)
            txt=re.sub(r'\s+',' ',txt).strip()
            if len(txt)<2: continue
            ca=max(a,s['inizio'])-a+t0; cb=min(b,s['fine'])-a+t0
            if cb-ca<0.3: continue
            # spezza in cue da max 84 caratteri
            parts=re.split(r'(?<=[.,;:?!])\s+',txt); m=[]
            for p in parts:
                if m and len(m[-1])+len(p)<80: m[-1]+=' '+p
                else: m.append(p)
            tot=sum(len(p) for p in m); x=ca
            for p in m:
                y=x+(cb-ca)*len(p)/tot; cues.append((x,y-0.05,p)); x=y
    cues.sort()
    with open(OUTD+'/'+NOME.replace('.mp4','.vtt'),'w') as f:
        f.write('WEBVTT\n\n')
        for i,(a,b,p) in enumerate(cues,1): f.write(f'{i}\n{fmt(a)} --> {fmt(b)}\n{wrap(p)}\n\n')
    print('vtt',len(cues))
def jsons():
    tl=[[n,t,l] for n,t,l in TL]
    names={'P0':'D0'}
    tl=[[names.get(n,n),t,l] for n,t,l in tl]
    json.dump(tl,open(OUTD+'/timeline_Parte1.json','w'),indent=1)
    st={n:t for n,t,l in tl}
    Q=json.load(open(B+'/quiz_argomenti.json'))
    args=[{'n':k,'titolo':ARGS[k-1],'inizio_s':st[f'T{k}'],'quiz_s':st[f'Q{k}']} for k in (1,2,3,4)]
    V=json.load(open(B+'/verifica.json'))
    dv=dur(OUTD+'/'+NOME)
    sch={'materia':'Scienze umane','titolo':'La sociologia: la scienza della società · Parte 1','durata_s':round(dv,2),'argomenti':args,'quiz':Q,
         't_verifica':st['VERIFICA'],'t_compiti':st['Z5a_compiti_intro'],'verifica':V}
    json.dump(sch,open(OUTD+'/scheda_pubblicazione_Parte1.json','w'),ensure_ascii=False,indent=1)
    json.dump({'titolo':'Compiti · La sociologia: la scienza della società','esercizi':[{'testo':t} for t in __import__('build').COMPITI]},open(OUTD+'/compiti.json','w'),ensure_ascii=False,indent=1)
    json.dump(Q,open(OUTD+'/quiz_argomenti.json','w'),ensure_ascii=False,indent=1); json.dump(V,open(OUTD+'/verifica.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    step=sys.argv[1]
    if step=='subs': subs()
    if step=='json': jsons()
