#!/usr/bin/env python3
"""Come sostituisci.py ma a pezzi (memoria bassa): codifica ogni pezzo con gli stessi parametri x264, poi concat in copia e audio originale in copia."""
import sys, json, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sostituisci as s
FPS = 30
X = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '30', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
     '-color_trc', 'bt709', '-color_range', 'tv', '-threads', '2', '-an']
vin, vout, spec = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
tmp = os.path.dirname(os.path.abspath(vout))
tot = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', vin], capture_output=True, text=True).stdout)
pieces, pos = [], 0
def seg(f0, f1, name):
    out = f'{tmp}/{name}.mp4'
    if not os.path.exists(out + '.ok'):
        a = (['-ss', f'{(f0 - 0.5) / FPS:.5f}'] if f0 > 0 else []) + ['-t', f'{(f1 - f0) / FPS:.5f}']
        subprocess.run(['nice', 'ffmpeg', '-y', '-v', 'error'] + a + ['-i', vin] + X + [out], check=True); open(out + '.ok', 'w').write('1')
    pieces.append(out)
for n, sc in enumerate(spec):
    cp = f'{tmp}/clip{n}.mp4'
    if not os.path.exists(cp + '.ok'):
        S, E = s.clip(vin, sc, cp); open(cp + '.ok', 'w').write('ok')
    S, E = round(sc['S'] * FPS), round(sc['E'] * FPS)
    seg(pos, S, f'seg{n}')
    out = f'{tmp}/clipx{n}.mp4'
    if not os.path.exists(out + '.ok'):
        subprocess.run(['nice', 'ffmpeg', '-y', '-v', 'error', '-i', cp] + X + [out], check=True); open(out + '.ok', 'w').write('1')
    pieces.append(out); pos = E
seg(pos, tot, 'segfin')
open(f'{tmp}/lista.txt', 'w').write(''.join(f"file '{p}'\n" for p in pieces))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/lista.txt', '-i', vin, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', vout], check=True)
print('OK')
