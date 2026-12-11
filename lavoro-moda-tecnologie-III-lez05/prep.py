import json, numpy as np, subprocess, os, re, sys
sys.path.insert(0,'.')
R='/tmp/claude-0/s/025261202947/scratchpad/lez05'
SRC=f'{R}/Lezione.5.-.Tessitura.pt.2.mp4'
SR=48000; FPS=30
seg=json.load(open(f'{R}/trasc.json'))
def fr(t): return int(round(t*FPS))
# 1) audio originale e ripulito (solo filtro dei bassi e riduzione leggera del rumore)
if not os.path.exists(f'{R}/prof_orig.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-vn','-ac','1','-ar','48000','-c:a','pcm_s16le',f'{R}/prof_orig.wav'],check=True)
if not os.path.exists(f'{R}/prof_clean.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{R}/prof_orig.wav','-af','highpass=f=70,afftdn=nr=6:nf=-45','-c:a','pcm_s16le',f'{R}/prof_clean.wav'],check=True)
# 2) pause tra frasi oltre 1,2 s -> 0,6 s
def parola0(s): return s['parole'][0][0] if s.get('parole') else s['inizio']
gaps=[]  # (g0,g1) in secondi sorgente, solo tra due frasi
for a,b in zip(seg,seg[1:]):
    g0,g1=a['fine'],b['inizio']
    if g1-g0>1.2 and re.search(r'[.?!]\s*$',a['testo']) and re.match(r'\W*[A-ZÀ-Ü0-9]',b['testo']): gaps.append((g0,g1))
json.dump(gaps,open(f'{R}/gaps.json','w'))
print(len(gaps),'pause accorciate', sum(g1-g0-0.6 for g0,g1 in gaps),'s risparmiati')
