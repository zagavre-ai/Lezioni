import json, os, subprocess, numpy as np, wave, shutil, glob
import render
B='/home/user/work/build'; W='/home/user/work'
SRC=W+'/mat/Lezione 16/Lezione 16 - Lavorazione.mp4'
PEZZI=json.load(open(B+'/pezzi.json')); LT=json.load(open(B+'/lt.json'))
ALL=json.load(open(B+'/allineo.json'))
SR=48000; G=1/30
os.makedirs(B+'/out',exist_ok=True)
# pagine: inizio sul video (s); tipo figura se immagine grande e poco testo
PST={1:0,2:10,3:127,4:128.5,5:304,6:444.5,7:511,8:620.5,9:622,10:659,11:768,12:894,13:919,14:991,15:1028,16:1076,17:1104.5,18:1166.5,19:1168,20:1338,21:1458,22:1582,23:1590,24:1720,25:1822.5,26:1830,27:1928,28:1966,29:2022,30:2026,31:2163,32:2226,33:2357,34:2405.5,35:2542,36:2578,37:2645,38:2648.5,39:2730.5,40:2740,41:2874,42:2911,43:2913,44:3048,45:3050,46:3080,47:3184.5,48:3314,49:3333.5,50:3335,51:3337.5,52:3338.5,53:3429,54:3588}
FIG=[3,6,7,8,9,12,13,14,15,16,17,18,22,25,27,28,29,31,35,36,37,38,39,41,42,44,48,49,50,51]
def figure_intervals(a,b,minlen=12):
    out=[]
    ks=sorted(PST)
    for k in FIG:
        t0=PST[k]; t1=PST[k+1] if k+1 in PST else 3672
        if t1-t0<minlen: continue
        if t1<=a or t0>=b: continue
        out.append((k,max(t0,a),min(t1,b)))
    return out
def best_img(k):
    v=f'{W}/svg/p{k:02d}.svg'
    if os.path.exists(v): return v
    p=f'{W}/img2/p{k:02d}.png'
    return p if os.path.exists(p) else None
def snap(x): return round(x*30)/30
def ranges_of(name):
    r=[[snap(a),snap(b)] for a,b in PEZZI[name]]
    ld,tl=LT.get(name,[0,0]); r[0][0]=snap(r[0][0]-ld); r[-1][1]=snap(r[-1][1]+tl)
    return r
def s2o(rg,t):
    o=0.0
    for a,b in rg:
        if t<a: return o          # nel taglio -> inizio del range successivo
        if t<=b: return o+(t-a)
        o+=b-a
    return o
def piece_dur(name): return sum(b-a for a,b in ranges_of(name))
X=None
def audio_piece(name):
    global X
    if X is None:
        X=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',W+'/aud/pulito.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    parts=[]
    for a,b in ranges_of(name):
        x=X[int(round(a*SR)):int(round(b*SR))].copy(); n=int(0.012*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); parts.append(x)
    y=np.concatenate(parts)*10**(0.6/20)
    y=np.clip(y,-0.89,0.89)
    p=f'{B}/out/{name}_a.wav'
    with wave.open(p,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes())
    return p
def mask_png():
    p=B+'/out/mask140.png'
    if not os.path.exists(p):
        from PIL import Image, ImageDraw
        s=4; im=Image.new('L',(140*s,140*s),0); ImageDraw.Draw(im).ellipse((0,0,140*s-1,140*s-1),fill=255); im.resize((140,140),Image.LANCZOS).save(p)
    return p
CX,CY,R=810,437,30   # tondino nel video sorgente
CIRC=(1600,160)      # posizione del tondo nella scena (140 px)
def prof_piece(name,titolo,keys,page0,label='LA PROFESSORESSA SPIEGA',workers=3,skip_render=False):
    rg=ranges_of(name); dur=piece_dur(name); a0=rg[0][0]; b1=rg[-1][1]
    cards=[]
    for r in ALL:
        if a0-0.2<=r['t']<=b1-1.5:
            cards.append({'t':round(s2o(rg,r['t'])+0.15,2),'html':r['testo']})
    figs=[]
    for k,t0,t1 in figure_intervals(a0,b1):
        im=best_img(k)
        if im: figs.append({'t0':round(s2o(rg,t0),2),'t1':round(s2o(rg,t1),2),'src':im,'pagina':k})
    figs=[f for f in figs if f['t1']-f['t0']>=10]
    data={'label':label,'title':titolo,'keys':keys,'page0':page0,'dur':dur,'cards':cards,'figs':figs}
    od=f'{B}/out/{name}_fr'
    if not skip_render:
        shutil.rmtree(od,ignore_errors=True)
        N,nr,meta=render.render_scene('prof.html',data,dur,od,workers=workers)
    else: meta=None
    ap=audio_piece(name)
    # ffmpeg: scena + tondo + audio
    flt=[];lab=[]
    for i,(a,b) in enumerate(rg):
        flt.append(f'[1:v]trim=start={a:.4f}:end={b:.4f},setpts=PTS-STARTPTS,fps=30,crop={2*R}:{2*R}:{CX-R}:{CY-R},scale=140:140:flags=lanczos,unsharp=5:5:0.8[c{i}]'); lab.append(f'[c{i}]')
    flt.append(''.join(lab)+f'concat=n={len(rg)}:v=1:a=0[cc]')
    flt.append('[cc]format=rgba[cr];[2:v]format=gray[mk];[cr][mk]alphamerge[cm]')
    ld,tl=LT.get(name,[0,0]); fi=min(0.3,ld+0.15); fo=min(0.3,tl+0.3)
    flt.append(f'[0:v][cm]overlay={CIRC[0]}:{CIRC[1]}:shortest=1,format=yuv420p,fade=t=in:st=0:d={fi:.2f}:color=white,fade=t=out:st={dur-fo:.3f}:d={fo:.2f}:color=white[v]')
    out=f'{B}/out/{name}.mkv'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',od+'/lista.txt','-i',SRC,'-loop','1','-i',mask_png(),'-i',ap,
        '-filter_complex',';'.join(flt),'-map','[v]','-map','3:a','-ac','2','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le','-t',f'{dur:.3f}',out],check=True)
    return {'file':out,'dur':dur,'meta':meta,'data':data}
