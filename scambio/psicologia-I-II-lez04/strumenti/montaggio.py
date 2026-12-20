import os,sys,json,hashlib
from build import *
import dark
from PIL import Image,ImageDraw
V=voci.V
# maschera angoli arrotondati per la webcam
if not os.path.exists(W+'/mask.png'):
    m=Image.new('L',(412*4,309*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,412*4-1,309*4-1),72,fill=255);m.resize((412,309),Image.LANCZOS).save(W+'/mask.png')
CL=clean()
def frames_piece(name,spec,audio,bg='w',fps=10,code=None,engine='scena'):
    d=W+'/fr/'+name;os.makedirs(W+'/fr',exist_ok=True)
    if engine=='scena':
        h=hashlib.md5(json.dumps([spec,fps],sort_keys=True).encode()).hexdigest()
        if not(os.path.exists(d+'/.ok') and open(d+'/.ok').read()==h):
            with H.R() as r:S.render_frames(r,spec,d,fps)
            open(d+'/.ok','w').write(h)
    else:
        dark.render(spec,d,fps)
    return add(name,spec['dur'],bg,'frames',audio=audio,dir=d,fps=fps,code=code)
def voice_at(x,off,g=1.0):return (off,x,g)
# ---------- slide docente
def doc(key,code=None):
    a,b=lez.D[key];aq=round(a*30)/30;N=fr(b-a)
    ev=lez.EV.get(key,[]);states=[]
    for i,(t,sid,lit) in enumerate(ev):
        f0=0 if i==0 else max(0,fr(t-aq));f1=N if i+1==len(ev) else max(0,fr(ev[i+1][0]-aq))
        if f1>f0:states.append((W+'/sl/%s_%s.png'%(sid,'x' if lit is None else lit),f1-f0))
    st=states if states else [(W+'/cop_box.png',N)]
    x=fade(CL[int(round(aq*SR)):int(round(aq*SR))+N*SPF],25)
    p=add('doc_'+key,N/30,'w','states',audio=[(0,x,1.0)],states=st,cam=aq,code=code or key)
    return p
def dark_title(k):
    tt=lez.ARG[k][0].split(' ');lines=[];cur=''
    for w in tt:
        if len(cur)+len(w)+1>24 and cur:lines.append(cur);cur=w
        else:cur=(cur+' '+w).strip()
    lines.append(cur)
    fs=116 if len(lines)<=2 else 96
    spec=dict(type='title',num='%02d'%(k+1),total=4,lines=lines,ex=lez.ARG[k][1],fs=fs,lineY=400+len(lines)*(fs+6)+40,dur=3.6)
    return frames_piece('T%d'%(k+1),spec,[(0.2,snd('titolo'),1.0)],'d',15,code='T%d'%(k+1),engine='dark')
def tfs(t):return 84 if len(t)<=30 else max(52,int(84*30/len(t)))
def dark_pill(k):
    x,sp,_=voice('PILLOLA%d'%(k+1),V['PILLOLA%d'%(k+1)]);off=2.4
    topic=lez.ARG[k][0];dur=off+len(x)/SR+0.9 if len(x) else off+sp[-1][1]+0.9
    caps=[[round(off+a,2),round(off+b,2),s] for (a,b),s in zip(sp,sents(V['PILLOLA%d'%(k+1)]))]
    spec=dict(type='repaso',kicker='Pillola di psicologia',big='RIPASSO',topic=topic,tfs=tfs(topic)-8 if len(topic)>30 else tfs(topic),caps=caps,dur=round(dur,2))
    return frames_piece('P%d'%(k+1),spec,[(0.1,snd('repaso'),1.0),(off,x,1.0)],'d',15,code='RP%d'%(k+1),engine='dark')
def dark_quiz(k,act=None,topic=None,pts=None,code=None,dur=4.9,name=None):
    topic=topic or lez.ARG[k][0]
    spec=dict(type='quiz',act=act or 'Quiz %d'%(k+1),tfs=tfs(topic) if len(topic)<=30 else max(46,int(84*30/len(topic))),topic=topic,pts=pts or "5 domande · per continuare almeno l'80%",dur=dur)
    return frames_piece(name or 'Q%d'%(k+1),spec,[(0.5,snd('quiz'),1.0)],'d',15,code=code or 'Q%d'%(k+1),engine='dark')
import scene_defs as SD
def cop_png(prof):
    out=W+('/cop_box.png' if prof else '/cop.png')
    sp=dict(dur=2,els=[dict(e,t0=0) for e in SD.cop(prof)]);
    with H.R() as r:
        import scena as S2
        S2.render_frames(r,dict(sp,dur=2),W+'/ctmp',fps=1)
    Image.open(W+'/ctmp/00002.jpg').convert('RGB').save(out,format='PNG')
    return out
