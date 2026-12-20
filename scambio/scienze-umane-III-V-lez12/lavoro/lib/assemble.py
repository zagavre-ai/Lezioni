import sys,os,json,pickle,subprocess;sys.path.insert(0,'/home/user/w/lib')
import numpy as np
from inserts import *
from build_inserts import ARG
OUTD='/home/user/w/out/';os.makedirs(OUTD,exist_ok=True)
plan=json.load(open(WK+'plan_prof.json'));aud=None
def load_prof_audio():
    b=open(WK+'aud_prof.wav','rb').read();i=b.find(b'data')+8
    return np.frombuffer(b[i:i+(len(b)-i)//4*4],np.int16).reshape(-1,2)
def prof_piece(p,A):
    vids=[];chunks=[];n=len(p['segs'])
    for i,(x,y,png) in enumerate(p['segs']):
        N=round((y-x)*30);xs=round(x*30)/30
        v=f"{WK}seg/{p['name']}_{i:03d}.mp4";vids.append(v)
        s=A[int(round(xs*SR)):int(round(xs*SR))+N*1600].astype(np.float32)
        if len(s)<N*1600:s=np.vstack([s,np.zeros((N*1600-len(s),2),np.float32)])
        k=int(.02*SR)
        segs=p['segs']
        if i==0 or abs(segs[i-1][1]-x)>1e-6:s[:k]*=np.linspace(0,1,k)[:,None]
        if i==n-1 or abs(segs[i+1][0]-y)>1e-6:s[-k:]*=np.linspace(1,0,k)[:,None]
        chunks.append(s)
    return vids,np.vstack(chunks).astype(np.int16)
def ins(name):
    m=pickle.load(open(WK+'ins/%s.meta'%name,'rb'));a=np.load(WK+'ins/%s.npy'%name)
    return m,a
def fix_len(a,v):
    n=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip())
    L=n*1600
    if len(a)<L:a=np.vstack([a,np.zeros((L-len(a),2),np.int16)])
    return a[:L],n
def main():
    A=load_prof_audio()
    order=[('S0','sigla')]
    order+= [('C0',None),('D0',None)]
    for n,_ in ARG:order+=[('T%d'%n,None),('D%d'%n,None),('A%d'%n,None),('M%d'%n,None),('R%d'%n,None),('Q%d'%n,None)]
    order+=[('G',None),('RF',None),('MF',None),('V',None),('SF','sigla'),('IC',None),('Z',None)]
    vids=[];auds=[];tl=[];t=0.0;bounds=[]
    for name,kind in order:
        if kind=='sigla':
            f={'S0':'/home/user/Lezioni/scambio/mazzotti/sigle/Sigla_Scienze_umane_15s.mp4','SF':'/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'}[name]
            if not os.path.exists(WK+'ins/%s.meta'%name):
                p=piece_mp4(name,f,'sigla');np.save(WK+'ins/%s.npy'%name,p.audio);pickle.dump(dict(name=name,dur=p.dur,video=p.video,kind='sigla',real=True),open(WK+'ins/%s.meta'%name,'wb'))
        if name.startswith('D'):
            p=[x for x in plan if x['name']==name][0];v,a=prof_piece(p,A);vs=v
        else:
            m,a=ins(name);vs=[m['video']];a,_=fix_len(a,vs[0])
        nfr=sum(int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',x],capture_output=True,text=True).stdout.strip()) for x in vs)
        a=a[:nfr*1600]
        if len(a)<nfr*1600:a=np.vstack([a,np.zeros((nfr*1600-len(a),2),np.int16)])
        vids+=vs;auds.append(a);tl.append([name,round(t,3),round(nfr/30,3)]);bounds.append(t);t+=nfr/30
    full=np.vstack(auds).astype(np.float32)
    tr=rd_audio(SND+'trans.wav').astype(np.float32)
    for b in bounds[1:]:
        # trans jingle across the boundary, only between different pieces (not within same prof piece)
        i=int(max(0,b-0.4)*SR);m=min(len(tr),len(full)-i);full[i:i+m]+=tr[:m]*0.35
    full=np.clip(full,-32768,32767).astype(np.int16)
    open(OUTD+'audio_raw.s16','wb').write(full.tobytes())
    open(OUTD+'lista.txt','w').write(''.join("file '%s'\n"%v for v in vids))
    json.dump(tl,open(OUTD+'timeline_Parte1.json','w'))
    print('durata',t/60,'min; pezzi',len(vids))
if __name__=='__main__':main()
