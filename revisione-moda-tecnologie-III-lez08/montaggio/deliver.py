import sys,os,json,re
sys.path.insert(0,'/home/user/work/build')
from lib import *
import openpyxl
M=W+'/mat';D=OUT+'/consegna';os.makedirs(D,exist_ok=True)
TL=json.load(open(OUT+'/timeline_Parte1.json'));off={n:t for n,t,l in TL}
PC=json.load(open(M+'/pieces.json'));S=json.load(open(M+'/card_frasi.json'))
q=json.load(open(W+'/lavoro/moda-tecnologie-III-lez08/quiz.json'))
QA={}
for a in q['argomenti']:
    QA[f"Q{a['n']}"]={'title':f"Quiz {a['n']} · {a['titolo']}",'items':[{'p':d['d'],'a':d['giusta'],'w':d['sbagliate'],'ref':d['spiegazione']} for d in a['domande']]}
json.dump(QA,open(D+'/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
# verifica da xlsx
ws=openpyxl.load_workbook(M+'/lez.xlsx').active;items=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if not r[0] or not r[1]:continue
    items.append({'p':str(r[0]).strip(),'a':str(r[1]).strip(),'w':[str(x).strip() for x in r[2:7] if x]})
json.dump({'titolo':'Verifica finale','soglia':0.8,'items':items},open(D+'/verifica_sbarramento.json','w'),ensure_ascii=False,indent=1)
print('verifica',len(items),'domande')
# VTT
def tc(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f'{h:02d}:{m:02d}:{s:06.3f}'
cues=[]
def blocchi(txt,a,b):
    w=txt.split();L=[];cur=''
    for x in w:
        if len(cur)+len(x)+1>40 and cur:L.append(cur);cur=x
        else:cur=(cur+' '+x).strip()
    if cur:L.append(cur)
    B=[L[i:i+2] for i in range(0,len(L),2)];tot=sum(len(' '.join(x)) for x in B);t=a
    for x in B:
        d=(b-a)*len(' '.join(x))/tot;cues.append((t,t+d-0.05,'\n'.join(x)));t+=d
def mpf(R_):
    def mp(t):
        acc=0
        for a,b in R_:
            if t<a:return acc
            if t<=b:return acc+t-a
            acc+=b-a
        return acc
    return mp
for i,p in enumerate(PC):
    n=f'P{p["arg"]}.{p["part"]}';o=off[n];mp=mpf(p['ranges'])
    for x in S[p['s0']:p['s1']]:
        a=o+mp(x['t0']);b=o+mp(min(x['t1'],p['b']))
        if b-a>0.4: blocchi(x['testo'],a,b)
TT={x['nome']:x['testo'] for x in json.load(open(W+'/scambio/moda-tecnologie-III-lez08/testi_voci.json'))}
def kore(n,voce,lead):
    d=dur(f'{W}/scambio/moda-tecnologie-III-lez08/vox/{voce}.wav');t=TT[voce]
    t=re.sub(r'^(Lo sapevi\?|Ricapitoliamo\.)\s*','',t)
    sents=[x for x in re.split(r'(?<=[.?!])\s+',t) if x]
    tot=sum(len(x) for x in sents);c=0
    for x in sents:
        a=off[n]+lead+d*c/tot;c+=len(x);b=off[n]+lead+d*c/tot;blocchi(x,a,b-0.05)
kore('COP','L8_BEN',0.9)
for k in range(1,8):
    kore(f'A{k}',f'L8_A{k}',1.4)
    kore(f'R{k}',f'L8_R{k}',3.6)
kore('GL','L8_GL',1.2);kore('RF','L8_RFIN',1.2)
TT['L8_COMPITI']=TT['L8_COMPITI'].replace('cento grammi al metro quadrato','100 g/m²')
kore('CP','L8_COMPITI',1.0)
cues.sort()
with open(D+'/Tecnologie_Lez8_Parte1_1080p.vtt','w') as f:
    f.write('WEBVTT\n\n')
    for a,b,t in cues:f.write(f'{tc(a)} --> {tc(max(b,a+0.4))}\n{t}\n\n')
print('cue',len(cues))
# compiti.json
C=json.load(open(W+'/scambio/moda-tecnologie-III-lez08/compiti.json'))
json.dump({'titolo':'Compiti','esercizi':[{'testo':x['testo'].replace('2 100𝑔/𝑚','100 g/m²')} for x in C['esercizi']]},open(D+'/compiti.json','w'),ensure_ascii=False,indent=1)
