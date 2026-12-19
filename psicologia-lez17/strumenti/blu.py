# -*- coding: utf-8 -*-
# Schede blu (programma originale di Spagnolo: schede_spagnolo.py) con jingle e voce.
import os, sys, json, shutil, subprocess
sys.path.insert(0, '/home/user/w/b'); sys.path.insert(0, '/home/user/w/model/scambio/strumenti')
import schede_spagnolo as d
import contenuti as c, scene
from playwright.sync_api import sync_playwright
import slides
OUT = '/home/user/w/out'; os.makedirs(OUT + '/blu', exist_ok=True)
def righe(t):
    if len(t) <= 16: return [t], 150, 600
    w = t.split(); best = None
    for i in range(1, len(w)):
        a, b = ' '.join(w[:i]), ' '.join(w[i:]); m = max(len(a), len(b))
        if best is None or m < best[0]: best = (m, [a, b])
    m = best[0]; fs = 128 if m <= 17 else (108 if m <= 21 else 92)
    return best[1], fs, 720
def tfs(t): return 84 if len(t) <= 30 else max(52, int(84 * 30 / len(t)))
def render(specs):
    """specs: [(chiave, spec, fps)] -> OUT/blu/chiave.mp4 (solo video)"""
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=slides.EXE, args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
        for k, spec, fps in specs:
            out = f'{OUT}/blu/{k}.mp4'; key = json.dumps(spec, sort_keys=True, ensure_ascii=False)
            if os.path.exists(out) and os.path.exists(out + '.key') and open(out + '.key').read() == key: continue
            tmp = f'{OUT}/blu/{k}_f'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
            open(tmp + '/p.html', 'w').write('<!doctype html><meta charset=utf-8><style>%s</style><body>%s' % (d.CSS, d.BODY))
            pg.goto('file://' + tmp + '/p.html'); pg.evaluate('document.fonts.ready'); pg.add_script_tag(content=d.JS); pg.evaluate('(s)=>init(s)', spec)
            N = int(round(spec['dur'] * fps))
            for n in range(N):
                pg.evaluate('([t,f])=>draw(t,f)', [n / fps, n]); pg.screenshot(path='%s/%05d.jpg' % (tmp, n + 1), type='jpeg', quality=93)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(int(round(spec['dur']*30))),'-c:v','libx264','-preset','veryfast','-crf','16',out], check=True)
            open(out + '.key', 'w').write(key); shutil.rmtree(tmp); print('reso', k, flush=True)
        b.close()
def specs_e_audio():
    """restituisce {chiave: (spec, fps, eventi_audio)} ; eventi = [(offset, file, dB)]"""
    S = {}; n = len(c.ARG); jt = scene.SUONI
    for i, a in enumerate(c.ARG, 1):
        l, fs, ly = righe(a['t'])
        S[f'T{i}'] = ({'type': 'title', 'num': f'{i:02d}', 'total': n, 'lines': l, 'ex': a['chip'], 'fs': fs, 'lineY': ly, 'dur': 4.0}, 30, [(0.35, jt + 'titolo.wav', -3)])
        S[f'Q{i}'] = ({'type': 'quiz', 'topic': a['t'], 'tfs': (84 if len(a['t']) <= 22 else max(54, int(84 * 22 / len(a['t'])))), 'act': f'Quiz {i}', 'pts': "5 domande · per continuare almeno l'80%", 'dur': 5.0}, 30, [(0.5, jt + 'quiz.wav', -3)])
        vd = scene.dur_of(scene.vox('PILL')); v0 = 3.8; dur = round(v0 + vd + 1.3, 2)
        txt = c.VOCI['PILL']
        S[f'R{i}'] = ({'type': 'repaso', 'kicker': 'Pillola di psicologia', 'big': 'RIPASSO', 'topic': a['t'], 'tfs': tfs(a['t']), 'caps': [[v0, round(v0 + vd, 2), txt]], 'dur': dur}, 15,
                      [(0.35, jt + 'repaso.wav', -3), (v0, scene.norm_voice('PILL'), 0)])
    vd = scene.dur_of(scene.vox('RIEP')); dur = round(0.8 + vd + 1.7, 2)
    S['RF'] = ({'type': 'final', 'kicker': 'Psicologia', 'l1': 'RIEPILOGO', 'l2': 'FINALE', 'items': [[a['t'], ''] for a in c.ARG], 'sub': 'Ripassiamo insieme ciò che abbiamo imparato.', 'dur': dur}, 15,
               [(0.8, scene.norm_voice('RIEP'), 0)])
    S['VER'] = ({'type': 'quiz', 'topic': c.TITOLO, 'tfs': 54, 'act': 'Verifica finale', 'pts': "10 domande · per continuare almeno l'80%", 'dur': 5.0}, 30, [(0.5, jt + 'quiz.wav', -3)])
    S['CI'] = ({'type': 'repaso', 'kicker': 'Per te', 'big': 'COMPITI', 'topic': 'Dal docente', 'tfs': 84, 'caps': [], 'dur': 3.5}, 15, [(0.35, jt + 'repaso.wav', -3)])
    return S
def build():
    S = specs_e_audio(); render([(k, sp, f) for k, (sp, f, ev) in S.items()]); res = {}
    for k, (sp, f, ev) in S.items():
        o = f'{OUT}/blu/{k}_a.mkv'; scene.mux(f'{OUT}/blu/{k}.mp4', ev, sp['dur'], o); res[k] = (o, sp['dur'])
    return res
if __name__ == '__main__': print(build())
