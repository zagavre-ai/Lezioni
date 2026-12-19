from tpl import *
import numpy as np
BG = f'{IMG}/bg_blu.mp4'
def bg_blu():
    if os.path.exists(BG): return BG
    w, h, n = 480, 270, 360
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    base = np.zeros((h, w, 3), np.float32); g = (yy / h)[..., None]
    base[:] = np.array([10, 20, 48]) * (1 - g) + np.array([6, 12, 30]) * g
    blobs = [(0.22, 0.30, 0.30, (32, 78, 160), 0), (0.78, 0.70, 0.34, (20, 100, 170), 2.1), (0.62, 0.18, 0.22, (70, 50, 140), 4.0), (0.35, 0.85, 0.26, (160, 90, 40), 5.2)]
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-vf', 'scale=1920:1080:flags=bicubic,format=yuv420p',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-an', BG], stdin=subprocess.PIPE)
    for f in range(n):
        a = 2 * np.pi * f / n; img = base.copy()
        for cx, cy, r, col, ph in blobs:
            x0 = (cx + 0.07 * np.sin(a + ph)) * w; y0 = (cy + 0.06 * np.cos(a * 1 + ph)) * h
            d2 = ((xx - x0) / (r * w)) ** 2 + ((yy - y0) / (r * w)) ** 2
            img += np.exp(-d2 * 2.2)[..., None] * np.array(col, np.float32) * (0.55 + 0.15 * np.sin(a + ph))
        p.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    return BG

DK = '0x0B1530'
def fx(total, fin=0.4, fout=0.4): return f"fade=t=in:st=0:d={fin}:color={DK},fade=t=out:st={total-fout:.3f}:d={fout}:color={DK}"
def audio_mix(events, total):
    """events = [(wav, offset_s, gain_dB)] -> filtro [ao]"""
    ins = []; fl = ''; lab = ''
    for i, (f, off, g) in enumerate(events):
        fl += f"[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(off*1000)}|{int(off*1000)},afade=t=in:d=0.03[x{i}];"; lab += f'[x{i}]'
    fl += f"{lab}amix=inputs={len(events)}:normalize=0:duration=longest,apad,atrim=0:{total:.3f},afade=t=out:st={total-0.04:.3f}:d=0.04[ao]"
    return fl
def pezzo_blu(out, stati, eventi, total, extra_in=None):
    total = fr(total)
    """stati: [(png con alpha, durata)] sopra lo sfondo animato; eventi audio [(wav, off, dB)]"""
    lay = out + '.lay.txt'; L = []; tt = 0
    for p, d in stati:
        n = max(1, round(d * FPS)); L.append(f"file '{p}'\nduration {n/FPS:.5f}\n"); tt += n
    L.append(f"file '{stati[-1][0]}'\n"); open(lay, 'w').write(''.join(L))
    cmd = ['ffmpeg', '-y', '-v', 'error', '-stream_loop', '-1', '-i', bg_blu(), '-f', 'concat', '-safe', '0', '-i', lay]
    for f, o, g in eventi: cmd += ['-i', f]
    fc = f"[1:v]fps=30,format=rgba[l];[0:v]fps=30,format=yuv420p[b];[b][l]overlay=0:0:format=auto,{fx(total)},format=yuv420p[vo];" + audio_mix(eventi, total)
    total = fr(total); sh(cmd + ['-filter_complex', fc] + out2('[vo]', '[ao]', total, out))
def pezzo_bianco(out, stati, eventi, total):
    total = fr(total)
    bg = out + '.bg.mp4'; stati_a_video(stati, bg)
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', bg, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
    for f, o, g in eventi: cmd += ['-i', f]
    fc = f"[0:v]fps=30,{fx(total)},format=yuv420p[vo];" + audio_mix(eventi, total)
    total = fr(total); sh(cmd + ['-filter_complex', fc] + out2('[vo]', '[ao]', total, out))
def ponte(out, d=0.6):
    d = fr(d)
    f = f'{IMG}/ponte.png'
    if not os.path.exists(f): shot(f"""<img class="abs" src="{LOGO_URI}" style="left:810px;top:490px;height:100px;filter:brightness(0) invert(1);opacity:.55">""", f, bg='#0B1530')
    stati_a_video([(f, d)], out + '.bg.mp4')
    tr = f'{IMG}/trans06.wav'
    if not os.path.exists(tr): sh(['ffmpeg', '-y', '-v', 'error', '-i', SND + '/trans.wav', '-t', '0.6', '-af', 'afade=t=out:st=0.3:d=0.3', tr])
    sh(['ffmpeg', '-y', '-v', 'error', '-i', out + '.bg.mp4', '-i', tr, '-filter_complex', f'[0:v]fps=30[vo];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=-8dB,apad,atrim=0:{d}[ao]'] + out2('[vo]', '[ao]', d, out))
