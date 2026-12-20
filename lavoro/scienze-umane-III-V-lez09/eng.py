import sys, os, json, subprocess, math, wave, hashlib, shutil, re
sys.path.insert(0, '/home/user/work/b')
from lib import *
import numpy as np
from PIL import Image

B = '/home/user/work/b'
SC = B + '/sc'; os.makedirs(SC, exist_ok=True)
ST = B + '/st'; os.makedirs(ST, exist_ok=True)       # stati (png)
VOX = B + '/vox'; os.makedirs(VOX, exist_ok=True)    # voci Kore ricevute
SRC = W + '/mat/LEZ9.mp4'
SND = K + '/suoni'
FR = 30
DARK = '0B1530'


def voice(name, words_text=None):
    """percorso della voce Kore; se manca crea un segnaposto muto di durata stimata"""
    f = f'{VOX}/{name}.wav'
    if os.path.exists(f):
        return f, True
    txt = words_text or ''
    d = max(2.0, len(txt.split()) / 2.55)
    g = f'{VOX}/_seg_{name}.wav'
    if not os.path.exists(g):
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono', '-t', f'{d:.2f}', g])
    return g, False


def mix_audio(parts, total, out):
    """parts: [(wav, start_s, gain_db)] -> wav mono 48k lungo total"""
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
    fl = []
    for i, (f, t, g) in enumerate(parts):
        cmd += ['-i', f]
        fl.append(f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,volume={g}dB,adelay={int(t*1000)}|{int(t*1000)}[a{i}]')
    ins = '[0:a]' + ''.join(f'[a{i}]' for i in range(len(parts)))
    fl.append(f'{ins}amix=inputs={len(parts)+1}:normalize=0:duration=first,atrim=0:{total:.3f}[o]')
    cmd += ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', '-ac', '2', out]
    sh(cmd)


def states_video(states, out, base=None, total=None, fin=0.4, fout=0.4, audio=None, blobs=False):
    """states: [(png, durata_s)]; base: None (bianco) | 'dark' (blu scuro animato).
    Durata arrotondata a fotogrammi interi. audio: wav già della durata giusta."""
    n = [max(1, round(d * FR)) for _, d in states]
    tot = sum(n)
    lst = out + '.txt'
    with open(lst, 'w') as f:
        for (p, d), k in zip(states, n):
            f.write(f"file '{p}'\nduration {k/FR:.5f}\n")
        f.write(f"file '{states[-1][0]}'\n")
    col = 'white' if base != 'dark' else '0x' + DARK
    flt = []
    if base == 'dark':
        flt.append(f'[0:v]fps={FR},format=rgba[s]')
        flt.append('[1:v]format=yuv420p[bg]')
        flt.append('[bg][s]overlay=0:0:shortest=0:format=auto,format=yuv420p[v0]')
    else:
        flt.append(f'[0:v]fps={FR},format=yuv420p[v0]')
    flt.append(f"[v0]fade=t=in:st=0:d={fin}:color={col},fade=t=out:st={tot/FR-fout:.3f}:d={fout}:color={col}[v]")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst]
    if base == 'dark':
        cmd += ['-f', 'lavfi', '-i', f'movie={B}/dark_bg.mp4:loop=0,setpts=N/FRAME_RATE/TB,trim=duration={tot/FR+1},fps={FR}']
    if audio:
        cmd += ['-i', audio]
    cmd += ['-filter_complex', ';'.join(flt), '-map', '[v]']
    if audio:
        ai = 2 if base == 'dark' else 1
        cmd += ['-map', f'{ai}:a']
    cmd += ['-frames:v', str(tot), '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', str(FR)]
    if audio:
        cmd += ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-t', f'{tot/FR:.3f}']
    cmd += [out]
    sh(cmd)
    return tot / FR


def make_dark_bg():
    """sfondo blu scuro animato: 12 s in ciclo, cerchi morbidi che scivolano"""
    f = B + '/dark_bg.mp4'
    if os.path.exists(f):
        return
    from PIL import ImageFilter, ImageDraw
    W_, H_ = 2300, 1300
    bg = Image.new('RGB', (1920, 1080), '#0B1530')
    # gradiente leggero
    g = np.zeros((1080, 1920, 3), np.uint8)
    yy = np.linspace(0, 1, 1080)[:, None]
    g[..., 0] = (11 + 8 * yy).astype(np.uint8)
    g[..., 1] = (21 + 16 * yy).astype(np.uint8)
    g[..., 2] = (48 + 40 * yy).astype(np.uint8)
    Image.fromarray(g).save(B + '/dark_grad.png')
    bl = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(bl)
    for cx, cy, r, c in [(400, 300, 330, (32, 96, 175, 70)), (1700, 900, 420, (32, 96, 175, 55)), (1300, 250, 220, (255, 230, 0, 22)), (700, 1000, 260, (80, 140, 220, 38))]:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
    bl = bl.filter(ImageFilter.GaussianBlur(70))
    bl.save(B + '/dark_blobs.png')
    sh(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', B + '/dark_grad.png', '-loop', '1', '-i', B + '/dark_blobs.png', '-filter_complex',
        "[0:v][1:v]overlay=x='-190+120*sin(2*PI*t/12)':y='-110+70*cos(2*PI*t/12)',format=yuv420p[v]", '-map', '[v]', '-t', '12', '-r', str(FR),
        '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', f])


def scene_audio_check(a, total):
    return a


def finish(name, states, voice_parts, base=None, lead=0.5, tail=0.8, jingle=None, jingle_at=0.0, fin=0.4, fout=0.4, trans_start=True, trans_end=False, min_total=0):
    """Scena generata: voice_parts [(wav, start_offset)], jingle: nome file suoni. Durata = fine ultima voce + tail."""
    out = f'{SC}/{name}.mkv'
    return out
