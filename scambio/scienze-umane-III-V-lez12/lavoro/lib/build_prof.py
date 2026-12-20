import sys,os,json,subprocess,hashlib;sys.path.insert(0,'/home/user/w/lib')
from lib import *;from plan import *
from covers import cover
PNG=WK+'png/';os.makedirs(PNG,exist_ok=True);os.makedirs(WK+'seg/',exist_ok=True)
P=clean_pages();Wd=words();aud=load_audio();runs,_=silence_runs(aud)
def best_run(t,rad=4,minL=0.6):
    c=[(e-s,s,e) for s,e in runs if t-rad<=s<=t+rad and e-s>=minL]
    c.sort(reverse=True);return c[0] if c else None
FPS=30
snap=lambda t:round(t*FPS)/FPS
# boundaries
B=[]  # (s,e,d)
for s_,e_ in [(17.43,18.86),(344.9,345.85),(794.16,796.78),(1101.07,1103.28),(1297.05,1297.6),(1785.38,1787.2)]:
    L=e_-s_;d=min(0.4,L/2);B.append((s_,e_,d))
# pause cuts inside
def inner_cuts(a,b):
    out=[]
    for s,e in runs:
        if s>=a and e<=b and e-s>2.5:out.append((s+0.5,e-0.5))
    return out
page_no={};nextpage=[2]
def pageno(key):
    if key not in page_no:page_no[key]=nextpage[0];nextpage[0]+=1
    return page_no[key]
jobs=[];plan=[]
ends=[0]+[b[0]+b[2] for b in B]+[2256.2]  # piece ends
starts=[0]+[b[1]-b[2] for b in B]
# piece 0 = intro on cover; pieces 1..6 topics
pieces=[]
pieces.append(dict(kind='intro',a=0.0,b=B[0][0]+B[0][2],fi=0.4,fo=B[0][2]))
for i,T in enumerate(TOPICS):
    a=B[i][1]-B[i][2]
    b=(B[i+1][0]+B[i+1][2]) if i+1<len(B) else 2256.2
    fo=B[i+1][2] if i+1<len(B) else 0.0
    pieces.append(dict(kind='topic',T=T,a=a,b=b,fi=B[i][2],fo=fo))
def state_tl(T):
    """list of (t_start, pngpath) in source time"""
    tl=[]
    for w in T['win']:
        cards=P[w[2]]['cards']
        if w[3] is not None:cards=[cards[i] for i in w[3]]
        st=align(w,cards,Wd)
        groups=[];cur=[];
        # pack with intros
        texts=[c['t'] for c in cards];gi=pack(texts)
        idx=0
        for gk,g in enumerate(gi):
            intro=cards[idx]['intro'];
            key=(w[2],tuple(w[3]) if w[3] else None,gk)
            pg=pageno(key)
            label='%02d · %s'%(T['n'],T['nome'])
            imgs=slide_states(label,P[w[2]]['titolo'],pg,g,KW[w[2]],intro=intro)
            for ci in range(len(g)):
                f=PNG+f"s_{w[2]}_{'' if not w[3] else ''.join(map(str,w[3]))}_{gk}_{ci}.png"
                if not os.path.exists(f):imgs[ci].convert('RGB').save(f)
                t0=st[idx+ci]
                if idx+ci==0:t0=w[0]
                tl.append((t0,f))
            idx+=len(g)
    return tl
def seg_jobs(a,b,fi,fo,png_at,cuts):
    # keep intervals within [a,b] minus cuts
    ks=[];cur=a
    for s,e in sorted(cuts):
        if s>cur:ks.append((cur,s))
        cur=max(cur,e)
    ks.append((cur,b))
    out=[]
    for ka,kb in ks:
        pts=sorted({ka,kb}|{t for t,_ in png_at if ka<t<kb})
        for x,y in zip(pts,pts[1:]):
            if y-x<1/FPS:continue
            out.append([x,y,[p for t,p in png_at if t<=x][-1]])
    return out
plan=[]
for pc in pieces:
    if pc['kind']=='intro':
        png=[(0,WK+'cover_prof.png')];cuts=[]
        if not os.path.exists(png[0][1]):cover(True).convert('RGB').save(png[0][1])
        sj=seg_jobs(pc['a'],pc['b'],pc['fi'],pc['fo'],png,[])
        plan.append(dict(name='D0',segs=sj,fi=pc['fi'],fo=pc['fo']))
    else:
        T=pc['T'];tl=state_tl(T)
        # first png from piece start
        tl=[(pc['a'] if i==0 else t,p) for i,(t,p) in enumerate(tl)]
        cuts=inner_cuts(pc['a'],pc['b'])
        plan.append(dict(name='D%d'%T['n'],segs=seg_jobs(pc['a'],pc['b'],pc['fi'],pc['fo'],tl,cuts),fi=pc['fi'],fo=pc['fo'],cuts=[(round(s,2),round(e,2)) for s,e in cuts]))
json.dump(plan,open(WK+'plan_prof.json','w'))
for p in plan:print(p['name'],len(p['segs']),round(sum(y-x for x,y,_ in p['segs']),1),p.get('cuts'))
