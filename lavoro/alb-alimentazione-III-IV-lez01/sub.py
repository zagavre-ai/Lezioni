# Sottotitoli dal video finale: trascrizione + termini corretti dal materiale della docente. uso: sub.py video.mp4 uscita.vtt
import sys, json, subprocess, os, re
V, OUT = sys.argv[1:3]
base = OUT[:-4]
if not os.path.exists(base + '.json'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-vn','-ac','1','-ar','16000',base+'.16k.wav'],check=True)
    subprocess.run([sys.executable,'/home/user/Lezioni/kit/tools/trascrivi.py',base+'.16k.wav',base],check=True)
segs = json.load(open(base + '.json'))
FIX = [(r'\bAutotrofi\b','autotrofi'),(r'\b[Аа]утотроф\w*','autotrofi'),(r'\banabonnismo\b','anabolismo'),(r'\bAnabolismo\b','anabolismo'),(r'\bIran\b','INRAN'),(r'\bIRAN\b','INRAN'),
 (r'\bMi ?Paf\b','MiPAAF'),(r'\bMIPAF\b','MiPAAF'),(r'\bLarna?\b','LARN'),(r"\bl'ARN\b","i LARN"),(r"\bL'ARN\b","I LARN"),(r'\bLarn\b','LARN'),(r'\bsinu\b','SINU'),(r'\bSinu\b','SINU'),(r'\bCrea\b','CREA'),
 (r'\bOgm\b','OGM'),(r'\bOGM\b','OGM'),(r'\bunesc\w*','UNESCO'),(r'\bUnicef\b','UNICEF'),(r'\bunicef\b','UNICEF'),(r'\bEfsa\b','EFSA'),(r'\bOms\b','OMS'),(r'\bMim\b','MIM'),(r'\bMur\b','MUR'),
 (r'\bkcal\b','kcal'),(r'\bglucidi\b','glucidi'),(r'\bmicronde\b','microonde'),(r'\bgluida\b','guida'),(r'\bLouise Pasteur\b','Louis Pasteur'),(r'\bDenise Papin\b','Denis Papin'),(r'\bDenis Papin\b','Denis Papin')]
def fix(t):
    for a,b in FIX: t = re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
def ts(s):
    h,r=divmod(s,3600); m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
def wrap(t, n=42):
    w=t.split(); L=[]; cur=''
    for x in w:
        if len(cur)+len(x)+1>n and cur: L.append(cur); cur=x
        else: cur=(cur+' '+x).strip()
    if cur: L.append(cur)
    return L
cues=[]
for s in segs:
    t=fix(s['testo'])
    if not t or len(t)<2: continue
    a,b=s['inizio'],s['fine']
    L=wrap(t)
    # blocchi da 2 righe
    ch=[L[i:i+2] for i in range(0,len(L),2)]
    tot=sum(len(' '.join(c)) for c in ch) or 1; x=a
    for c in ch:
        d=(b-a)*len(' '.join(c))/tot
        cues.append((x,min(b,x+d),c)); x+=d
with open(OUT,'w') as f:
    f.write('WEBVTT\n\n')
    for i,(a,b,c) in enumerate(cues):
        if b-a<0.8: b=a+0.8
        f.write(f'{ts(a)} --> {ts(b)}\n'+'\n'.join(c)+'\n\n')
print(OUT,len(cues),'cue')
