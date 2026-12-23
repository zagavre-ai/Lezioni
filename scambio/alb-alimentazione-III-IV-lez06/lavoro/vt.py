# Tempi parola per parola di una voce Kore (trascrizione) allineati al testo originale + controllo parola per parola.
import json, re, subprocess, unicodedata, difflib, os
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
NUM={}
def trascrivi(wav):
    out='/tmp/claude-0/s/579334707190/scratchpad/prod/asr/'+os.path.basename(wav).replace('.wav','')
    os.makedirs(os.path.dirname(out),exist_ok=True)
    if not os.path.exists(out+'.json'):
        subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',wav,out],check=True,capture_output=True)
    segs=json.load(open(out+'.json')); W=[]
    for s in segs:
        cur=None
        for t,p in s['parole']:
            if p.startswith(' ') or cur is None:
                if cur: W.append(cur)
                cur=[t,p.strip()]
            else: cur[1]+=p
        if cur: W.append(cur)
    return W
def wordtimes(wav,text):
    """ritorna (tempi per parola del testo, rapporto parole uguali, parole diverse)"""
    asr=trascrivi(wav)
    tw=re.findall(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",text)
    a=[norm(x[1]) for x in asr]; b=[norm(x) for x in tw]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    t=[None]*len(tw); eq=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for k in range(i2-i1): t[j1+k]=asr[i1+k][0]; eq+=1
    # interpola
    last=0.0
    for k in range(len(t)):
        if t[k] is None:
            n=k
            while n<len(t) and t[n] is None: n+=1
            nxt=t[n] if n<len(t) else last+0.3*(n-k)
            for q in range(k,n): t[q]=last+(nxt-last)*(q-k+1)/(n-k+1)
        last=t[k]
    diff=[(' '.join(a[i1:i2]),' '.join(b[j1:j2])) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal']
    return t,eq/max(1,len(tw)),diff,tw
def find(tw,phrase,start=0):
    p=[norm(x) for x in re.findall(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",phrase)]
    n=[norm(x) for x in tw]
    for i in range(start,len(n)-len(p)+1):
        if n[i:i+len(p)]==p: return i
    return None
