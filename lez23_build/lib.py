import json, re, subprocess, math, os
FPS=30
def fr(t): return round(t*FPS)/FPS
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
TV={x['nome']:x['testo'] for x in json.load(open('/home/user/Lezioni/scambio/scienze-umane-III-V-lez23/testi_voci.json'))}
def sentences(txt):
    return [s.strip() for s in re.split(r'(?<=[.?!])\s+(?=[A-ZÈÉ«"])',txt) if s.strip()]
def tok(s): return re.findall(r"\w+",s.lower())
def cues(name):
    """frasi dello script con tempi (voce): [(t_inizio, t_fine, frase)] ricavati dalla trascrizione della voce"""
    S=json.load(open(f'trv/{name}.json'))
    W=[(t,w) for s in S for t,w in s['parole']]
    # parole intere: ricomposizione dei sotto-token (inizio parola = token che comincia con spazio)
    words=[];
    for t,w in W:
        if w.startswith(' ') or not words: words.append([t,w.strip()])
        else: words[-1][1]+=w
    sent=sentences(TV[name]); ns=[len(tok(x)) for x in sent]; tot=sum(ns); nt=len(words)
    out=[];k=0
    for x,n in zip(sent,ns):
        idx=min(nt-1,int(round(k/tot*nt))); out.append([words[idx][0],None,x]); k+=n
    for i in range(len(out)): out[i][1]=out[i+1][0] if i+1<len(out) else dur(f'vn/{name}.wav')
    return out
