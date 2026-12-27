# -*- coding: utf-8 -*-
# Controlla le voci Kore: trascrizione (ASR) confrontata col testo, bordi < 0,03, durata.
import sys,os,json,re,subprocess,difflib
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
import numpy as np
from lib import *
import voci as VO, kore as Kr
OUT=f'{LAV}/out'
def norm(t):
    t=t.lower().replace("’","'")
    return re.findall(r"[a-zàèéìòù0-9']+",t)
def main():
    names=[n for n in VO.V if Kr.find_vox(n)]
    # unisce tutte le voci con 1,5 s di silenzio, una sola trascrizione
    off={};t=0.0;lst=[]
    sil=f'{OUT}/sil15.wav'; sh(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=16000:cl=mono','-t','1.5','-c:a','pcm_s16le',sil])
    parts=[]
    for n in names:
        f=Kr.find_vox(n); w=f'{OUT}/cv_{n}.wav'
        sh(['ffmpeg','-y','-v','error','-i',f,'-ac','1','-ar','16000','-c:a','pcm_s16le',w]); d=dur(w)
        off[n]=(t,t+d); parts+=[w,sil]; t+=d+1.5
    open(f'{OUT}/cv_list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{OUT}/cv_list.txt','-c:a','pcm_s16le',f'{OUT}/cv_all.wav'])
    if not os.path.exists(f'{OUT}/cv_all.json'):
        subprocess.run([sys.executable,'/tmp/claude-0/s/518906046507/scratchpad/w/kit/tools/trascrivi.py',f'{OUT}/cv_all.wav',f'{OUT}/cv_all'],check=True)
    tr=json.load(open(f'{OUT}/cv_all.json'))
    rep=[]
    for n in names:
        a,b=off[n]
        txt=' '.join(s['testo'] for s in tr if a-0.3<=s['inizio']<b)
        w1=norm(VO.V[n]); w2=norm(txt)
        r=difflib.SequenceMatcher(None,w1,w2).ratio()
        diffs=[(op,w1[i1:i2],w2[j1:j2]) for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,w1,w2).get_opcodes() if op!='equal']
        # bordi
        f=Kr.find_vox(n); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{OUT}/v_{n}.wav' if os.path.exists(f'{OUT}/v_{n}.wav') else f,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.0
        e0=float(np.abs(x[:2400]).max()); e1=float(np.abs(x[-2400:]).max())
        rep.append(dict(voce=n,somiglianza=round(r,3),durata=round(b-a,2),bordo_ini=round(e0,4),bordo_fine=round(e1,4),diff=diffs[:12]))
        print(n,round(r,3),'bordi',round(e0,3),round(e1,3),'diff',diffs[:6],flush=True)
    json.dump(rep,open(f'{OUT}/controllo_voci.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
