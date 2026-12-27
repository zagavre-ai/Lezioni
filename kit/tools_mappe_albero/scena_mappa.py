#!/usr/bin/env python3
"""Scena video di una mappa: si costruisce ramo per ramo mentre la voce Kore la legge, riquadro acceso in giallo,
mappa intera ferma alla fine. Uscita: .mkv 1920x1080 30 fps (x264 crf 12 + pcm 48k) pronto per il montaggio.
uso: scena_mappa.py mappa.json out.mkv [--voce voce.wav --segmenti segmenti.json --chiave L01_M1] [--tempi 0.0,3.2,...] [--riepilogo] [--prova]
  --voce        wav Kore. I tempi dei segmenti si trovano trascrivendo la voce (trascrivi.py) e allineando le parole.
  --tempi       secondi (nella voce) d'inizio di ogni passo + fine; alternativa all'allineamento (o stima se manca la voce: --prova)
  --riepilogo   tutta la mappa e' gia' visibile: si accende solo il riquadro letto (spiegone)
"""
import json, os, sys, subprocess, argparse, re, shutil, difflib, tempfile
QUI = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.join(QUI, '..')
sys.path.insert(0, QUI); import albero
LEAD = 0.9      # secondi: jingle trans.wav e mappa vuota prima della voce
FPS = 30

def norm(t): return re.findall(r"[a-zàèéìòù0-9']+", t.lower())

o_out_path = 'x'
def tempi_da_voce(voce, segmenti, chiusura, wd):
    """trascrive la voce e trova l'inizio di ogni segmento; ritorna (inizi[], inizio_chiusura, fine_voce)"""
    sys.path.insert(0, os.path.join(KIT, 'tools')); import subprocess as sp
    out = os.path.join(wd, 'asr'); 
    sp.run([sys.executable, os.path.join(KIT, 'tools', 'trascrivi.py'), voce, out], check=True, stdout=sp.DEVNULL)
    J = json.load(open(out + '.json'))
    parole = []                                  # (t, parola normalizzata)
    segs = J['segmenti'] if 'segmenti' in J else J
    for sgm in segs:
        cur = None
        for t, w in sgm.get('parole', []):
            if cur is None or w.startswith(' '):
                if cur: 
                    for x in norm(cur[1]): parole.append((cur[0], x))
                cur = [t, w]
            else: cur[1] += w
        if cur:
            for x in norm(cur[1]): parole.append((cur[0], x))
    atteso = []; conf = []
    for i, tx in enumerate(segmenti + ([chiusura] if chiusura else [])):
        for w in norm(tx): atteso.append(w); conf.append(i)
    A = [w for _, w in parole]
    sm = difflib.SequenceMatcher(a=atteso, b=A, autojunk=False)
    inizio = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            seg = conf[a + k]
            if seg not in inizio: inizio[seg] = parole[b + k][0]
    mancanti = [i for i in range(len(segmenti) + (1 if chiusura else 0)) if i not in inizio]
    tutti = segmenti + ([chiusura] if chiusura else [])
    for i in list(mancanti):                         # cerco la prima parola del segmento tra i vicini gia' trovati
        prv = max([k for k in inizio if k < i], default=None); nxt = min([k for k in inizio if k > i], default=None)
        lo = inizio[prv] if prv is not None else 0; hi = inizio[nxt] if nxt is not None else 1e9
        w0 = norm(tutti[i])[0]
        c = [t for t, w in parole if lo + 0.2 < t < hi - 0.2 and w == w0]
        if c: inizio[i] = c[0]; mancanti.remove(i)
    ratio = sm.ratio(); print('ALLINEAMENTO %s: somiglianza testo/trascrizione %.3f' % (os.path.basename(voce), ratio), file=sys.stderr)
    json.dump(dict(atteso=' '.join(atteso), trascritto=' '.join(A), somiglianza=ratio), open(os.path.splitext(o_out_path)[0] + '_trascrizione.json', 'w'), ensure_ascii=False)
    # riempio i mancanti per interpolazione sui caratteri
    tot = [len(' '.join(norm(tx))) for tx in segmenti + ([chiusura] if chiusura else [])]
    fine = parole[-1][0] + 0.4 if parole else 0
    return inizio, mancanti, fine, J

def stima(segmenti, chiusura, durata=None):
    tot = [max(1, len(tx)) for tx in segmenti + ([chiusura] if chiusura else [])]
    cps = 14.0  # caratteri al secondo (voce Kore, stima)
    t = 0; ini = []
    for n in tot: ini.append(t); t += n / cps + 0.35
    return ini, t

