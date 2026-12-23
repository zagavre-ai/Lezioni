import json, re, math, sys
sys.path.insert(0,'.')
from kwdict import kws
S='/tmp/claude-0/s/579334707190/scratchpad/'
segs=json.load(open(S+'w/trasc.json'))
al=json.load(open('cards_align.json'))
BLOCKS={'INTRO':(0,7),'U1':(8,142),'U2':(143,169),'U3':(170,228),'L1':(229,300),'L2':(301,351),'L3':(353,382),'Y':(383,414),'F1':(415,427),'F2':(428,482)}
TITLE={'U':'Le uova e gli ovoprodotti','L':'Il latte','Y':'Lo yogurt','F':'I formaggi'}
def kept(a,b):
    """intervalli sorgente tenuti per i segmenti a..b con pause >1.2 s tra frasi portate a 0,6 s"""
    st=max(0,segs[a]['inizio']-0.15 if a==0 else segs[a]['inizio']-0.15)
    en=segs[b]['fine']+0.35
    if b+1<len(segs): en=min(en,segs[b+1]['inizio']-0.05)
    iv=[]; cur=st
    # punti di taglio
    idx=[i for i in range(a,b+1)]
    for i in range(a,b):
        # salta il segmento 352 se in mezzo (gestito da blocchi diversi)
        e=segs[i]['fine']; s=segs[i+1]['inizio']; g=s-e
        if g>1.2 and re.search(r'[.?!…]["»]?\s*$',segs[i]['testo']):
            iv.append((cur,e+0.3)); cur=s-0.3
    iv.append((cur,en))
    fr=lambda x: round(x*30)/30
    return [(fr(a),fr(b)) for a,b in iv]
def mapper(iv):
    acc=[0.0]; 
    for a,b in iv: acc.append(acc[-1]+(b-a))
    def f(t):
        for k,(a,b) in enumerate(iv):
            if t<=b: return acc[k]+max(0,min(t,b)-a)
        return acc[-1]
    return f,acc[-1]
REF=[('valori nutrizionale','valori nutrizionali'),('poichè','poiché'),('perchè','perché'),('lr impurità','le impurità'),('Altri derivate','Altri derivati'),('un\'uovo','un uovo'),('un’uovo','un uovo'),(' ,',',')]
def fix(t):
    for a,b in REF: t=t.replace(a,b)
    return t
def height(c): return max(1,math.ceil(len(c)/60.0))*58+44+22
plan={}
page=0
order=['INTRO','U1','U2','U3','L1','L2','L3','Y','F1','F2']
for name in order:
    a,b=BLOCKS[name]; iv=kept(a,b); f,dur=mapper(iv)
    t0=iv[0][0]; t1=iv[-1][1]
    cs=[r for r in al if t0-1<=r['t']<t1 and r['score']>=0.3]
    if name=='INTRO': cs=[]
    # onset in tempo-blocco, spaziatura minima 1.2 s
    on=[]; last=-9
    for r in cs:
        x=f(r['t']); x=max(x,last+1.2) if on else x; last=x; on.append(x)
    # raggruppa in slide
    slides=[]; cur=[]; h=0
    for r,x in zip(cs,on):
        hh=height(r['testo'])
        if cur and (len(cur)>=3 or h+hh>770 or (x-cur[0][1])>85):
            slides.append(cur); cur=[]; h=0
        cur.append((r,x)); h+=hh
    if cur: slides.append(cur)
    plan[name]={'iv':iv,'dur':dur,'slides':[]}
    for si,sl in enumerate(slides):
        start=0.0 if si==0 else sl[0][1]
        end=dur if si==len(slides)-1 else slides[si+1][0][1]
        page+=1
        cards=[fix(r['testo']) for r,_ in sl]
        cards=[c[0].upper()+c[1:] for c in cards]
        states=[]
        for k,(r,x) in enumerate(sl):
            s0=start if k==0 else x
            s1=end if k==len(sl)-1 else sl[k+1][1]
            states.append({'t0':round(s0,3),'t1':round(s1,3),'on':k,'vis':k+1})
        plan[name]['slides'].append({'page':page,'cards':cards,'idx':[r['i'] for r,_ in sl],'kw':kws(' '.join(cards)),'states':states,'t0':round(start,3),'t1':round(end,3)})
json.dump(plan,open('plan.json','w'),ensure_ascii=False)
tot=0
for n in order:
    p=plan[n]; tot+=p['dur']
    ss=p['slides']
    print(n,'dur %.0f'%p['dur'],'slides',len(ss),'max slide %.0f'%max([s['t1']-s['t0'] for s in ss] or [0]),'max state %.0f'%max([st['t1']-st['t0'] for s in ss for st in s['states']] or [0]))
print('tot min',tot/60,'pages',page)
