# -*- coding: utf-8 -*-
import json, os, subprocess
from core import Browser, fa, FPS, frame_times, scrivi_concat
ABSP=os.path.abspath
def sh(c): subprocess.run(c,check=True)
def durata(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def audio_filtri(dur,voci,jing,vox_fade):
    ins=[];flt=[];k=0
    for w,st in voci:
        dv=durata(w); ins+=['-i',w]
        flt.append(f"[{k}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,afade=t=in:d={vox_fade[0]},afade=t=out:st={dv-vox_fade[1]:.3f}:d={vox_fade[1]},adelay={int(st*1000)}|{int(st*1000)}[a{k}]"); k+=1
    for w,st,g in jing:
        ins+=['-i',w]; flt.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(st*1000)}|{int(st*1000)}[a{k}]"); k+=1
    ins+=['-f','lavfi','-t',f'{dur:.3f}','-i','anullsrc=r=48000:cl=stereo']
    flt.append(f"[{k}:a]anull[a{k}]"); k+=1
    mix=''.join(f'[a{i}]' for i in range(k))+f"amix=inputs={k}:normalize=0:duration=first,atrim=duration={dur:.3f}[ao]"
    return ins,flt+[mix],k
def remux(d,dur,voci,jing,vox_fade):
    os.replace(f'{d}/pezzo.mp4',f'{d}/vecchio.mp4')
    ins,flt,k=audio_filtri(dur,voci,jing,vox_fade)
    out=f'{d}/pezzo.mp4'
    sh(['ffmpeg','-v','error','-y']+ins+['-i',f'{d}/vecchio.mp4','-filter_complex',';'.join(flt),'-map',f'{k}:v','-map','[ao]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{dur:.4f}',out])
    os.remove(f'{d}/vecchio.mp4'); return out,dur
def render_kscene(nome,data,dur,voci,jing,eventi,wd='out',vox_fade=(0.02,0.04)):
    """voci: [(wav,start)], jing: [(wav,start,gain_db)], eventi: istanti di animazione"""
    dur=fa(dur); d=f'{wd}/{nome}'; os.makedirs(d,exist_ok=True); data=dict(data); data['dur']=dur
    if os.environ.get('REMUX') and os.path.exists(f'{d}/pezzo.mp4'):
        return remux(d,dur,voci,jing,vox_fade)
    with Browser() as B:
        B.load('scene/kscene.html'); B.pg.evaluate("d=>setData(d)",data)
        ts=frame_times(eventi+[0],dur,pre=0.05,post=0.8)
        if data.get('dark'): ts=sorted(set(ts)|{k/ FPS for k in range(0,int(dur*FPS),3)})   # sfondo animato: 10 fps
        frames=[]
        for t in ts:
            fn=f'{d}/f{int(round(t*FPS)):05d}.png'
            if not os.path.exists(fn):
                B.pg.evaluate(f"render({t})"); B.pg.screenshot(path=fn)
            frames.append((t,fn))
    scrivi_concat(frames,dur,f'{d}/lista.txt')
    ins,flt0,k=audio_filtri(dur,voci,jing,vox_fade); mix=flt0[-1]; flt=flt0[:-1]
    col='0B1530' if data.get('dark') else 'white'
    vf=f"[{k}:v]format=yuv420p,fps=30,fade=t=in:st=0:d=0.3:color={col},fade=t=out:st={dur-0.3:.3f}:d=0.3:color={col},trim=duration={dur:.4f}[vo]"
    out=f'{d}/pezzo.mp4'
    sh(['ffmpeg','-v','error','-y']+ins+['-f','concat','-safe','0','-i',f'{d}/lista.txt','-filter_complex',';'.join(flt+[mix,vf]),'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{dur:.4f}',out])
    import glob
    for f in glob.glob(f'{d}/f*.png'): os.remove(f)
    return out,dur
