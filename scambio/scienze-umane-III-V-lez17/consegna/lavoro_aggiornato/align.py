import json,re,difflib,sys
sys.path.insert(0,'/home/user/w/b')
from slides_def import S
d=json.load(open('/home/user/w/trasc.json'));seg=d
W=[]
for s in seg:
    for t,w in s['parole']:
        if w.startswith(' ') or not W or s['parole'][0][0]==t: W.append([t,w])
        else: W[-1][1]+=w
W=[(t,re.sub(r"[^\wàèéìòù]","",w.lower())) for t,w in W]
W=[(t,w) for t,w in W if w]
res={}
for s in S:
    for i,(txt,t0) in enumerate(s[3]):
        words=[re.sub(r"[^\wàèéìòù]","",w.lower()) for w in re.sub('<[^>]+>','',txt).split()][:5]
        best=(0,t0)
        for j,(t,w) in enumerate(W):
            if abs(t-t0)>14: continue
            sc=difflib.SequenceMatcher(None,words,[x for _,x in W[j:j+5]]).ratio()
            if sc>best[0]+1e-9: best=(sc,t)
        res[f"{s[0]}_{i}"]=round(best[1],2)
        flag='' if best[0]>=.6 else '  <<< CONTROLLA'
        print(s[0],i,t0,'->',round(best[1],2),round(best[0],2),flag)
json.dump(res,open('/home/user/w/b/card_t.json','w'))
