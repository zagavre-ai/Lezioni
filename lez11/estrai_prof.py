# -*- coding: utf-8 -*-
# Per ogni pezzo: audio ripulito (wav 48k) + tondo (mp4 280x280) tagliati con le STESSE istruzioni (sincronismo). Salva la mappa tempo-originale -> tempo-pezzo.
import sys, json, subprocess, os
sys.path.insert(0, os.path.dirname(__file__))
from pezzi import *
SRC = f'{W}/L/Lezione 11/Lezione 11 - Micronutrienti.mp4'
OUT = f'{W}/prof'; os.makedirs(OUT, exist_ok=True)
FADE = 0.02
def intervalli(a, b):
    ti, to, cuts = edl(a, b); iv = []; cur = ti
    for c0, c1, gap, ff in cuts:
        iv.append((cur, c0)); cur = c1
    iv.append((cur, to)); return iv
def fai(n, a, b):
    if os.path.exists(f'{OUT}/{n}.ok'): return
    iv = intervalli(a, b)
    # sposta in/out nel silenzio più profondo (±0.12 s attorno al valore scelto)
    fv = []; fa = []
    for k, (x, y) in enumerate(iv):
        fv.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{k}]')
        fa.append(f'[0:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d={FADE},afade=t=out:st={max(0,y-x-FADE):.3f}:d={FADE}[a{k}]')
    nv = ''.join(f'[v{k}]' for k in range(len(iv))); na = ''.join(f'[a{k}]' for k in range(len(iv)))
    vf = 'crop=56:56:782:405,hqdn3d=1.2:1.2:4:4,scale=280:280:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.05:saturation=1.06:gamma=1.02'
    fc = ';'.join(fv + fa) + f';{nv}concat=n={len(iv)}:v=1:a=0,{vf}[V];{na}concat=n={len(iv)}:v=0:a=1,highpass=f=80,afftdn=nr=8:nf=-45:tn=0,aresample=48000[A]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',fc,'-map','[V]','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'{OUT}/{n}_tondo.mp4','-map','[A]','-c:a','pcm_s16le',f'{OUT}/{n}.wav'],check=True)
    # mappa tempi: per ogni intervallo, (orig_in, orig_out, out_in)
    m = []; t = 0.0
    for x, y in iv: m.append((x, y, t)); t += y - x
    json.dump(dict(iv=m, dur=t), open(f'{OUT}/{n}.map.json','w'))
    open(f'{OUT}/{n}.ok','w').close(); print(n, round(t,1), flush=True)
if __name__ == '__main__':
    for n, arg, a, b in PEZZI: fai(n, a, b)
