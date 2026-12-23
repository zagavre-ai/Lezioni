# Motore di montaggio: schermate HTML -> sequenza PNG trasparenti (solo quando cambiano) -> ffmpeg
import json, os, subprocess, glob, hashlib, shutil
from playwright.sync_api import sync_playwright
W = '/tmp/w'
PR = f'{W}/prod'
HTML = f'{PR}/html'
SEG = f'{W}/seg'
os.makedirs(SEG, exist_ok=True)
EXE = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'
FPS = 30
KIT = '/home/user/Lezioni/kit'

def sh(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(' '.join(map(str, c))[:300] + '\n' + r.stderr[-1500:])
    return r.stdout

def dur(f):
    return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).strip())

class Page:
    def __init__(self, html):
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch(executable_path=EXE, args=['--no-sandbox'])
        self.pg = self.b.new_page(viewport={'width': 1920, 'height': 1080})
        self.pg.goto('file://' + html); self.pg.wait_for_timeout(500)
    def ev(self, js): return self.pg.evaluate(js)
    def shot(self, trasp=True): return self.pg.screenshot(type='png', omit_background=trasp)
    def close(self): self.b.close(); self.p.stop()

def plan(total, wins, fps=FPS):
    N = int(round(total * fps)); anim = [False] * N
    for a, b in wins:
        for i in range(max(0, int(a * fps) - 1), min(N, int(b * fps) + 2)): anim[i] = True
    out = []; i = 0
    while i < N:
        if anim[i]: out.append((i / fps, 1)); i += 1
        else:
            j = i
            while j < N and not anim[j]: j += 1
            out.append((i / fps, j - i)); i = j
    return out

def render_seq(page, drawjs, total, wins, outdir, trasp=True):
    """drawjs: stringa con {t} da sostituire. Scrive PNG e lista concat. Ritorna il file lista."""
    shutil.rmtree(outdir, ignore_errors=True); os.makedirs(outdir)
    pl = plan(total, wins); lst = []
    for k, (t, n) in enumerate(pl):
        page.ev(drawjs.replace('{t}', repr(round(t, 4))))
        f = f'{outdir}/f{k:06d}.png'
        open(f, 'wb').write(page.shot(trasp))
        lst.append((f, n / FPS))
    with open(f'{outdir}/list.txt', 'w') as o:
        for f, d in lst: o.write(f"file '{f}'\nduration {d:.5f}\n")
        o.write(f"file '{lst[-1][0]}'\n")
    return f'{outdir}/list.txt', len(pl)

def mask_png():
    f = f'{W}/mask280.png'
    if not os.path.exists(f):
        from PIL import Image, ImageDraw
        m = Image.new('L', (1120, 1120), 0); ImageDraw.Draw(m).ellipse((0, 0, 1119, 1119), fill=255)
        m.resize((280, 280), Image.LANCZOS).save(f)
    return f

def wav_ok(n):
    return f'{W}/vox/{n}.wav'

HP, TP = 0.5, 0.35   # testa (silenzio sotto la transizione) e coda dei pezzi della prof

def render_frames(page, drawfn, total, wins, outdir, trasp=True):
    """drawfn(t) -> stringa JS da valutare prima della foto"""
    shutil.rmtree(outdir, ignore_errors=True); os.makedirs(outdir)
    pl = plan(total, wins); lst = []
    for k, (t, n) in enumerate(pl):
        page.ev(drawfn(t))
        f = f'{outdir}/f{k:06d}.png'
        open(f, 'wb').write(page.shot(trasp)); lst.append((f, n / FPS))
    with open(f'{outdir}/list.txt', 'w') as o:
        for f, d in lst: o.write(f"file '{f}'\nduration {d:.5f}\n")
        o.write(f"file '{lst[-1][0]}'\n")
    return f'{outdir}/list.txt', len(pl)

RAWV = ['-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '12', '-pix_fmt', 'yuv420p', '-r', '30']
def finalize(raw, out, prev_png=None, trans=True, xf=0.4, last=None, tune=None, gain=0):
    """dissolvenza dal fotogramma finale del pezzo precedente + trans.wav; codifica finale"""
    D = dur(raw)
    ins = ['-i', raw]; vf = '[0:v]setsar=1,format=yuv420p[v]'; maps = ['-map', '[v]']
    k = 1
    if prev_png:
        ins = ['-loop', '1', '-framerate', '30', '-t', f'{xf}', '-i', prev_png, '-i', raw]
        vf = f'[0:v]scale=1920:1080,setsar=1,fps=30,settb=1/30,format=yuv420p[p];[1:v]setsar=1,fps=30,settb=1/30,format=yuv420p[b];[p][b]xfade=transition=fade:duration={xf}:offset=0[v]'
        araw = 1; k = 2
    else: araw = 0
    af = f'[{araw}:a]aresample=48000,aformat=channel_layouts=stereo[a0]'
    if trans:
        ins += ['-i', f'{KIT}/suoni/trans.wav']
        af += f';[{k}:a]atrim=0:1.2,afade=t=out:st=0.8:d=0.4,aresample=48000,aformat=channel_layouts=stereo,volume=0.8[tr];[a0][tr]amix=inputs=2:normalize=0:duration=first[a]'
    else: af += ';[a0]anull[a]'
    fc = vf + ';' + af
    amap = '[a]'
    if gain: fc += f';[a]volume={gain}dB[ag]'; amap = '[ag]'
    sh(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[v]', '-map', amap, '-t', f'{D:.3f}',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19'] + (['-tune', tune] if tune else []) + ['-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-keyint_min', '30', '-sc_threshold', '0',
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', out])
    # ultimo fotogramma per la dissolvenza del pezzo che segue
    lp = out.replace('.mp4', '_last.png')
    sh(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.08', '-i', out, '-update', '1', '-frames:v', '1', lp])
    return lp

def compose(lst, total, raw, bg='white', audio=()):
    """sfondo (white | blue) + sequenza PNG trasparente + audio [(wav, start_s, gain)] -> raw mkv"""
    ins = []
    if bg == 'blue': ins += ['-stream_loop', '-1', '-i', f'{W}/bg_blue.mp4']
    else: ins += ['-f', 'lavfi', '-i', 'color=c=white:s=1920x1080:r=30']
    ins += ['-f', 'concat', '-safe', '0', '-i', lst]
    fl = ['[0:v]setsar=1,format=yuv420p[b0]', '[b0][1:v]overlay=0:0:format=auto,fps=30,format=yuv420p[v]']
    k = 2; labs = []
    for wv, st, g in audio:
        ins += ['-i', wv]
        fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=mono,volume={g},adelay={int(st*1000)}|{int(st*1000)}[a{k}]'); labs.append(f'[a{k}]'); k += 1
    if labs:
        fl.append(''.join(labs) + f'amix=inputs={len(labs)}:normalize=0,apad,atrim=0:{total:.3f},afade=t=out:st={total-0.05:.3f}:d=0.04[a]')
    else:
        fl.append(f'anullsrc=r=48000:cl=mono,atrim=0:{total:.3f}[a]')
    sh(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}'] + RAWV + ['-c:a', 'pcm_s16le', raw])
    return raw
