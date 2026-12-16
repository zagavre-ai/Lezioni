import json,os,subprocess,sys
cards=json.load(open('cards_al.json')); slides=json.load(open('slides.json')); blocks=json.load(open('blocks.json'))
PNG='/tmp/claude-0/s/954063192707/scratchpad/png'; OUT='/tmp/claude-0/s/954063192707/scratchpad/prof'; os.makedirs(OUT,exist_ok=True)
SRC='/tmp/claude-0/s/954063192707/scratchpad/lez8/orig.mp4'
# tempi carta: spread dei gruppi con stesso tempo
T=[c['t'] for c in cards]; i=0
while i<len(T):
    j=i
    while j+1<len(T) and abs(T[j+1]-T[i])<0.05: j+=1
    if j>i:
        nxt=T[j+1] if j+1<len(T) else T[i]+8
        step=min(2.5,(nxt-T[i])/(j-i+1))
        for k in range(i,j+1): T[k]=T[i]+(k-i)*step
    i=j+1
for k in range(1,len(T)):
    if T[k]<T[k-1]+0.6: T[k]=T[k-1]+0.6
slide_of={};pos_in={}
for s in slides:
    for k,ci in enumerate(s['cards']): slide_of[ci]=s['id']; pos_in[ci]=k
def active(t):
    a=0
    for i in range(len(T)):
        if T[i]<=t: a=i
        else: break
    return a
def frames(a,b):
    """lista (png,durata) da tempo a a b"""
    ev=[];t=a;ci=active(a);L=[]
    def png(ci,p=None): return f"{PNG}/s{slide_of[ci]:03d}_{pos_in[ci]}_{'' if p is None else int(p*100)}.png"
    L.append([png(ci),0]); cur=t
    nxt=[i for i in range(len(T)) if T[i]>a and T[i]<b]
    for i in nxt:
        L[-1][1]=round(T[i]-cur,3)+0.0; cur=T[i]
        for p in (0.25,0.5,0.75): L.append([png(i,p),0.1]); cur+=0.1
        L.append([png(i),0])
    L[-1][1]=round(b-cur,3)
    # correggi durate negative
    out=[(f,max(d,0.034)) for f,d in L if d>0]
    return out
def build(name,a,b,tx=1660,ty=270,still=None):
    f=f"{OUT}/{name}.mp4"
    if os.path.exists(f): return f
    lst=f"{OUT}/{name}.txt"
    with open(lst,'w') as fh:
        L=[(still,round(b-a,3))] if still else frames(a,b)
        for p,d in L: fh.write(f"file '{p}'\nduration {d}\n")
        fh.write(f"file '{L[-1][0]}'\n")
    D=144
    fc=(f"[1:v]crop=60:60:779:407,hqdn3d=1.2:1.2:3:3,scale={D}:{D}:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.06,format=rgba[t];"
        f"[2:v]format=gray[m];[t][m]alphamerge[tc];"
        f"[0:v]fps=30,format=yuv420p[bg];[bg][3:v]overlay={tx-100}:{ty-100}:format=auto[b1];[b1][tc]overlay={tx-D//2}:{ty-D//2}:format=auto,fade=t=in:st=0:d=0.3,fade=t=out:st={b-a-0.3:.3f}:d=0.3[v]")
    af=f"highpass=f=70,afftdn=nr=5:nf=-45,aresample=48000,afade=t=in:d=0.1,afade=t=out:st={b-a-0.2:.3f}:d=0.2"
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-ss',str(a),'-t',str(round(b-a,3)),'-i',SRC,'-loop','1','-framerate','30','-i','mask.png','-loop','1','-framerate','30','-i','ring.png',
      '-filter_complex',fc,'-map','[v]','-map','1:a','-af',af,'-t',str(round(b-a,3)),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-sc_threshold','0','-c:a','aac','-b:a','192k','-ar','48000',f],check=True)
    return f
if __name__=='__main__':
    names=sys.argv[1:]
    res={}
    for bl in blocks:
        if bl['nome']=='intro' or (names and bl['nome'] not in names): continue
        for k,(a,b) in enumerate(bl['subs']):
            n=f"{bl['nome']}_{k}"; build(n,a,b); res[n]=(a,b)
    json.dump(res,open('prof_files.json','w'))
