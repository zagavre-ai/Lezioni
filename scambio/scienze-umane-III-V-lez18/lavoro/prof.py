import sys,os,json,subprocess
sys.path.insert(0,'/tmp/w/b')
from lib import *; from slides import S,EV; from words import load
d,W=load()
SRC='/tmp/w/dl/video.mp4'; FPS=30
RANGES={0:(0,16),1:(17,78),2:(79,125),3:(126,202),4:(203,277)}
PAGES={sid:3+i for i,sid in enumerate(S)}  # slide id -> numero pagina
def piece_segments(k, lead):
    a,b=RANGES[k]; first=d[a]; last=d[b]
    gap_prev = first['inizio']-(d[a-1]['fine'] if a else 0)
    lead=min(lead, max(0.0,gap_prev-0.3))
    t0=max(0,first['inizio']-0.15-lead)
    t1=last['fine']+min(0.3,0.5*((d[b+1]['inizio']-last['fine']) if b+1<len(d) else 1))
    # intervalli sorgente, tagliando le pause > 2.5 s (a ~1 s)
    iv=[];cur=t0
    for i in range(a+1,b+1):
        g=d[i]['inizio']-d[i-1]['fine']
        if g>2.5:
            iv.append((cur,d[i-1]['fine']+0.5)); cur=d[i]['inizio']-0.5
    iv.append((cur,t1))
    return iv,lead,t0
def mapt(iv,t):
    o=0
    for a,b in iv:
        if t<a: return o
        if t<=b: return o+t-a
        o+=b-a
    return o
def cover_body(box, page=1, active=None):
    e=html.escape
    h=chrome(page)+'<div class=lab>SCIENZE UMANE · VIDEOLEZIONE</div>'
    h+='<div class=title style="top:200px;font-size:84px;width:1290px;line-height:1.04;text-transform:uppercase">Il mondo del lavoro e le sue trasformazioni</div><div class=bar style="top:410px"></div>'
    h+='<div class=argc style="position:absolute;left:80px;top:470px;width:1305px;background:#fff;border:2px solid #dfe6f0;border-radius:22px;box-shadow:0 10px 30px rgba(60,72,95,.10);padding:26px 40px 30px 40px"><div style="font-weight:700;font-size:24px;letter-spacing:3px;color:#2060AF;margin-bottom:14px">ARGOMENTI</div><div style="columns:2;column-gap:40px;font-size:34px;line-height:1.5">'
    for k in range(1,5): h+=f'<div style="break-inside:avoid">• {e(TOPICS[k])}</div>'
    h+='</div></div>'
    if box: h+='<div class=cam></div><div class=band><div class=n>Giorgio Mazzotti</div><div class=r>PROF. DI SCIENZE UMANE</div></div>'
    return h
def prof_piece(k, events, outname, lead=0.7, startstate=None):
    iv,lead,t0=piece_segments(k,lead)
    D=sum(b-a for a,b in iv); N=round(D*FPS)
    # stati
    states=[]  # (t_out, png)
    if k==0: states=[(0,f'{B}/png/COVER_BOX.png')]
    else:
        for (t,sid,c) in events:
            to=mapt(iv,t-0.0)
            if to<0: continue
            states.append((to,f'{B}/png/{sid}_{c}.png'))
        states.sort()
        states[0]=(0,states[0][1])
        # dedup stesso png consecutivo
        dd=[]
        for t,p in states:
            if dd and dd[-1][1]==p: continue
            dd.append((t,p))
        states=dd
    lst=f'{B}/seg/{outname}.txt'
    with open(lst,'w') as f:
        for i,(t,p) in enumerate(states):
            nt=states[i+1][0] if i+1<len(states) else D+1
            f.write(f"file '{p}'\nduration {nt-t:.4f}\n")
        f.write(f"file '{states[-1][1]}'\n")
    n=len(iv)
    ins=['-f','concat','-safe','0','-i',lst,'-loop','1','-i',f'{B}/mask.png']
    for a,b in iv: ins+=['-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',SRC]
    SW=44.6; vi=[]
    for a,b in iv:
        if a<SW<b: vi+=[(a,SW,'670:414'),(SW,b,'850:338')]
        else: vi.append((a,b,'670:414' if b<=SW else '850:338'))
    ins=['-f','concat','-safe','0','-i',lst,'-loop','1','-i',f'{B}/mask.png']
    for a,b,c in vi: ins+=['-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',SRC]
    fc=''.join(f"[{2+i}:v]setpts=PTS-STARTPTS,crop=184:138:{c}[w{i}];" for i,(a,b,c) in enumerate(vi))
    nv=len(vi)
    fc+=''.join(f'[w{i}]' for i in range(nv))+f"concat=n={nv}:v=1:a=0,fps={FPS},scale=412:309:flags=lanczos,eq=contrast=1.04:saturation=1.06,unsharp=5:5:0.5,format=yuva420p[cam];"
    fc+="[1:v]format=gray[mk];[cam][mk]alphamerge[camr];"
    fc+=f"[0:v]fps={FPS},format=yuv420p[bg];[bg][camr]overlay=1428:148:format=auto,fade=t=in:st=0:d=0.35,fade=t=out:st={D-0.35:.3f}:d=0.35,format=yuv420p[v]"
    mp4=f'{B}/seg/{outname}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[v]','-frames:v',str(N),'-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r',str(FPS),mp4],check=True)
    # audio
    af=''.join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}];" for i,(a,b) in enumerate(iv))
    af+=''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1"
    # lead: silenzia la sorgente nei primi 'lead' secondi (le prime parole partono dopo) e mescola trans
    af+=f",volume=enable='lt(t,{max(lead-0.02,0):.3f})':volume=0,apad=whole_dur={N/FPS:.4f},atrim=0:{N/FPS:.4f}[pa];"
    af+="[1:a]atrim=0:0.9,afade=t=out:st=0.55:d=0.35,volume=0.9,apad=whole_dur=%.4f,atrim=0:%.4f[tr];[pa][tr]amix=inputs=2:normalize=0:duration=first,aformat=sample_fmts=s16:sample_rates=48000:channel_layouts=stereo[o]"%(N/FPS,N/FPS)
    wav=f'{B}/seg/{outname}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}/clean.wav','-i','/home/user/Lezioni/kit/suoni/trans.wav','-filter_complex',af,'-map','[o]',wav],check=True)
    return dict(mp4=mp4,wav=wav,dur=N/FPS,iv=iv,t0=t0,lead=lead)
if __name__=='__main__':
    from PIL import Image,ImageDraw
    m=Image.new('L',(412,309),0);ImageDraw.Draw(m).rounded_rectangle((0,0,411,308),14,fill=255);m.save(f'{B}/mask.png')
    jobs=[]
    write('COVER_BOX',cover_body(True));jobs.append(dict(html=f'{B}/html/COVER_BOX.html',out=f'{B}/png/COVER_BOX.png'))
    write('COVER',cover_body(False));jobs.append(dict(html=f'{B}/html/COVER.html',out=f'{B}/png/COVER.png'))
    for sid in S:
        for a in range(len(S[sid]['cards'])):
            nm=f'{sid}_{a}';write(nm,slide_body(sid,S,a,PAGES.get(sid,3)));jobs.append(dict(html=f'{B}/html/{nm}.html',out=f'{B}/png/{nm}.png'))
    render(jobs)
    import pickle
    res={}
    for k in range(0,5):
        res[k]=prof_piece(k,EV.get(k,[]),f'P{k}');print(k,res[k]['dur'],res[k]['lead'],len(res[k]['iv']),flush=True)
    pickle.dump(res,open(f'{B}/prof_res.pkl','wb'))
