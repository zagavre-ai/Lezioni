# -*- coding: utf-8 -*-
# Unione di pezzi con dissolvenza video (xfade) + dissolvenza audio + trans.wav a ogni cambio di pezzo.
import subprocess, os
TR = 0.3
def sh(cmd): return subprocess.run(cmd, check=True, capture_output=True, text=True)
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def join(files, out, final=False, trans='/home/user/Lezioni/kit/suoni/trans.wav', tr=TR):
    ds = [dur(f) for f in files]; n = len(files)
    ins = []; fl = []
    for f in files: ins += ['-i', f]
    ins += ['-i', trans]
    for i in range(n): fl.append(f"[{i}:v]fps=30,settb=1/30,setpts=N/30/TB,setsar=1,format=yuv420p[iv{i}]")
    for i in range(n): fl.append(f"[{i}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[ia{i}]")
    starts = [0.0]; cur = ds[0]; vlast = 'iv0'; alast = 'ia0'; marks = []
    for k in range(1, n):
        off = cur - tr
        fl.append(f"[{vlast}][iv{k}]xfade=transition=fade:duration={tr}:offset={off:.4f}[xv{k}]")
        fl.append(f"[{alast}][ia{k}]acrossfade=d={tr}:c1=tri:c2=tri[xa{k}]")
        vlast = f'xv{k}'; alast = f'xa{k}'; starts.append(off); marks.append(off); cur = off + ds[k]
    # trans.wav a ogni cambio di pezzo
    if marks:
        for j, m in enumerate(marks):
            fl.append(f"[{n}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=-8dB,adelay={int(m*1000)}|{int(m*1000)}[t{j}]")
        fl.append(f"[{alast}]" + ''.join(f'[t{j}]' for j in range(len(marks))) + f"amix=inputs={len(marks)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.85[aout]")
    else: fl.append(f"[{alast}]anull[aout]")
    enc = (['-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart']
           if final else ['-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000'])
    sh(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map',f'[{vlast}]','-map','[aout]','-r','30',*enc,out])
    return starts, cur
