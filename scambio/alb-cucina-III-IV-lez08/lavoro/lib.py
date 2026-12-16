from engine import *
def tline(R_,name,voice,theme,label,title,items,page,jingle=None,img=None,lead=0.7,tail=1.4,maxv=6,out=None,x=None,w=None,extra_audio=()):
    out=out or f'{SC}/{name}.mp4'; V=vdur(voice); dur=lead+V+tail
    T=[];idx=0
    for c,h in items:
        if c is None: t=(T[-1]+1.2) if T else 0.0
        else: t,idx=cue(voice,c,idx)
        T.append(t+lead)
    def st(t):
        vis=[i for i in range(len(T)) if t>=T[i]-0.2]; first=max(0,len(vis)-maxv)
        it=[]
        for i in vis[first:]:
            nxt=T[i+1] if i+1<len(T) else lead+V+0.3
            on=T[i]<=t<nxt
            it.append(dict(html=items[i][1],p=round(ease((t-T[i]+0.2)/0.4),2),on=on,dim=not on))
        S=dict(type='list',theme=theme,label=label,title=title,items=it,foot=FOOT+str(page),center=(not items))
        if x: S['x']=x
        if w: S['w']=w
        if img: S['y0']=260; S['img']=img
        return S
    au=[(f'{VOX}/{voice}.wav',lead,1.0)] if os.path.exists(f'{VOX}/{voice}.wav') else []
    if jingle: au.append((f'{KIT}/{jingle}.wav',0.1,0.9))
    return make(R_,name,dur,st,'blue' if theme=='blue' else 'white',au+list(extra_audio),out),dur
def quiz(R_,name,voice,label,q,opts,ok,expl,page,k,n=5,out=None,after=False,sm=False,tag=None,think=3.5):
    out=out or f'{SC}/{name}.mp4'; lead=0.9; V=vdur(voice)
    # le opzioni compaiono man mano che la voce le legge
    W=vwords(voice); T=[]
    try:
        if after: raise Exception('after')
        idx=0
        for o in opts:
            t,idx=cue(voice,o,idx); T.append(t+lead)
    except Exception: T=([lead+V+0.4+0.7*i for i in range(len(opts))] if after else [lead+V*(0.35+0.2*i) for i in range(len(opts))])
    rev=(T[-1]+think+ (0 if not after else 0)) if after else lead+V+think; dur=rev+0.6+3.0
    def st(t):
        S=dict(type='quiz',label=label,dots=f'Domanda {k} di {n}',q=q,sm=sm,tag=tag,pq=round(ease((t-0.3)/0.5),2),foot=FOOT+str(page),
           opts=[dict(t=o,ok=(i==ok),p=round(ease((t-T[i]+0.2)/0.4),2)) for i,o in enumerate(opts)],rev=t>=rev)
        if t>=rev+0.4: S['sp']='✓ '+expl; S['psp']=round(ease((t-rev-0.4)/0.5),2)
        return S
    au=[(f'{VOX}/{voice}.wav',lead,1.0)] if os.path.exists(f'{VOX}/{voice}.wav') else []
    au.append((f'{KIT}/quiz.wav',0.5,0.9))
    return make(R_,name,dur,st,'blue',au,out),dur
