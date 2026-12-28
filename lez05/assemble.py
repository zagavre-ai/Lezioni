import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import pieces
def lufs(wav):
    m=sh(['ffmpeg','-v','info','-i',wav,'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],False).stderr
    j=json.loads(m[m.rfind('{'):m.rfind('}')+1]); return j
def level_prof(nm):
    """porta l'audio del docente a -16 LUFS (guadagno lineare) -> wav del pezzo sostituito (una volta)"""
    M=man(); p=M[nm]; a=p['audio']
    if p.get('lev'): return
    j=lufs(a); g=-16-float(j['input_i'])
    o=a.replace('.wav','_lev.wav')
    sh(['ffmpeg','-y','-v','error','-i',a,'-af','volume=%.2fdB,alimiter=limit=0.89:level=disabled'%g,'-c:a','pcm_s16le',o])
    os.replace(o,a); p['lev']=round(g,2); reg(nm,**p)
def build_part(name,order,out):
    """order = lista di nomi di pezzi (senza TR); inserisce le transizioni; scrive timeline"""
    seq=[]; k=0; M=man()
    for i,n in enumerate(order):
        seq.append(n)
        if i+1<len(order):
            k+=1; seq.append(pieces.tr(n,order[i+1],(1000 if name=='Part1' else 2000)+k))
            M=man()
    # timeline
    t=0; tl=[]
    for n in seq:
        p=M[n]; tl.append([n,round(t,3),round(p['dur'],3)]); t+=p['dur']
    json.dump(tl,open(out+'_timeline_raw.json','w'))
    vl=out+'_v.txt'; al=out+'_a.txt'
    open(vl,'w').write(''.join("file '%s'\n"%M[n]['video'] for n in seq))
    open(al,'w').write(''.join("file '%s'\n"%M[n]['audio'] for n in seq))
    return seq,tl,t
