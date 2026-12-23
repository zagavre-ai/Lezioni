import json
segs=json.load(open('/home/user/w/trasc.json'))
B=[0,130,175,224,250,296,len(segs)]
TOP=[]
for n in range(6):
    a,b=B[n],B[n+1]-1
    iv=[];cur=segs[a]['inizio']-0.25
    for k in range(a,b):
        g=segs[k+1]['inizio']-segs[k]['fine']; fin=segs[k]['testo'].rstrip().endswith(('.','?','!'))
        if g>1.2 and fin: cut=0.3
        elif g>2.5: cut=0.5
        else: continue
        iv.append([cur,segs[k]['fine']+cut]); cur=segs[k+1]['inizio']-cut
    iv.append([cur,segs[b]['fine']+0.25]); cur=None
    iv[0][0]=max(0,iv[0][0])
    # offset map
    out=0;M=[]
    for x,y in iv: M.append((x,y,out)); out+=y-x
    TOP.append({'n':n+1,'iv':iv,'M':M,'dur':out,'segs':[a,b]})
json.dump(TOP,open('/home/user/w/pr/edl.json','w'))
for t in TOP:print(t['n'],len(t['iv']),round(t['dur']/60,2),'min')
print(round(sum(t['dur'] for t in TOP)/60,1))
