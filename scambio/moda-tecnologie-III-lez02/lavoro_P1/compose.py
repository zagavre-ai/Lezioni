import json,subprocess,sys
k=sys.argv[1]
M=json.load(open('../p1/slides/manifest.json'))[k]
st=M['states'];dur=M['dur']
N=round(dur*30)
lines=[];acc=0.0;tot=0
for i,s in enumerate(st):
    t1=st[i+1]['t0'] if i+1<len(st) else dur
    n=round(t1*30)-tot; n=max(n,1); tot+=n
    lines.append(f"file '{s['png']}'\nduration {n/30:.6f}")
lines.append(f"file '{st[-1]['png']}'")
open(f'../p1/seq_{k}.txt','w').write('\n'.join(lines))
d=N/30
fc=("[0:v]fps=30[b];[1:v]format=yuva420p[t];[2:v]format=gray[m];[t][m]alphamerge[tm];[b][tm]overlay=1594:154:format=auto,"
    f"fade=t=in:st=0:d=0.3,fade=t=out:st={d-0.3:.3f}:d=0.3,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'../p1/seq_{k}.txt','-i',f'../p1/tondo_{k}.mp4','-loop','1','-i','../p1/mask.png',
  '-filter_complex',fc,'-map','[v]','-frames:v',str(N),'-r','30','-c:v','libx264','-crf','19','-preset','veryfast','-an',f'../p1/D_{k}.mp4'],check=True)
print(k,N,N/30)
