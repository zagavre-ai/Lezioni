import sys; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from build_prof import *
def units_of(k):
    P=PIECES[k]
    u=[a for a in AL if P['a']-0.5<=a['t0']<P['b']-0.3 and a['p']>1 and (a['score']>=2.0 or (a['t'].endswith(':') and a['score']>=0.5))]
    return [x for x in u if len(x['t'].split())>=3]
if __name__=='__main__':
    res={}
    with Br() as br:
        for k in range(8):
            g,L=groups_for(k,br,units_of(k)); res[k]={'n':len(g),'L':L,'spans':[round((g[i+1][0]['on'] if i+1<len(g) else L)-(0 if i==0 else g[i][0]['on']),1) for i in range(len(g))]}
            print(k,res[k])
    json.dump(res,open(W+'/plan.json','w'))
