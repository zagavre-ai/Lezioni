#!/usr/bin/env python3
"""Coda dei compiti: intro «Compiti» (3,5 s con jingle e voce) + schede dei compiti lette dalla voce Kore, una card alla volta con il bordo giallo.
uso: scena_compiti.py compiti.json(voce: lista testi) voce_COMPITI.wav voce_intro.wav intro.mkv compiti.mkv "Piede"
compiti_testi.json = lista di stringhe: i compiti, poi la riga finale."""
import json, os, sys, subprocess, tempfile, shutil, html
QUI = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.join(QUI, '..'); sys.path.insert(0, QUI)
import scena_mappa as SM
from PIL import ImageFont
F = '/root/.fonts/'
CSS = """@font-face{font-family:Fig;src:url(file://%sFigtree-Regular.ttf)}@font-face{font-family:FigB;src:url(file://%sFigtree-Bold.ttf)}@font-face{font-family:FigS;src:url(file://%sFigtree-SemiBold.ttf)}@font-face{font-family:Bri;src:url(file://%sBricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:radial-gradient(ellipse at 30%% 20%%,#16306b 0%%,#0B1530 60%%,#060c1e 100%%);color:#fff}
.k{position:absolute;left:60px;top:40px;font:700 26px FigB;letter-spacing:.16em;color:#FFE600}.rule{position:absolute;left:60px;right:60px;top:90px;height:2px;background:rgba(255,255,255,.2)}
.foot{position:absolute;left:60px;bottom:26px;font:600 22px FigS;color:rgba(255,255,255,.75)}
.n{position:absolute;box-sizing:border-box;opacity:0;border-radius:18px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.2);padding:26px 40px 26px 96px;font:400 40px/1.35 Fig;color:rgba(255,255,255,.62)}
.n b{position:absolute;left:30px;top:22px;width:46px;height:46px;border-radius:50%%;background:rgba(255,255,255,.18);font:700 30px/46px FigB;text-align:center;color:#fff}
.n.on{border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.35);color:#fff;background:rgba(255,255,255,.14)}.n.on b{background:#FFE600;color:#0B1530}
.n.fin{padding-left:40px;font-weight:600}
.big{position:absolute;left:0;right:0;top:400px;text-align:center;font:400 150px Bri;color:#fff;opacity:0}.big small{display:block;font:700 30px FigB;letter-spacing:.2em;color:#FFE600;margin-bottom:20px}
""" % (F, F, F, F)
def pagina(items, piede, intro=False):
    fnt = ImageFont.truetype('/root/.fonts/Figtree-Regular.ttf', 40)
    h = ['<!doctype html><html><head><meta charset=utf-8><style>' + CSS + '</style></head><body>']
    if intro:
        h.append('<div class=big id=I><small>LEZIONE FINITA</small>Compiti</div>')
    else:
        h.append('<div class=k>COMPITI</div><div class=rule></div>')
        y = 140
        for pg in items:                       # pg: lista di (id, n, testo, fin)
            y = 150
            for (i, n, t, fin) in pg:
                righe = 0; w = 1920 - 120 - 136
                cur = ''; 
                for p in t.split(' '):
                    tt = (cur + ' ' + p).strip()
                    if fnt.getlength(tt) <= w - 30 or not cur: cur = tt
                    else: righe += 1; cur = p
                righe += 1; hgt = int(righe * 54 + 60)
                h.append('<div class="n%s" id="%s" style="left:60px;right:60px;top:%dpx;height:%dpx">%s%s</div>' % (' fin' if fin else '', i, y, hgt, '' if fin else '<b>%d</b>' % n, html.escape(t)))
                y += hgt + 34
    h.append('<div class=foot>%s</div>' % html.escape(piede))
    h.append("""<script>function stato(vis,att,pr,nuovi){document.querySelectorAll('.n,.big').forEach(e=>{e.style.opacity=0;e.classList.remove('on')});
vis.forEach(id=>{const e=document.getElementById(id);if(e)e.style.opacity=(pr!=null&&nuovi&&nuovi.indexOf(id)>=0)?pr:1});if(att){const e=document.getElementById(att);if(e)e.classList.add('on')}}</script></body></html>""")
    return '\n'.join(h)
