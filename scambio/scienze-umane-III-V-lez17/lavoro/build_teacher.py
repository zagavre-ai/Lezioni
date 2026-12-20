import sys,json,subprocess,os
sys.path.insert(0,'/home/user/w/b')
SRC='/home/user/w/mat/LEZIONE.17.LA.SOCIETA.GLOBALE.E.IL.SUO.FUTURO.mp4'
SL='/home/user/w/slides/';OUT='/home/user/w/out/'
CT=json.load(open('/home/user/w/b/card_t.json'))
# pezzi: nome, intervalli sorgente, stati [(sid_stato, t_inizio_sorgente)]
CUT2=[(448.94+0.5,451.54-0.5),(938.31+0.5,941.16-0.5),(1287.88+0.5,1290.76-0.5)]
def intervalli(a,b):
    iv=[];cur=a
    for c0,c1 in CUT2:
        if a<c0<b: iv.append((cur,c0));cur=c1
    iv.append((cur,b));return iv
def c(k): return CT[k]
P={
'INTRO':(0.0,46.0,[('cover_box',0.0)]),
'T1':(48.0,246.75,[('S1a_n',48.0),('S1a_0',c('S1a_0')),('S1a_1',c('S1a_1')),('S1b_0',c('S1b_0')),('S1b_1',c('S1b_1')),('S1c_0',c('S1c_0')),('S1c_1',c('S1c_1')),('S1d_0',c('S1d_0')),('S1d_1',c('S1d_1')),('S1e_0',c('S1e_0')),('S1e_1',c('S1e_1'))]),
'T2':(249.58,486.7,[('S2a_n',249.58),('S2c_n',358.0),('S2a_0',c('S2a_0')),('S2a_1',c('S2a_1')),('S2a_2',c('S2a_2')),('S2b_0',c('S2b_0')),('S2b_1',c('S2b_1')),('S2c_0',c('S2c_0')),('S2c_1',c('S2c_1')),('S2d_0',c('S2d_0')),('S2d_1',c('S2d_1'))]),
'T3':(488.66,751.58,[('S3a_n',488.66),('S3a_0',c('S3a_0')),('S3a_1',c('S3a_1')),('S3ax_0',c('S3ax_0')),('S3b_n',598.0),('S3b_0',c('S3b_0')),('S3b_1',c('S3b_1')),('S3bx_0',c('S3bx_0'))]),
'T4':(753.64,1147.5,[('S4a_n',753.64),('S4b_n',784.0),('S4a_0',c('S4a_0')),('S4a_1',c('S4a_1')),('S4a_2',c('S4a_2')),('S4b_0',c('S4b_0')),('S4b_1',c('S4b_1')),('S4b_2',c('S4b_2')),('S4c_n',941.2),('S4c_0',c('S4c_0')),('S4c_1',c('S4c_1')),('S4d_0',c('S4d_0')),('S4d_1',c('S4d_1'))]),
'T5':(1150.07,1568.85,[('S5a_n',1150.07),('S5a_0',c('S5a_0')),('S5a_1',c('S5a_1')),('S5ax_0',c('S5ax_0')),('S5b_n',1290.0),('S5c_n',1339.0),('S5b_0',c('S5b_0')),('S5b_1',c('S5b_1')),('S5c_0',c('S5c_0')),('S5c_1',c('S5c_1')),('S5cx_0',c('S5cx_0'))]),
}
def build(nome):
    a,b,st=P[nome]
    if nome.startswith('T'):
        a-=0.5;b+=0.5;st=[(st[0][0],a)]+st[1:]
    iv=intervalli(a,b)
    # mappa tempo sorgente -> tempo pezzo
    def mp(t):
        off=0
        for x,y in iv:
            if t<x: return off
            if t<=y: return off+t-x
            off+=y-x
        return off
    tot=sum(y-x for x,y in iv)
    ts=[mp(t) for _,t in st]+[tot]
    lst=OUT+nome+'_list.txt';parts=[]
    for i,(sname,_) in enumerate(st):
        d=ts[i+1]-ts[i]
        if d<=0.001: continue
        pf=f"{OUT}{nome}_s{i}.mp4"
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-loop','1','-i',f'{SL}{sname}.png','-t',f'{d:.4f}','-vf','format=yuv420p','-c:v','libx264','-preset','ultrafast','-crf','10','-r','30',pf],check=True)
        parts.append(pf)
    with open(lst,'w') as f:
        for pf in parts: f.write(f"file '{pf}'\n")
    bgf=OUT+nome+'_bg.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',bgf],check=True)
    for pf in parts: os.remove(pf)
    fc=[];n=len(iv);ins=[]
    for i,(x,y) in enumerate(iv):
        ins+=['-ss',f'{x}','-t',f'{y-x:.4f}','-i',SRC]
        fc.append(f"[{i+2}:v]setpts=PTS-STARTPTS[v{i}];[{i+2}:a]asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.02,afade=t=out:st={y-x-0.02:.3f}:d=0.02[a{i}]")
    fc.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[vv][aa]")
    camfilt="crop=183:137:854:340,scale=412:309:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.04:saturation=1.06,format=yuva420p"
    if nome=='INTRO' or True:
        fc.append(f"[vv]{camfilt}[cam0];[1:v]format=gray[m];[cam0][m]alphamerge[cam]")
    fc.append("[0:v]fps=30,format=yuv420p[bg];[bg][cam]overlay=1428:148:format=auto[o]")
    fc.append("[aa]highpass=f=80,afftdn=nr=8:nf=-45,loudnorm=I=-16:TP=-1.5:LRA=11[ao]")
    cmd=['ffmpeg','-y','-loglevel','error','-i',bgf,'-framerate','30','-loop','1','-t',f'{tot:.3f}','-i','/home/user/w/b/mask.png']+ins+[
         '-filter_complex',';'.join(fc),'-map','[o]','-map','[ao]','-t',f"{float(os.environ.get('TLIM',tot)):.4f}",'-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','aac','-b:a','192k','-ar','48000',OUT+f'P_{nome}.mp4']
    subprocess.run(cmd,check=True)
    json.dump({'durata':tot,'intervalli':iv,'stati':[[s,round(ts[i],3)] for i,(s,_) in enumerate(st)]},open(OUT+f'P_{nome}.json','w'))
    print(nome,round(tot,2),flush=True)
if __name__=='__main__':
    for nm in sys.argv[1:]: build(nm)
