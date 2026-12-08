import json,subprocess,sys,os
sys.path.insert(0,'.')
from teacher import RANGES,keep,omap_fn
def eventi():
    P=json.load(open('piano_slide.json')); ev=[]
    for a,L in P.items():
        for s in L:
            sid=s['sid']
            if not s['cards']: ev.append((s['start'],f'sl/{sid}_0.png'))
            else:
                for k,t in enumerate(s['cards']): ev.append((t if k else s['start'],f'sl/{sid}_{k}.png'))
    return sorted(ev)
def comp(name,out):
    a,b=RANGES[name]; iv=keep(a,b); f=omap_fn(iv); dur=f.dur; n=int(round(dur*30))
    if name=='DINTRO': st=[(0.0,'sl/cover_cam.png')]
    else:
        ev=[e for e in eventi() if e[0]<b]; cur=None; st=[]
        for t,p in ev:
            if t<=a: cur=p
            else: st.append((f(t),p))
        st=[(0.0,cur)]+st
        # unisci stati con durata < 1 fotogramma
    # spezzoni da max 90 s (memoria): ogni spezzone = stato fisso + riquadro tagliato dal video del docente
    bounds=[]
    for k,(t,p) in enumerate(st):
        t1=st[k+1][0] if k+1<len(st) else dur
        x=t
        while x<t1-1e-6:
            y=min(t1,x+90); bounds.append((x,y,p)); x=y
    os.makedirs(f'out/{name}_c',exist_ok=True); parts=[]
    fr0=0
    jj=0;prevp=None
    for k,(x,y,p0) in enumerate(bounds):
        jj=0 if p0!=prevp else jj+1; prevp=p0
        p=p0.replace('.png','f.png') if (jj%2==1 and os.path.exists(p0.replace('.png','f.png'))) else p0
        f0=int(round(x*30)); f1=int(round(y*30)) if k+1<len(bounds) else n
        nn=f1-f0
        if nn<=0: continue
        o=f'out/{name}_c/{k:04d}.mp4'
        if not (os.path.exists(o+'.ok') and open(o+'.ok').read()==p):
            subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',p,'-ss',f'{f0/30:.4f}','-i',f'out/{name}_cam.mp4','-loop','1','-framerate','30','-i','mask.png','-filter_complex',
              "[0:v]format=yuv420p[bg];[1:v]format=yuva420p[c];[c][2:v]alphamerge=shortest=1[cm];[bg][cm]overlay=1428:148:shortest=1,format=yuv420p[v]",
              '-map','[v]','-frames:v',str(nn),'-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-g','60','-pix_fmt','yuv420p','-an',o],check=True)
            open(o+'.ok','w').write(p)
        parts.append(o)
    open(f'out/{name}_c/l.txt','w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in parts))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'out/{name}_c/l.txt','-c','copy',out],check=True)
if __name__=='__main__':
    for nm in sys.argv[1:]: comp(nm,f'out/{nm}_v.mp4'); print('comp',nm,flush=True)
