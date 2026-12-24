import subprocess,json,sys,os
W='/home/user/w/';SC=W+'sc/';OUT=W+'out/';SND='/home/user/Lezioni/kit/suoni/'
SIGF='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def P(name,path,kind='sc',trim=None): return dict(name=name,path=path,kind=kind,trim=trim)
def part1():
    L=[P('sigla_in',W+'fix/sigla.mp4','sig'),P('cover',SC+'COV.mp4')]
    for n in range(1,5):
        L+=[P(f'T{n}',SC+f'T{n}.mp4'),P(f'D{n}',OUT+f'slide_A{n}.mp4','prof'),P(f'A{n}',SC+f'A{n}.mp4'),P(f'M{n}',SC+f'M{n}.mp4',trim=3.6),P(f'R{n}',SC+f'R{n}.mp4'),P(f'Q{n}',SC+f'Q{n}.mp4')]
    return L
def part2():
    L=[P('sigla_in',W+'fix/sigla.mp4','sig'),P('spieg',SC+'SP.mp4')]
    for n in (5,6):
        L+=[P(f'T{n}',SC+f'T{n}.mp4'),P(f'D{n}',OUT+f'slide_A{n}.mp4','prof'),P(f'A{n}',SC+f'A{n}.mp4')]
        if n==6:L.append(P('M6',SC+'M6.mp4',trim=3.6))
        L+=[P(f'R{n}',SC+f'R{n}.mp4'),P(f'Q{n}',SC+f'Q{n}.mp4')]
    L+=[P('GL',SC+'GL.mp4'),P('RF',SC+'RF.mp4'),P('VER',SC+'VER.mp4'),P('SIGF',SIGF,'sig'),P('CI',SC+'CI.mp4'),P('C',SC+'C.mp4')]
    return L
TS=1.0
def build(L,tag,d=0.3,audio_only=False):
    for x in L:
        x['dur']=dur(x['path']);
        if x['trim']:x['dur']-=0.4;x['trim']=x['dur']
    n=len(L);ins=[];vf=[];af=[]
    for i,x in enumerate(L):
        ins+=['-i',x['path']]
        t=f',trim=0:{x["trim"]:.3f},setpts=PTS-STARTPTS' if x['trim'] else ''
        vf.append(f'[{i}:v]fps=30,scale=1920:1080,format=yuv420p,settb=1/30{t}[v{i}]')
        a=f',atrim=0:{x["trim"]:.3f},asetpts=PTS-STARTPTS' if x['trim'] else ''
        af.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo:sample_fmts=fltp{a}[a{i}]')
    cum=L[0]['dur'];J=[];starts=[0.0]
    vc='[v0]';ac='[a0]'
    for i in range(1,n):
        off=cum-d;J.append(off);starts.append(off)
        vf.append(f'{vc}[v{i}]xfade=transition=fade:duration={d}:offset={off:.3f}[x{i}]');vc=f'[x{i}]'
        af.append(f'{ac}[a{i}]acrossfade=d={d}:c1=tri:c2=tri[y{i}]');ac=f'[y{i}]'
        cum+=L[i]['dur']-d
    tot=cum
    # trans.wav
    tr=[]
    for i,j in enumerate(J):
        st=j-0.15 if L[i]['kind']=='prof' else max(0,j-TS)
        tr.append(st)
    k=n
    ins+=['-i',SND+'trans.wav'];tw=n
    fl=[]
    for i,st in enumerate(tr): fl.append(f'[{tw}:a]volume=0.9,adelay={int(st*1000)}|{int(st*1000)}[t{i}]')
    mix=f'{ac}'+''.join(f'[t{i}]' for i in range(len(tr)))+f'amix=inputs={len(tr)+1}:normalize=0:dropout_transition=0,atrim=0:{tot:.3f}[ao]'
    os.makedirs(OUT,exist_ok=True)
    spl=f'[{tw}:a]asplit={len(tr)}'+''.join(f'[ts{i}]' for i in range(len(tr)))
    fl=[f'[ts{i}]volume=0.9,aformat=channel_layouts=stereo,aresample=48000,adelay={int(st*1000)}|{int(st*1000)}[t{i}]' for i,st in enumerate(tr)]
    fc=';'.join(([] if audio_only else vf)+af+[spl]+fl+[mix])
    open(OUT+f'fc_{tag}.txt','w').write(fc)
    if audio_only:
        a=OUT+f'{tag}_audio.wav'
        subprocess.run(['ffmpeg','-v','error','-y']+[x for x in ins if True]+['-filter_complex_script',OUT+f'fc_{tag}.txt','-map','[ao]','-c:a','pcm_s16le',a],check=True);print('audio ok',tag);return
    o=OUT+f'{tag}_raw.mp4'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex_script',OUT+f'fc_{tag}.txt','-map',vc,'-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',o],check=True)
    tl=[[x['name'],round(starts[i],3),round(x['dur']-(d if i<n-1 else 0),3)] for i,x in enumerate(L)]
    json.dump(tl,open(OUT+f'tl_{tag}.json','w'));print('ok',tag,round(tot,2),flush=True)
if __name__=='__main__':
    which=sys.argv[1]
    if len(sys.argv)>2:
        TS=1.7
        build(part1() if which=='1' else part2(),'P'+which+'a',audio_only=True)
    else: build(part1() if which=='1' else part2(),'P'+which)
