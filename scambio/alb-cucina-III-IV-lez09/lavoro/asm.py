import json,os,sys,subprocess,numpy as np
from lib import *
import scenes,approf,finali,maps
from scena2 import render_html
SR=48000;FR=30
KS='/home/user/Lezioni/kit/suoni/';IT=W+'/items/';os.makedirs(IT,exist_ok=True)
SIG=W+'/sig/'
def rd(f):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32).copy()
def nfr(f): return int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
def fit(a,n):
    return np.pad(a,(0,max(0,n-len(a))))[:n]
def enc(src,out,vf='format=yuv420p'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-map','0:v','-vf',vf,'-r','30','-c:v','libx264','-preset','veryfast','-crf','16','-an',out],check=True)
def kore_audio(aud,dur):
    n=int(round(dur*FR))*1600;y=np.zeros(n,np.float32)
    for kind,nm,t0 in aud:
        f=(W+'/vox/'+nm+'.wav') if kind=='voce' else (KS+nm)
        if not os.path.exists(f): continue
        a=rd(f)
        if kind=='voce':
            a=lvl(a,-20.0);k=int(.03*SR);a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k)
        i=int(t0*SR);b=a[:max(0,n-i)];y[i:i+len(b)]+=b
    return y
def lvl(a,db):
    act=a[np.abs(a)>0.01]
    if len(act)==0: return a
    r=np.sqrt((act**2).mean());return a*(10**(db/20)/r)
def item_kore(pack):
    nm=pack['name'];mp=IT+nm+'.mp4'
    if not os.path.exists(mp+'.ok'):
        render_html(pack['html'],mp,pack['dur'],30,pack['anim']);open(mp+'.ok','w').write('1')
    n=nfr(mp);return dict(name=nm,v=mp,a=kore_audio(pack['audio'],n/FR),n=n,kind='kore')
def item_prof(pid):
    v=W+f'/pz/{pid}/video.mp4';n=nfr(v);a=rd(W+f'/pz/{pid}/audio.wav')
    return dict(name=pid,v=v,a=fit(a,n*1600),n=n,kind='prof')
def item_clip(nm,src):
    mp=IT+nm+'.mp4'
    if not os.path.exists(mp):enc(src,mp,'scale=1920:1080,format=yuv420p')
    n=nfr(mp);a=rd(src);return dict(name=nm,v=mp,a=fit(a,n*1600),n=n,kind='clip')
def trans(prev,nxt,k):
    out=IT+f'tr{k}.mp4'
    if not os.path.exists(out+'.ok'):
        for nm,f,s in (('a',prev['v'],['-sseof','-0.1']),('b',nxt['v'],[])):
            subprocess.run(['ffmpeg','-v','error','-y']+s+['-i',f,'-frames:v','1' if nm=='b' else '1000','-update','1',IT+f't{k}{nm}.png'],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t','0.6','-i',IT+f't{k}a.png','-loop','1','-framerate','30','-t','0.6','-i',IT+f't{k}b.png','-filter_complex','[0][1]xfade=transition=fade:duration=0.6:offset=0,format=yuv420p','-r','30','-c:v','libx264','-preset','veryfast','-crf','16','-an',out],check=True)
        open(out+'.ok','w').write('1')
    n=nfr(out);t=rd(KS+'trans.wav')[:int(.6*SR)];a=np.zeros(n*1600,np.float32);a[:len(t)]=t*0.9
    return dict(name=f'tr{k}',v=out,a=a,n=n,kind='tr')
def sequence(part):
    P=lambda x:item_prof(x)
    K=scenes
    if part==1:
        S=[('clip','SIGLA',SIG+'sigla.mp4'),('k',K.cover()),('p','PI'),('k',K.argomenti()),
           ('k',K.titolo(1)),('p','A1a'),('k',approf.A1()),('k',K.ritorno()),('p','A1b'),('k',maps.mapscene(1,page=0)),('k',K.pillola(1)),('k',K.quiz(1)),
           ('k',K.titolo(2)),('p','A2a'),('k',approf.A2()),('k',K.ritorno()),('p','A2b'),('k',maps.mapscene(2)),('k',K.pillola(2)),('k',K.quiz(2))]
    else:
        S=[('clip','SIGLA',SIG+'sigla.mp4'),('k',finali.spiegone()),
           ('k',K.titolo(3)),('p','A3a'),('k',approf.A3()),('k',K.ritorno()),('p','A3b'),('k',K.pillola(3)),('k',K.quiz(3)),
           ('k',K.titolo(4)),('p','A4a'),('k',approf.A4()),('k',K.ritorno()),('p','A4b'),('k',maps.mapscene(3)),('k',maps.mapscene(4)),('k',K.pillola(4)),('k',K.quiz(4)),
           ('k',finali.glossario()),('k',finali.ripasso_finale()),('k',finali.mappa_finale()),('k',K.verifica()),('clip','FINALE',SIG+'finale.mp4')]
    return S
def build(part,only=None):
    items=[]
    names=[]
    for s in sequence(part):
        if s[0]=='clip': it=item_clip(s[1],s[2])
        elif s[0]=='p': it=item_prof(s[1])
        else: it=item_kore(s[1])
        print('item',it['name'],round(it['n']/FR,1),flush=True);items.append(it)
    seq=[];t=0;tl=[]
    for i,it in enumerate(items):
        if i>0:
            tr=trans(items[i-1],it,f'{part}_{i}');seq.append(tr);t+=tr['n']/FR
        tl.append([it['name'],round(t,2),round(it['n']/FR,2)]);seq.append(it);t+=it['n']/FR
    A=np.concatenate([x['a'] for x in seq]);
    json.dump(dict(tl=tl),open(W+f'/tl{part}.json','w'))
    open(IT+f'list{part}.txt','w').write(''.join(f"file '{x['v']}'\n" for x in seq))
    np.save(IT+f'audio{part}.npy',A)
    return tl,len(A)/SR
if __name__=='__main__':
    print(build(int(sys.argv[1])))
