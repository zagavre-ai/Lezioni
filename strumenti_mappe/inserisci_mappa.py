#!/usr/bin/env python3
"""Fase 2: monta la scena della mappa e la inserisce in una Parte già consegnata (una sola ricodifica finale).

Uso:  python3 inserisci_mappa.py piano.json VIDEO_IN.mp4 VIDEO_OUT.mp4 [--lavoro cartella]
piano.json: {"suoni": "kit/suoni", "dissolvenza": 0.5, "inserti": [
   {"taglio_s": 462.218,     # inizio della dissolvenza AP->PIL nel video attuale (la dissolvenza dura "dissolvenza" s)
    "mappa": "cartella con passo_NN.png e full.png",     # uscita di mappa_bes.js
    "voce": "vox/MAPPA_1_XXX.wav",
    "inizi_box": [0.0, 4.1, ...] ,    # secondi nella voce in cui comincia ogni riquadro (uno per passo)  (oppure "testi_box": [...] per stimarli)
    "coda_s": 4.0 }]}
Montaggio: pezzo prima del taglio (video fino a taglio_s) -> scena -> pezzo dopo. Il pezzo dopo ha l'audio da taglio_s (il jingle della pillola
parte dentro la dissolvenza) e il video da taglio_s+dissolvenza con il primo fotogramma tenuto per la durata della dissolvenza (così audio e
video restano in sincrono e la slide dell'approfondimento non riappare). Giunzioni con dissolvenza incrociata 0,4 s (video e audio).
Scena: trans.wav a 0 s, voce da +1,0 s, un riquadro alla volta (giallo finché la voce lo dice), poi mappa intera ferma "coda_s" con trans.wav.
"""
import json, os, re, subprocess, sys, argparse

T = 0.4  # dissolvenza tra i pezzi
LEAD = 1.0  # secondi prima della voce (trans.wav)

def sh(c): return subprocess.run(c, capture_output=True, text=True)
def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)
def run(c):
    r = sh(c); assert r.returncode == 0, r.stderr[-1500:]

