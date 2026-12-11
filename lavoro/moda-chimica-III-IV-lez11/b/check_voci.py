import sys,os,json,re,unicodedata,difflib,subprocess
sys.path.insert(0,'.')
import numpy as np,asrlib
from common import W
TEXTS=json.load(open(W+'/testi_voci.json'))
nm=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
names=sys.argv[1:] or sorted(n[:-4] for n in os.listdir(W+'/vox') if n.endswith('.wav'))
rep=[]
for n in names:
    p=f'{W}/vox/{n}.wav'
    if n not in TEXTS or not os.path.exists(p): continue
    ap=p.replace('.wav','.asr.json')
    if not os.path.exists(ap): json.dump(asrlib.words(p),open(ap,'w'),ensure_ascii=False)
    A=json.load(open(ap)); got=nm(' '.join(w for t,w in A)); exp=nm(' '.join(TEXTS[n]))
    r=difflib.SequenceMatcher(None,exp,got).ratio()
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
    edge=float(abs(x[-2400:]).max()); edge0=float(abs(x[:240]).max())
    rep.append((n,round(r,3),round(edge,4),round(edge0,4)))
    print(n,'somiglianza',round(r,3),'bordo finale (50ms)',round(edge,4),'ok' if edge<0.03 else 'TRONCATA?','| inizio',round(edge0,4))
json.dump(rep,open(W+'/cons/check_voci.json','w'))
