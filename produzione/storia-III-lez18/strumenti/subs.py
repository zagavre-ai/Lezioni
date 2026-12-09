#!/usr/bin/env python3
# Sottotitoli .vtt dal VIDEO FINALE: trascrizione di tutto l'audio finale, termini corretti dal materiale del docente.
# uso: python3 subs.py video_finale.mp4 uscita.vtt
import sys, os, json, re, subprocess
V,OUT=sys.argv[1:3]
base=OUT[:-4]+'_asr'
if not os.path.exists(base+'.json'):
    subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',V,base],check=True,env=dict(os.environ,TELESIO_ASR='/tmp/asr'))
segs=json.load(open(base+'.json'))
FIX=[(r'\bGalile[oi] Gal+[ae]i\b|\bGalileo Gallai\b|\bGalileo Galile[io]\b','Galileo Galilei'),(r'\b[Mm]alleus [Mm]alific\w+\b','Malleus Maleficarum'),(r'\bDescart\w*\b|\bDecart\w*\b','Descartes'),(r'\bCartesi\w*\b','Cartesio'),
     (r'\bNewton\b|\bNiuton\b','Newton'),(r'\bLincei\b|\bLincei\b','Lincei'),(r'\b[Cc]rusca\b','Crusca'),(r'\bCogito,? ergo sum\b','Cogito, ergo sum'),(r'\bCopernic\w*\b','Copernico'),(r'\bKeplero\b|\bCheplero\b','Keplero'),
     (r'\b[Pp]rovince [Uu]nite\b','Province Unite'),(r'\b[Gg]uerra dei [Tt]rent.anni\b','guerra dei Trent\'anni'),(r'\bArcetri\b','Arcetri'),(r'\b[Ss]ant.[Uu]ffizio\b','Sant\'Uffizio'),
     (r'\bTrento\b','Trento'),(r'\benclosures?\b|\bEnclosures?\b','enclosures'),(r'\bproto-?capitalismo\b','protocapitalismo')]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return t
def ts(s):
    h,r=divmod(s,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
cues=[]
for s in segs:
    # parole dai token (un token che inizia con spazio apre una parola)
    W=[]
    for t,tok in s['parole']:
        if tok.startswith(' ') or not W: W.append([t,tok.strip(),t])
        else: W[-1][1]+=tok;W[-1][2]=t
    if not W: continue
    cur=[];
    def flush(end):
        global cur
        if not cur: return
        txt=re.sub(r'\s*(\.\.\.|…)\s*$','',fix(' '.join(w[1] for w in cur)))
        a=cur[0][0];cues.append([a,max(end,a+0.4),txt]);cur=[]
    for i,w in enumerate(W):
        cur.append(w)
        n=len(' '.join(x[1] for x in cur));nxt=W[i+1][0] if i+1<len(W) else s['fine']
        brk=(n>=60 and re.search(r'[.,;:?!]$',w[1])) or n>=80 or (w[0]-cur[0][0]>5.5)
        if brk or i==len(W)-1: flush(min(nxt,w[0]+2.5) if i+1<len(W) else s['fine'])
# aggancio dell'inizio dei blocchi all'attacco reale della voce (stesso criterio del controllo finale)
import numpy as np
SR=8000
x8=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
e=np.convolve(x8**2,np.ones(400)/400,'same');thr=np.percentile(e,60)
for c in cues:
    i0=int(max(0,c[0]-0.8)*SR);seg=e[i0:int((c[0]+0.8)*SR)]
    if len(seg) and seg[:int(0.5*SR)].mean()<thr*0.5:
        on=int(np.argmax(seg>thr));t=i0/SR+on/SR
        if abs(t-c[0])<=0.8: c[0]=t
cues.sort()
# evita sovrapposizioni
for i in range(len(cues)-1):
    if cues[i][1]>cues[i+1][0]-0.02: cues[i][1]=cues[i+1][0]-0.02
def wrap(t):
    if len(t)<=42: return t
    mid=len(t)//2;sp=[m.start() for m in re.finditer(' ',t)];k=min(sp,key=lambda x:abs(x-mid));return t[:k]+'\n'+t[k+1:]
with open(OUT,'w') as f:
    f.write('WEBVTT\n\n')
    for i,(a,b,t) in enumerate(cues,1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{wrap(t)}\n\n')
print('cue',len(cues),OUT)