def luma(vin, a, b):
    """luminosità media di ogni fotogramma (30 fps) tra a e b secondi"""
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{a:.3f}', '-t', f'{b-a:.3f}', '-i', vin, '-vf', 'fps=30,scale=32:18,format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    d = r.stdout; n = 32 * 18
    return [sum(d[i * n:(i + 1) * n]) / n for i in range(len(d) // n)]

def trova_dissolvenza(vin, t, finestra=1.6):
    """(inizio, fine) della dissolvenza AP->PIL vicino a t: luminosità che parte dal valore di prima e arriva a quello di dopo."""
    a = max(0, t - finestra); L = luma(vin, a, t + finestra)
    pre, post = L[0], L[-1]
    if abs(pre - post) < 15:
        # dissolvenza passando dal nero tra due schede scure: si cerca la buca di luminosità
        m = min(L)
        if m > min(pre, post) - 10: return None
        k = L.index(m); tol = 2.0
        i0 = max(i for i in range(k) if all(abs(y - pre) <= tol for y in L[:i + 1]))
        i1 = min(i for i in range(k, len(L)) if all(abs(y - post) <= tol for y in L[i:]))
        return round(a + i0 / 30, 3), round(a + i1 / 30, 3)
    tol = max(2.0, abs(pre - post) * 0.03)
    i0 = max(i for i, x in enumerate(L) if abs(x - pre) <= tol and all(abs(y - pre) <= tol for y in L[:i + 1]))
    i1 = min(i for i, x in enumerate(L) if abs(x - post) <= tol and all(abs(y - post) <= tol for y in L[i:]))
    return round(a + i0 / 30, 3), round(a + i1 / 30, 3)

def pause_voce(wav, soglia='-35dB', min_s=0.18):
    r = sh(['ffmpeg', '-i', wav, '-af', f'silencedetect=n={soglia}:d={min_s}', '-f', 'null', '-'])
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    return list(zip(ini, fin))

def allinea(wav, testi_box):
    D = dur(wav); parole = [max(1, len(t.split())) for t in testi_box]; tot = sum(parole)
    pa = pause_voce(wav); t = 0.0; inizi = []
    for p in parole: inizi.append(t); t += D * p / tot
    out = [0.0]
    for x in inizi[1:]:
        c = min(pa, key=lambda s: abs((s[0] + s[1]) / 2 - x), default=None)
        out.append(round((c[0] + c[1]) / 2 if c and abs((c[0] + c[1]) / 2 - x) < 1.2 else x, 2))
    return out

def scena(ins, suoni, lav, n):
    mp, voce = ins['mappa'], ins['voce']; Dv = dur(voce)
    passi = sorted(f for f in os.listdir(mp) if re.match(r'passo_\d+\.png', f))
    inizi = ins.get('inizi_box') or allinea(voce, ins['testi_box'])
    assert len(inizi) == len(passi), f'{len(inizi)} tempi ma {len(passi)} passi'
    coda = ins.get('coda_s', 4.0)
    lista = []
    for i, p in enumerate(passi):
        a = inizi[i] + LEAD if i else 0.0
        b = inizi[i + 1] + LEAD if i + 1 < len(passi) else Dv + LEAD
        lista.append((os.path.join(mp, p), max(0.2, b - a)))
    lista.append((os.path.join(mp, 'full.png'), coda))
    tot = sum(d for _, d in lista)
    txt = os.path.join(lav, f'scena{n}.txt')
    with open(txt, 'w') as f:
        for p, d in lista: f.write(f"file '{os.path.abspath(p)}'\nduration {d:.3f}\n")
        f.write(f"file '{os.path.abspath(lista[-1][0])}'\n")
    out = os.path.join(lav, f'scena{n}.mkv')
    t_coda = tot - coda
    fc = (f"[1:a]loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,adelay={int(LEAD*1000)}|{int(LEAD*1000)},afade=t=out:st={Dv+LEAD-0.03:.3f}:d=0.03[v];"
          f"[2:a]aresample=48000,volume=0.7,asplit=3[t1][t2][t3];[t2]adelay={int(t_coda*1000)}|{int(t_coda*1000)}[t2d];[t3]adelay={int((t_coda+2.0)*1000)}|{int((t_coda+2.0)*1000)}[t3d];"
          f"[v][t1][t2d][t3d]amix=inputs=4:normalize=0:duration=longest,atrim=0:{tot:.3f},apad=whole_dur={tot:.3f}[a]")
    run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', txt, '-i', voce, '-i', os.path.join(suoni, 'trans.wav'),
         '-filter_complex', f"[0:v]fps=30,format=yuv420p[vv];{fc}", '-map', '[vv]', '-map', '[a]', '-t', f'{tot:.3f}',
         '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '12', '-c:a', 'pcm_s16le', '-ar', '48000', out])
    return out

def pezzo(vin, v0, a0, fine, out, tiene=0.0):
    """video da v0 (con il primo fotogramma tenuto `tiene` s), audio da a0, fino a `fine` (tempi del video originale)."""
    vf = 'fps=30,format=yuv420p' + (f',tpad=start_mode=clone:start_duration={tiene}' if tiene else '')
    c = ['ffmpeg', '-y', '-ss', f'{v0:.3f}', '-i', vin, '-ss', f'{a0:.3f}', '-i', vin]
    dv = (fine - v0) + tiene; da = fine - a0
    c += ['-map', '0:v:0', '-map', '1:a:0', '-vf', vf, '-t', f'{min(dv, da):.3f}', '-af', 'aresample=48000',
          '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '12', '-c:a', 'pcm_s16le', out]
    run(c)

def main():
    a = argparse.ArgumentParser(); a.add_argument('piano'); a.add_argument('vin'); a.add_argument('vout'); a.add_argument('--lavoro', default='lavoro_mappe'); a.add_argument('--solo-rileva', action='store_true')
    o = a.parse_args(); os.makedirs(o.lavoro, exist_ok=True)
    P = json.load(open(o.piano)); suoni = P['suoni']; DIS = P.get('dissolvenza', 0.5)
    ins = sorted(P['inserti'], key=lambda x: x['taglio_s']); D = dur(o.vin)
    if o.solo_rileva:
        for i in ins: print(i['taglio_s'], trova_dissolvenza(o.vin, i['taglio_s'])); 
        return
    pezzi = []; prec = None
    for n, i in enumerate(ins):
        s = scena(i, suoni, o.lavoro, n)
        f = os.path.join(o.lavoro, f'orig{n}.mkv')
        if i.get('auto', True):
            dz = trova_dissolvenza(o.vin, i['taglio_s'])
            assert dz, f"dissolvenza non trovata vicino a {i['taglio_s']}"
            i['taglio_s'], i['_fine'] = dz; print('dissolvenza trovata', dz, flush=True)
        else: i['_fine'] = i['taglio_s'] + DIS
        i['_dis'] = round(i['_fine'] - i['taglio_s'], 3)
        if prec is None: pezzo(o.vin, 0.0, 0.0, i['taglio_s'], f)
        else: pezzo(o.vin, prec['_fine'], prec['taglio_s'], i['taglio_s'], f, tiene=prec['_dis'])
        pezzi += [f, s]; prec = i
    f = os.path.join(o.lavoro, f'orig{len(ins)}.mkv'); pezzo(o.vin, prec['_fine'], prec['taglio_s'], D, f, tiene=prec['_dis']); pezzi.append(f)
    if P.get('coda_mp4'):  # scena «Compiti» dopo la sigla finale
        c = os.path.join(o.lavoro, 'compiti.mkv'); run(['ffmpeg', '-y', '-i', P['coda_mp4'], '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '12', '-c:a', 'pcm_s16le', '-ar', '48000', '-r', '30', c]); pezzi.append(c)
    # catena di dissolvenze incrociate, una sola codifica finale
    ds = [dur(p) for p in pezzi]
    inp = sum([['-i', p] for p in pezzi], [])
    fv, fa = [], []; L = ds[0]; cv, ca = '0:v', '0:a'
    for k in range(1, len(pezzi)):
        fv.append(f"[{cv}][{k}:v]xfade=transition=fade:duration={T}:offset={L - T:.3f}[xv{k}]"); cv = f'xv{k}'
        fa.append(f"[{ca}][{k}:a]acrossfade=d={T}:c1=tri:c2=tri[xa{k}]"); ca = f'xa{k}'
        L = L + ds[k] - T
    fa.append(f"[{ca}]alimiter=limit=0.5:level=false[afin]")
    run(['ffmpeg', '-y'] + inp + ['-filter_complex', ';'.join(fv + fa), '-map', f'[{cv}]', '-map', '[afin]',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', o.vout])
    print('scritto', o.vout, round(dur(o.vout), 2), 's; attese', round(L, 2))

if __name__ == '__main__':
    main()
