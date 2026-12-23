import json, re
def build(path='/tmp/w/trascr.json'):
    S=json.load(open(path))
    toks=[t for s in S for t in s['parole']]
    words=[]   # [start, text]
    for t,p in toks:
        if p.startswith(' ') or not words: words.append([t,p.strip()])
        else: words[-1][1]+=p
    sents=[];cur=[]
    for w in words:
        cur.append(w)
        if re.search(r'[.?!…]$', w[1]) :
            sents.append(cur);cur=[]
    if cur: sents.append(cur)
    return [{'i':i,'t':s[0][0],'w':s,'txt':' '.join(x[1] for x in s)} for i,s in enumerate(sents)]
if __name__=='__main__':
    X=build()
    print(len(X))
    json.dump([{'i':x['i'],'t':x['t'],'txt':x['txt'],'t_last':x['w'][-1][0]} for x in X],open('/tmp/w/prod/sents.json','w'),ensure_ascii=False)
    for x in X: print(x['i'],round(x['t'],1),x['txt'][:90])
