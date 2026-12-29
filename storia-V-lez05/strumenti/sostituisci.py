#!/usr/bin/env python3
"""Sostituisce scene di mappa in un video: python3 sostituisci.py IN.mp4 OUT.mp4 spec.json
spec: lista di scene {S,E,da_t,a_t,chiavi:[[t,"mappa",k|"final",durata_dissolvenza]...]}
S = primo fotogramma alterato, E = primo fotogramma pulito dopo la scena (secondi); la voce non si tocca."""
import sys, json, subprocess, os, numpy as np
from PIL import Image
FPS = 30
W, H = 1920, 1080
MP = '/home/user/work/sv5/mp'

def frame_at(video, t):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3).astype(np.float32)

def load(m, k):
    p = f'{MP}/{m}/final.png' if k == 'final' else f'{MP}/{m}/s{k}.png'
    return np.asarray(Image.open(p).convert('RGB').resize((W, H)), dtype=np.float32)

def clip(video, sc, out):
    S, E = round(sc['S'] * FPS), round(sc['E'] * FPS)
    kf = [(sc['S'] - 0.001, frame_at(video, sc['da_t']), 0.001)]
    cache = {}
    for t, m, k, d in sc['chiavi']:
        kf.append((t, load(m, k), d))
    kf.append((sc['E'] - sc.get('coda', 0.5), frame_at(video, sc['a_t']), sc.get('coda', 0.5)))
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10',
                            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-threads', '2', out],
                           stdin=subprocess.PIPE)
    for f in range(S, E):
        t = f / FPS
        i = max(j for j, x in enumerate(kf) if x[0] <= t) if t >= kf[0][0] else 0
        a = min(1.0, (t - kf[i][0]) / kf[i][2]) if i > 0 else 1.0
        img = kf[i][1] if a >= 1 else kf[i - 1][1] * (1 - a) + kf[i][1] * a
        enc.stdin.write(np.clip(img + 0.5, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait()
    return S, E

if __name__ == '__main__':
    vin, vout, spec = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
    tmp = os.path.dirname(os.path.abspath(vout))
    tot = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', vin], capture_output=True, text=True).stdout)
    ins, filt, parts, pos = ['-i', vin], [], [], 0
    k = 1
    for n, sc in enumerate(spec):
        cp = f'{tmp}/clip{n}.mp4'
        if not os.path.exists(cp + '.ok'):
            S, E = clip(vin, sc, cp); open(cp + '.ok', 'w').write('ok')
        else:
            S, E = round(sc['S'] * FPS), round(sc['E'] * FPS)
        for (f0, f1) in [(pos, S)]:
            ins += ['-ss', f'{(f0 - 0.5) / FPS:.5f}', '-t', f'{(f1 - f0) / FPS:.5f}', '-i', vin]
            filt.append(f'[{k}:v]setpts=PTS-STARTPTS[v{k}]'); parts.append(f'[v{k}]'); k += 1
        ins += ['-i', cp]
        filt.append(f'[{k}:v]setpts=PTS-STARTPTS[v{k}]'); parts.append(f'[v{k}]'); k += 1
        pos = E
    ins += ['-ss', f'{(pos - 0.5) / FPS:.5f}', '-t', f'{(tot - pos) / FPS:.5f}', '-i', vin]
    filt.append(f'[{k}:v]setpts=PTS-STARTPTS[v{k}]'); parts.append(f'[v{k}]')
    filt.append(''.join(parts) + f'concat=n={len(parts)}:v=1:a=0,format=yuv420p[vo]')
    cmd = ['nice', 'ffmpeg', '-y', '-v', 'error', '-stats'] + ins + ['-filter_complex', ';'.join(filt), '-map', '[vo]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
           '-r', '30', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-threads', '2', '-c:a', 'copy', '-movflags', '+faststart', vout]
    subprocess.run(cmd, check=True)
