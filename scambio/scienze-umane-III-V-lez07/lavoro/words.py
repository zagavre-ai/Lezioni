import json
def load():
    d=json.load(open('/tmp/w/tr/t.json'));W=[]
    for s in d:
        cur=None
        for t,tok in s['parole']:
            if tok.startswith(' ') or cur is None:
                if cur: W.append(cur)
                cur=[t,tok.strip()]
            else: cur[1]+=tok
        if cur: W.append(cur)
    return d,W
