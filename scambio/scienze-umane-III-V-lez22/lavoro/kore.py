from mappa import *
from engine import *
import engine
def voice(name):
    """ritorna (audio stereo np o None, durata s, parole[t] o None)"""
    p=VOX+name+'.wav'; text=[v for v in json.load(open('/home/user/w/build/testi_voci.json')) if v['nome']==name][0]['testo']
    if os.path.exists(p):
        x=load_audio(p); d=len(x)/48000
        wj=VOX+name+'.json'; words=None
        if os.path.exists(wj):
            S=json.load(open(wj)); words=[w[0] for s in S for w in s['parole']] or None
        return x,d,words,True
    d=len(text.split())/2.5+0.5
    return None,d,None,False
def kore_clip(spec):
    """spec: name,kind('dark'|'white'),scene(callable),voice(optional),lead,tail,head('trans'|jingle name|None),tail_trans(bool),jingles[(name,t,gain)],dur(optional)"""
    name=spec['name']; lead=spec.get('lead',1.7); tail=spec.get('tail',1.0)
    v=None;B=None
    if spec.get('voice'):
        x,vd,words,real=voice(spec['voice']); v=(x,vd,real)
        B=Beats(spec['voice'],words_t=words,total=vd,lead=lead)
        dur=lead+vd+tail
    else: dur=spec['dur']; B=None
    N=int(round(dur*FPS)); dur=N/FPS
    # fotogrammi con cambio di stato
    states=[];lastk=None;lastim=None
    for f in range(N):
        t=f/FPS
        if B is not None: k=key_for(t,B)
        else: k=round(min(t,2.5),2),
        if k!=lastk:
            im=spec['scene'](t,B) if B is not None else spec['scene'](t)
            lastim=im; lastk=k; states.append([im,1])
        else: states[-1][1]+=1
    states=[(a,b) for a,b in states]
    listf,total=frames_to_video(states,OUT+f'/{name}_base')
    white=(spec['kind']=='white')
    encode(listf,total,OUT+f'/{name}.mp4',bg=not white,fadecol='black',crf=19)
    # audio
    tr=np.zeros((N*1600,2),np.float32)
    tr=tr[:int(dur*48000)]
    if v and v[0] is not None:
        x=fade_edges(v[0],30); l=lufs(x); g=10**((-16-l)/20); tr=mix(tr,x,lead,g)
    h=spec.get('head','trans')
    if h=='trans': tr=mix(tr,jingle('trans'),0.0,0.55)
    elif h: tr=mix(tr,jingle(h),spec.get('head_t',0.0),1.0)
    if spec.get('tail_trans'): tr=mix(tr,jingle('trans'),dur-2.05,0.55)
    for jn,jt,jg in spec.get('jingles',[]): tr=mix(tr,jingle(jn),jt,jg)
    tr=tr[:int(dur*48000)]
    save_wav(OUT+f'/{name}.wav',tr)
    return dict(name=name,dur=dur,frames=N,real=(v[2] if v else True),beats=([round(B.T(i),2) for i in range(len(B.ss))] if B else None))
