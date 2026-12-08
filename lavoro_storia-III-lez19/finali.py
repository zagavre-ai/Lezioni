import json,os,re,subprocess,sys,glob,numpy as np
sys.path.insert(0,'.')
import sub,kore
N=int(sys.argv[1]); OUT='out'; V=f'{OUT}/Storia_Lez19_Parte{N}_1080p.mp4'; C='../consegna'
os.makedirs(C,exist_ok=True)
TL=json.load(open(f'{OUT}/timeline_Parte{N}.json'))
MAPD={'D0':'DINTRO','D1':'DA1a','D2':'DA1b','D3':'DA1c','D4':'DA2','D5':'DA3a','D6':'DA3b'}
KV={'B':('BENVENUTO',0.8),'T1':('T1',0.8),'T2':('T2',0.8),'T3':('T3',0.8),'AP1':('A1',1.0),'AP2':('A2',1.0),'AP3':('A3',1.0),'AP4':('A4',1.0),'M1':('M1',0.8),'M2':('M2',0.8),'M3':('M3',0.8),
 'R1':('R1',0.9),'R2':('R2',0.9),'R3':('R3',0.9),'Q1':('QV',1.8),'Q2':('QV',1.8),'Q3':('QV',1.8),'SP':('SPIEGONE',1.0),'GL':('GLOSSARIO',1.0),'RF':('RF',1.0),'MF':('MF',0.8),'VER':('VER',1.8),'COMPITI':('COMPITI',0.8)}
# 1) sottotitoli: docente (termini corretti) + voce narrante
cues=[]
vt=f'{C}/Storia_Lez19_Parte{N}_1080p.vtt'
n=sub.vtt(TL,MAPD,vt)
extra=[]
for nm,t0,d in TL:
    if nm in KV:
        vn,off=KV[nm]; dv=kore.dur_voce(vn)
        for a,b,t in kore.tempi_frasi(vn,off,dv): extra.append((t0+a,t0+b,t))
body=open(vt).read().split('\n\n')[1:]
allc=[]
for b in body:
    L=b.strip().split('\n')
    if len(L)>=3:
        m=re.match(r'(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+)',L[1]); f=lambda h,mm,s:int(h)*3600+int(mm)*60+float(s)
        allc.append((f(*m.groups()[:3]),f(*m.groups()[3:]),'\n'.join(L[2:])))
allc+= [(a,b,t) for a,b,t in extra]
allc.sort()
with open(vt,'w') as o:
    o.write('WEBVTT\n\n')
    for i,(a,b,t) in enumerate(allc): o.write(f'{i+1}\n{sub.ts(a)} --> {sub.ts(b)}\n{t}\n\n')
print('sottotitoli',len(allc))
# 2) timeline + scheda
json.dump(TL,open(f'{C}/timeline_Parte{N}.json','w'),indent=1)
subprocess.run(['python3','/home/user/Lezioni/kit/tools/scheda_da_timeline.py',V,f'{C}/timeline_Parte{N}.json','../scambio/quiz_argomenti.json',f"L'EUROPA DEL SEICENTO E LA GUERRA DEI TRENT'ANNI · Parte {N}",f'{C}/scheda_pubblicazione_Parte{N}.json','Storia III'],check=False)
# 3) scatto jingle dei quiz
SR=8000
def rd(f,ss=None,d=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',str(ss),'-t',str(d)] if ss is not None else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
ref=rd('/home/user/Lezioni/kit/suoni/quiz.wav')[:SR*2]; righe=[]
for nm,t,l in TL:
    if nm.startswith('Q'):
        s=t-1.0; x=rd(V,s,4.5); c=np.correlate(x,ref,'valid'); k=int(np.argmax(c)); sc=s+k/SR-(t+0.5); righe.append(f'{nm} atteso {t+0.5:.3f} scarto {sc:+.3f} '+('OK' if abs(sc)<=0.05 else 'DA CORREGGERE'))
open(f'{C}/jingle_Parte{N}.txt','w').write('\n'.join(righe)); print('\n'.join(righe))
