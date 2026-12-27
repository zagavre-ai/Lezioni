import json,textwrap,subprocess,re,sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
from PIL import Image
P='/home/user/lez02/p3/';O=P+'out/'
tl=json.load(open(P+'timeline_P3_raw.json'));st={n:t for n,t,l in tl};du={n:l for n,t,l in tl}
cards=json.load(open('cards_P3.json'));T=json.load(open('titles_P3.json'));Q=json.load(open('quiz_P3.json'))
V={r['nome']:r['testo'] for r in json.load(open('testi_voci.json'))}
CT=json.load(open(P+'compiti.json'));TT=json.load(open(P+'COMPITI_tempi.json'))
ARGS=['C1','C2','C3','C4','C5']
def ts(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{t%60:06.3f}"
def vd(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',P+f'vox/{n}.wav'],capture_output=True,text=True).stdout)
cues=[]
def add(t0,t1,text):
    L=textwrap.wrap(text,42);bl=['\n'.join(L[i:i+2]) for i in range(0,len(L),2)]
    w=[len(b) for b in bl];tot=sum(w);t=t0
    for b,x in zip(bl,w):
        d=(t1-t0)*x/tot;cues.append((t,t+d-0.05,b));t+=d
add(st['SP']+0.8,st['SP']+0.8+vd('P3_SPIEGONE'),V['P3_SPIEGONE'])
for i,k in enumerate(ARGS,1):
    for c in cards[k]['cards']: add(st[f'D{i}']+c['t0'],st[f'D{i}']+c['t1'],c['testo'])
    add(st[f'AN{i}']+0.8,st[f'AN{i}']+0.8+vd(f'P3_{k}_APPROF'),V[f'P3_{k}_APPROF'])
    add(st[f'P{i}']+3.4,st[f'P{i}']+3.4+vd(f'P3_{k}_RIPASSO'),V[f'P3_{k}_RIPASSO'])
add(st['GL']+0.8,st['GL']+0.8+vd('P3_GLOSSARIO'),V['P3_GLOSSARIO'])
add(st['RF']+0.8,st['RF']+0.8+vd('P3_RIPASSO_FINALE'),V['P3_RIPASSO_FINALE'])
add(st['VER']+1.0,st['VER']+1.0+vd('P3_VERIFICA'),V['P3_VERIFICA'])
for j,e in enumerate(CT['esercizi']):
    add(st['CP']+0.6+TT[j]['inizio_s'],st['CP']+0.6+TT[j]['fine_s'],['Primo','Secondo','Terzo','Quarto','Quinto'][j]+' compito. '+e['testo'])
add(st['CPF']+0.8,st['CPF']+0.8+vd('P3_COMPITI_FINE'),V['P3_COMPITI_FINE'])
cues.sort()
out=['WEBVTT','']
for a,b,t in cues: out+=[f"{ts(a)} --> {ts(b)}",t,'']
open(O+'Tecnologie_Lez2_Parte3.vtt','w').write('\n'.join(out));print(len(cues),'blocchi')
json.dump([[n,round(t,3),round(l,3)] for n,t,l in tl],open(O+'timeline_Parte3.json','w'))
# tabella tagli
tab=[]
for i,k in enumerate(ARGS,1):
    cs=cards[k]['cards'];a=cs[0];b=cs[-1];s=st[f'D{i}']
    tab.append([f'D{i}',round(s+a['t0'],2),' '.join(a['testo'].split()[:8]),round(s+b['t1'],2),' '.join(b['testo'].split()[-8:]),'sì' if re.search(r'[.?!]$',b['testo']) else 'NO'])
json.dump(tab,open(O+'tabella_tagli_Parte3.json','w'),ensure_ascii=False)
for r in tab: print(r)
sch={"materia":"Tecnologie dei materiali e dei processi produttivi e organizzativi della moda","titolo":"Preparazione, parte II · Parte 3","durata_s":round(sum(du.values()),1),"argomenti":[],"quiz":{k:Q[k] for k in ['Q1','Q2','Q3','Q4','Q5']},"verifica":Q['VERIFICA'],"verifica_s":round(st['VER'],3),"compiti_s":round(st['CI'],3),"glossario_s":round(st['GL'],3),"ripasso_finale_s":round(st['RF'],3)}
for i,k in enumerate(ARGS,1): sch['argomenti'].append({"n":i,"titolo":T[k],"inizio_s":round(st[f'T{i}'],3),"quiz_s":round(st[f'Q{i}'],3)})
json.dump(sch,open(O+'scheda_pubblicazione_Parte3.json','w'),ensure_ascii=False,indent=1)
def txt(q):
    L=[]
    for k in ['Q1','Q2','Q3','Q4','Q5','VERIFICA']:
        L.append(q[k]['title'])
        for n,x in enumerate(q[k]['items'],1):
            L.append(f"{n}. {x['p']}");L.append(f"  [V] {x['a']}");L+= [f"  [ ] {w}" for w in x['w']]
    return '\n'.join(L)
open(O+'quiz_Parte3.txt','w').write(txt(Q))
cp=dict(CT);cp['titolo']='Preparazione, parte II';json.dump(cp,open(O+'compiti.json','w'),ensure_ascii=False,indent=1)