def main():
    a = argparse.ArgumentParser(); a.add_argument('mappa'); a.add_argument('out')
    a.add_argument('--voce'); a.add_argument('--segmenti'); a.add_argument('--chiave'); a.add_argument('--tempi')
    a.add_argument('--riepilogo', action='store_true'); a.add_argument('--prova', action='store_true')
    a.add_argument('--tieni', action='store_true')
    o = a.parse_args()
    global o_out_path; o_out_path = o.out
    M = json.load(open(o.mappa)); L = albero.layout(M); P = albero.passi(M)
    wd = tempfile.mkdtemp(prefix='scena_')
    html = os.path.join(wd, 'mappa.html'); open(html, 'w').write(albero.build(M, L))
    SG = json.load(open(o.segmenti))[o.chiave]; seg, chius = SG['segmenti'], SG['chiusura']
    n = len(P)
    if o.voce:
        inizio, mancanti, fine_voce, J = tempi_da_voce(o.voce, seg, chius, wd)
        if mancanti: print('ATTENZIONE segmenti non allineati:', mancanti, file=sys.stderr)
        ini = [inizio.get(i) for i in range(n + (1 if chius else 0))]
        # i mancanti: interpolazione tra vicini
        for i, v in enumerate(ini):
            if v is None:
                prv = max([k for k in range(i) if ini[k] is not None], default=None); nxt = min([k for k in range(i + 1, len(ini)) if ini[k] is not None], default=None)
                ini[i] = (ini[prv] + (ini[nxt] - ini[prv]) * (i - prv) / (nxt - prv)) if prv is not None and nxt is not None else (ini[prv] if prv is not None else 0.0)
        dur_voce = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', o.voce], capture_output=True, text=True).stdout)
        t_ch = ini[n] if chius else dur_voce
        t_fine_voce = dur_voce
    else:
        ini, tot = stima(seg, chius); t_ch = ini[n] if chius else tot; t_fine_voce = tot; dur_voce = tot
    if o.tempi: ini = [float(x) for x in o.tempi.split(',')]
    # ---- stati ----
    T0 = LEAD
    ev = []       # (t, vis, att, pr)
    ids = []      # visibili cumulativi
    if o.riepilogo:
        tutto = []
        for p in P: tutto += [p['id']] + p['linee']
        ids = list(tutto)
    ev.append((0.0, [], None, None, None))
    t_fin = T0 + t_ch
    for i, p in enumerate(P):
        t = T0 + ini[i]
        nxt = T0 + (ini[i + 1] if i + 1 < len(P) else t_ch)
        if not o.riepilogo:
            ids = ids + p['linee'] + [p['id']]
            for k in range(1, 6):          # dissolvenza 0,3 s del riquadro e della sua freccia
                ev.append((t - 0.15 + 0.06 * (k - 1), list(ids), None, k / 6.0, p['linee'] + [p['id']]))
        ev.append((t + (0.0 if o.riepilogo else 0.15), list(ids) if not o.riepilogo else list(tutto), p['id'], None, None))
        # spegne il giallo poco prima del passo successivo
    ev.append((t_fin, list(ids) if not o.riepilogo else list(tutto), None, None, None))
    ev.sort(key=lambda e: e[0])
    t_end = t_fin + max(4.0, (t_fine_voce - t_ch) + 2.2) if chius else T0 + t_ch + 1.8
    # ora il video: durata totale = fine voce + 2.2 s (silenzio massimo 2,4 s), almeno 4 s di mappa intera
    if chius: t_end = T0 + t_fine_voce + 1.8
    # fotogrammi
    nf = int(round(t_end * FPS)); stati = []; idx_per_frame = []
    key = lambda e: (tuple(e[1]), e[2], e[3])
    ev = [x if len(x) == 5 else x + (None,) for x in ev]
    chiavi = {}
    for fr in range(nf):
        t = fr / FPS
        e = [x for x in ev if x[0] <= t + 1e-9][-1]
        k = key(e)
        if k not in chiavi: chiavi[k] = len(stati); stati.append(dict(vis=e[1], att=e[2], pr=e[3], nuovi=e[4]))
        idx_per_frame.append(chiavi[k])
    json.dump(stati, open(os.path.join(wd, 'stati.json'), 'w'))
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    subprocess.run(['node', os.path.join(QUI, 'render_stati.js'), html, os.path.join(wd, 'stati.json'), os.path.join(wd, 'png')], check=True, env=env)
    lst = os.path.join(wd, 'lista.txt')
    with open(lst, 'w') as f:
        i = 0
        while i < nf:
            j = i
            while j + 1 < nf and idx_per_frame[j + 1] == idx_per_frame[i]: j += 1
            f.write("file 'png/s%04d.png'\nduration %.6f\n" % (idx_per_frame[i], (j - i + 1) / FPS)); i = j + 1
        f.write("file 'png/s%04d.png'\n" % idx_per_frame[-1])
    vid = os.path.join(wd, 'v.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'fps=30,format=yuv420p,fade=t=in:st=0:d=0.4:color=black,fade=t=out:st=%.3f:d=0.4:color=black' % (t_end - 0.4),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', vid], check=True)
    # audio: trans.wav a 0, voce a LEAD (normalizzata -16 LUFS), poi silenzio
    trans = os.path.join(KIT, 'suoni', 'trans.wav')
    voce = o.voce
    if voce:
        fc = "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.03,adelay=%d|%d[v];[0:a]aresample=48000,volume=0.7[t];[t][v]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=%.3f,aformat=sample_fmts=s16:sample_rates=48000:channel_layouts=stereo[a]" % (max(0, dur_voce - 0.03), int(LEAD * 1000), int(LEAD * 1000), t_end)
        ins = ['-i', trans, '-i', voce]
    else:
        fc = "[0:a]aresample=48000,volume=0.7,apad=whole_dur=%.3f,aformat=sample_fmts=s16:sample_rates=48000:channel_layouts=stereo[a]" % t_end; ins = ['-i', trans]
    aud = os.path.join(wd, 'a.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[a]', '-t', '%.3f' % t_end, aud], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-i', aud, '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', o.out], check=True)
    info = dict(durata=round(t_end, 2), mappa_intera_s=round(t_end - t_fin, 2), passi=[dict(id=p['id'], t=round(T0 + ini[i], 2)) for i, p in enumerate(P)], t_chiusura=round(t_fin, 2), voce='si' if o.voce else 'stima')
    json.dump(info, open(os.path.splitext(o.out)[0] + '.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False)); 
    if not o.tieni: shutil.rmtree(wd, ignore_errors=True)
if __name__ == '__main__': main()
