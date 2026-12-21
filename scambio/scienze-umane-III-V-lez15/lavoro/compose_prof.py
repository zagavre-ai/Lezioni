import json,subprocess,os,sys
ev=json.load(open('eventi.json'))
cuts=json.load(open('cuts.json'))['cuts']
def cl(t):
    r=t
    for a,b in cuts:
        if t>=b: r-=(b-a)
        elif t>a: r-=(t-a)
    return r
ST=[36.14,346.57,960.04,1477.39]
EN=[344.97,958.49,1475.1,1868.4]
CS=[cl(x) for x in ST];CE=[cl(x) for x in EN]
json.dump([CS,CE],open('bnd_clean.json','w'))
os.makedirs('prof',exist_ok=True)
sel=[int(a) for a in sys.argv[1:]] or [1,2,3,4]
for n in sel:
    A,B=CS[n-1],CE[n-1]
    OB=[cl(x) for x in [36.64,347.07,960.54,1477.89,1869.03]]
    items=[list(e) for e in ev if e[0]>=OB[n-1]-0.01 and e[1]<=OB[n]+0.01]
    items=[e for e in items if e[1]>A+0.01 and e[0]<B-0.01]
    items[0][0]=A;items[-1][1]=B
    lst=[];t=A;fr=0
    # durate allineate alla griglia a 30 fps
    for (a,b,p,k) in items:
        f0=round((a-A)*30);f1=round((b-A)*30)
        d=(f1-f0)/30
        if d<=0: continue
        lst.append(f"file '/home/user/w/build/slides/{p}_{k}.png'\nduration {d:.4f}")
    lst.append(lst[-1].split('\n')[0])
    open(f'prof/l{n}.txt','w').write('\n'.join(lst))
    D=round((B-A)*30)/30
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'prof/l{n}.txt','-ss',f'{A:.4f}','-t',f'{D:.4f}','-i','cam_clean.mkv',
      '-filter_complex','[0:v]fps=30,scale=1920:1080,format=yuv420p[bg];[1:v]crop=412:309:0:0,format=yuv420p[cam];[bg][cam]overlay=1428:148:shortest=1[v];[1:a]volume=5.9dB,alimiter=limit=0.84:attack=3:release=60:level=disabled[a]',
      '-map','[v]','-map','[a]','-t',f'{D:.4f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','16','-c:a','pcm_s16le','-threads','3',f'prof/N{n}.mkv'],check=True)
    print(n,A,B,D)
