# controlla ogni voce Kore: bordi, trascrizione, confronto col testo, e scrive vox/NOME.al.json (tempi parole)
import json,os,re,subprocess,sys,difflib,unicodedata
import numpy as np
sys.path.insert(0,'.')
TV={x['nome']:x['testo'] for x in json.load(open('../scambio/testi_voci.json'))}
def norm(s): return re.sub(r"[^a-z0-9' ]"," ",''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).split()
def rd(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
res={}
for n in (sys.argv[1:] or sorted(TV)):
    f=f'vox/{n}.wav'
    if not os.path.exists(f): print(n,'MANCA'); continue
    x=rd(f); e0=float(abs(x[:2400]).max()); e1=float(abs(x[-2400:]).max())
    j=f'vox/{n}.tr.json'
    if not os.path.exists(j):
        subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',f,f'vox/{n}.tr'],capture_output=True)
    S=json.load(open(j)); W=[];txt=[]
    for s in S:
        txt.append(s['testo']); cur=None
        for t,p in s['parole']:
            if p.startswith(' ') or cur is None:
                if cur: W.append((cur[0],cur[1]))
                cur=[t,p.strip()]
            else: cur[1]+=p
        if cur: W.append((cur[0],cur[1]))
    a=norm(TV[n]); b=norm(' '.join(txt)); r=difflib.SequenceMatcher(None,a,b).ratio()
    diff=[(o,' '.join(a[i1:i2]),' '.join(b[j1:j2])) for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b).get_opcodes() if o!='equal']
    json.dump(dict(words=W,fine=len(x)/48000),open(f'vox/{n}.al.json','w'))
    res[n]=dict(durata=round(len(x)/48000,2),bordo_ini=round(e0,3),bordo_fine=round(e1,3),somiglianza=round(r,3),diff=diff[:8])
    print(n,res[n]['durata'],'bordi',res[n]['bordo_ini'],res[n]['bordo_fine'],'sim',res[n]['somiglianza'],'BORDO!' if e1>=0.03 or e0>=0.03 else '',flush=True)
json.dump(res,open('vox/_controllo.json','w'),ensure_ascii=False,indent=1)
