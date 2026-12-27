import sys,os,json
sys.path.insert(0,'/home/user/w/b')
import prof2,prof,runall
N='/home/user/w/out_new/'
def dry():
    import eng
    sh0=prof.sh; rt0=prof.render_track
    prof.sh=lambda c: None; prof.render_track=lambda *a,**k: None
    cnt={}
    for L in (runall.P1,runall.P2):
        for pid,i0,i1,t,kw in L:
            ns,d=prof2.build(pid,i0,i1,t,kw,1,outdir='/tmp/dry/'); cnt[pid]=ns
    prof.sh=sh0; prof.render_track=rt0
    return cnt
if __name__=='__main__':
    if sys.argv[1]=='dry':
        c=dry(); json.dump(c,open(N+'counts.json','w') if os.path.isdir(N) else open('/tmp/counts.json','w')); print(c)
    else:
        os.makedirs(N,exist_ok=True)
        cnt=json.load(open(N+'counts.json'))
        pages={}
        for L in (runall.P1,runall.P2):
            p=1
            for pid,*_ in L: pages[pid]=p; p+=cnt[pid]
        for pid in sys.argv[1:]:
            for L in (runall.P1,runall.P2):
                for q,i0,i1,t,kw in L:
                    if q==pid:
                        ns,d=prof2.build(pid,i0,i1,t,kw,pages[pid],outdir=N); print(pid,ns,d,flush=True)
