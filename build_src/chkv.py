import sys,difflib,json;sys.path.insert(0,'.')
import prod
from voci import V
out={}
for n in V:
    if n.startswith('B_SP') and n!='B_SPIEGONE': continue
    import os
    if not os.path.exists(f'{prod.VOXD}/{n}.wav'): print('MANCA',n); continue
    W=prod.asr_words(n); got=[w for _,w in W]; exp=[prod.norm(x) for x in V[n].split() if prod.norm(x)]
    sm=difflib.SequenceMatcher(None,exp,got,autojunk=False)
    diffs=[(tag,' '.join(exp[i1:i2]),' '.join(got[j1:j2])) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal']
    out[n]=(round(sm.ratio(),3),diffs); print(n,round(sm.ratio(),3),prod.dur_of(f'{prod.VOXD}/{n}.wav'))
json.dump(out,open('chkv.json','w'),ensure_ascii=False,indent=0)