def video(html_s, stati_ev, t_end, audio_fn, out, wd, nome):
    h = os.path.join(wd, nome + '.html'); open(h, 'w').write(html_s)
    FPS = 30; nf = int(round(t_end * FPS)); stati = []; ch = {}; idx = []
    for fr in range(nf):
        t = fr / FPS; e = [x for x in stati_ev if x[0] <= t + 1e-9][-1]; k = (tuple(e[1]), e[2], e[3])
        if k not in ch: ch[k] = len(stati); stati.append(dict(vis=e[1], att=e[2], pr=e[3], nuovi=e[4]))
        idx.append(ch[k])
    json.dump(stati, open(os.path.join(wd, nome + '.json'), 'w'))
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    png = os.path.join(wd, 'png_' + nome)
    subprocess.run(['node', os.path.join(QUI, 'render_stati.js'), h, os.path.join(wd, nome + '.json'), png], check=True, env=env)
    lst = os.path.join(wd, nome + '.txt')
    with open(lst, 'w') as f:
        i = 0
        while i < nf:
            j = i
            while j + 1 < nf and idx[j + 1] == idx[i]: j += 1
            f.write("file 'png_%s/s%04d.png'\nduration %.6f\n" % (nome, idx[i], (j - i + 1) / FPS)); i = j + 1
        f.write("file 'png_%s/s%04d.png'\n" % (nome, idx[-1]))
    v = os.path.join(wd, nome + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'fps=30,format=yuv420p,fade=t=in:st=0:d=0.4:color=black,fade=t=out:st=%.3f:d=0.4:color=black' % (t_end - 0.4), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', v], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', v, '-i', audio_fn, '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', out], check=True)
def main():
    testi, vox, voxi, out_i, out_c, piede = sys.argv[1:7]; SM.o_out_path = os.path.splitext(out_c)[0] + ".x"
    T = json.load(open(testi)); wd = tempfile.mkdtemp(prefix='comp_'); FPS = 30
    # intro: 3,5 s, jingle titolo.wav a 0, voce COMP1 a 0,9 s
    ev = [(0.0, [], None, None, None)] + [(0.1 + 0.06 * k, ['I'], None, (k + 1) / 6, ['I']) for k in range(5)] + [(0.4, ['I'], None, None, None)]
    a = os.path.join(wd, 'ai.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(KIT, 'suoni', 'titolo.wav'), '-i', voxi, '-filter_complex', '[0:a]aresample=48000[j];[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,adelay=900|900[v];[j][v]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=3.5,aformat=sample_fmts=s16:sample_rates=48000:channel_layouts=stereo[a]', '-map', '[a]', '-t', '3.5', a], check=True)
    video(pagina([], piede, True), ev, 3.5, a, out_i, wd, 'intro')
    # compiti
    ini, mancanti, fine, J = SM.tempi_da_voce(vox, T, '', wd)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vox], capture_output=True, text=True).stdout)
    for i in range(len(T)):
        if i not in ini: ini[i] = ini.get(i - 1, 0) + 3
    LEAD = 0.9
    pgA = [('A%d' % i, i + 1, T[i], False) for i in range(3)]
    pgB = [('B%d' % i, i + 1, T[i], i == len(T) - 1) for i in range(3, len(T))]
    ev = [(0.0, [], None, None, None)]; vis = []
    for i in range(len(T)):
        pg = 'A' if i < 3 else 'B'; cid = '%s%d' % (pg, i)
        if i == 3: vis = []     # cambio pagina: le card del primo schermo spariscono
        t = LEAD + ini[i]
        for k in range(5): ev.append((t - 0.12 + 0.05 * k, vis + [cid], None, (k + 1) / 6, [cid]))
        vis = vis + [cid]; ev.append((t + 0.15, list(vis), cid, None, None))
        nxt = LEAD + (ini[i + 1] if i + 1 < len(T) else dur)
    t_end = LEAD + dur + 1.8
    ev.append((LEAD + dur + 0.05, list(vis), None, None, None))
    ev.sort(key=lambda e: e[0])
    a2 = os.path.join(wd, 'ac.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(KIT, 'suoni', 'trans.wav'), '-i', vox, '-filter_complex', '[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.03,adelay=%d|%d[v];[0:a]aresample=48000,volume=0.7[t];[t][v]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=%.3f,aformat=sample_fmts=s16:sample_rates=48000:channel_layouts=stereo[a]' % (dur - 0.03, LEAD * 1000, LEAD * 1000, t_end), '-map', '[a]', '-t', '%.3f' % t_end, a2], check=True)
    # le due pagine sono nello stesso html (ids diversi)
    video(pagina([pgA, pgB], piede), ev, t_end, a2, out_c, wd, 'compiti')
    json.dump(dict(durata=round(t_end, 2), inizi=[round(LEAD + ini[i], 2) for i in range(len(T))]), open(os.path.splitext(out_c)[0] + '.json', 'w'))
    print('compiti', round(t_end, 2), [round(LEAD + ini[i], 2) for i in range(len(T))])
if __name__ == '__main__': main()
