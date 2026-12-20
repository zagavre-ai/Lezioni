# -*- coding: utf-8 -*-
import json, os, subprocess, numpy as np
from util import *
SRC = '/home/user/w/mat/lez11.mp4'; OUT = '/home/user/w/b/doc'
AF = 'highpass=f=70,afftdn=nr=5:nf=-45:tn=0'
def clip(nome, T):
    keep = T['keep']; vs = []; ws = []; mp = []; off = 0.0
    for i, (a, b) in enumerate(keep):
        n = round((b - a) * 30); d = n / 30
        v = '%s/%s_s%d.mp4' % (OUT, nome, i); w = '%s/%s_s%d.wav' % (OUT, nome, i)
        sh(['ffmpeg', '-y', '-v', 'error', '-ss', '%.4f' % a, '-i', SRC, '-t', '%.4f' % d, '-vf',
            "fps=30,crop=184:138:848:338,scale=412:310:flags=lanczos,eq=contrast=1.05:saturation=1.08:brightness=0.015,unsharp=5:5:0.5:5:5:0.0",
            '-frames:v', str(n), '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '13', '-pix_fmt', 'yuv420p', v])
        sh(['ffmpeg', '-y', '-v', 'error', '-ss', '%.4f' % a, '-i', SRC, '-t', '%.4f' % d, '-vn', '-ac', '1', '-ar', '48000', '-af', 'apad=whole_dur=%.4f,atrim=0:%.4f' % (d, d), '-c:a', 'pcm_s16le', w])
        vs.append(v); ws.append(w); mp.append((a, b, off)); off += d
    open(OUT + '/%s_v.txt' % nome, 'w').write(''.join("file '%s'\n" % v for v in vs))
    open(OUT + '/%s_w.txt' % nome, 'w').write(''.join("file '%s'\n" % w for w in ws))
    v = '%s/%s_cam.mp4' % (OUT, nome); raw = '%s/%s_raw.wav' % (OUT, nome)
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', OUT + '/%s_v.txt' % nome, '-c', 'copy', v])
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', OUT + '/%s_w.txt' % nome, '-c', 'copy', raw])
    n = round(off * 30) / 30
    audio_a_durata(raw, '%s/%s.wav' % (OUT, nome), n, AF + ',afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.04' % (n - 0.04))
    json.dump(mp, open('%s/%s_map.json' % (OUT, nome), 'w'))
    for x in vs + ws: os.remove(x)
    return n, dur(v)
if __name__ == '__main__':
    T = json.load(open(OUT + '/tagli.json'))
    for nome in T:
        if os.path.exists('%s/%s.wav' % (OUT, nome)): continue
        print(nome, clip(nome, T[nome]), flush=True)
