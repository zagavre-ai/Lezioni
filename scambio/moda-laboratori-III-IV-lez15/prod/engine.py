# Motore: scena HTML (funzione render(t)) -> video 1920x1080 30 fps. I fotogrammi uguali non si rifanno.
import json, os, subprocess, glob, hashlib, shutil
from playwright.sync_api import sync_playwright
EXE = glob.glob('/opt/pw-browsers/chromium_headless_shell-1243/*/chrome-headless-shell')[0]
W = '/home/user/w'
FPS = 30
FONTS = "Promise.all(['400 40px Fig','500 40px FigM','600 40px FigS','700 40px FigB','400 40px Bri'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready)"
SIG = "(()=>{let s='';document.querySelectorAll('[style]').forEach(e=>{s+=e.getAttribute('style')+'|'});return s})()"

def sh(c, **k):
    return subprocess.run(c, check=True, capture_output=True, text=True, **k)

def dur_wav(p):
    return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)

class Browser:
    def __enter__(self):
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch(executable_path=EXE, args=['--no-sandbox', '--allow-file-access-from-files'])
        return self
    def __exit__(self, *a):
        self.b.close(); self.p.stop()
    def page(self):
        return self.b.new_page(viewport={'width': 1920, 'height': 1080})

def render_scene(br, html, params, dur, out_mp4, workdir):
    """Rende html (con window.P = params) per dur secondi; scrive out_mp4 (muto)."""
    if os.path.exists(workdir): shutil.rmtree(workdir)
    os.makedirs(workdir)
    pg = br.page()
    pg.add_init_script('window.P=' + json.dumps(params, ensure_ascii=False))
    pg.goto('file://' + html); pg.wait_for_timeout(500)
    pg.evaluate(FONTS); pg.evaluate('window.init&&window.init()'); pg.wait_for_timeout(200)
    n = int(round(dur * FPS)); runs = []; prev = None; k = 0
    for i in range(n):
        pg.evaluate(f'render({i / FPS:.4f})')
        sig = pg.evaluate(SIG)
        if sig != prev:
            f = f'{workdir}/f{k:05d}.jpg'; pg.screenshot(path=f, type='jpeg', quality=92); k += 1; prev = sig
            runs.append([f, 1])
        else:
            runs[-1][1] += 1
    pg.close()
    lst = f'{workdir}/lista.txt'
    with open(lst, 'w') as fh:
        for f, c in runs: fh.write(f"file '{f}'\nduration {c / FPS:.5f}\n")
        fh.write(f"file '{runs[-1][0]}'\n")
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'fps={FPS},format=yuv420p', '-frames:v', str(n),
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', out_mp4])
    shutil.rmtree(workdir)
    return len(runs)

def mix(voci, out_wav, dur, sr=48000):
    """voci: lista di (wav, inizio_s, guadagno_dB). Dissolvenza 25 ms ai bordi di ogni voce."""
    ins = []; flt = []
    for i, (w, st, g) in enumerate(voci):
        d = dur_wav(w); ins += ['-i', w]
        flt.append(f'[{i}:a]aresample={sr},aformat=channel_layouts=stereo,volume={g}dB,afade=t=in:d=0.025,afade=t=out:st={max(0, d - 0.03):.3f}:d=0.03,adelay={int(st * 1000)}|{int(st * 1000)}[a{i}]')
    if not voci:
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r={sr}:cl=stereo', '-t', f'{dur:.3f}', '-c:a', 'pcm_s16le', out_wav]); return
    fc = ';'.join(flt) + ';' + ''.join(f'[a{i}]' for i in range(len(voci))) + f'amix=inputs={len(voci)}:normalize=0:dropout_transition=0,apad,atrim=0:{dur:.3f}[a]'
    sh(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[a]', '-ar', str(sr), '-c:a', 'pcm_s16le', out_wav])

def mux(video, audio, out):
    sh(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out])
