#!/usr/bin/env python3
"""Fase 2: monta la scena della mappa e la inserisce in una Parte già consegnata (una sola ricodifica).

Uso:
  python3 inserisci_mappa.py piano.json VIDEO_IN.mp4 VIDEO_OUT.mp4 [--lavoro cartella]
piano.json: {"suoni": "kit/suoni", "inserti": [
   {"taglio_s": 462.218,                 # secondi nel video attuale: confine tra due pezzi (es. fine di AP3, inizio di PIL3)
    "mappa": "cartella con passo_00.png.. e full.png",   # uscita di mappa_bes.js
    "voce": "vox/MAPPA_1_XXX.wav",       # voce Kore della master (già controllata)
    "inizi_box": [0.0, 4.1, ...] }]}      # secondi (nella voce) in cui comincia la frase di ogni riquadro (uno per passo, in ordine)
Se "inizi_box" manca, si calcolano dai testi con `allinea` (proporzionale alle parole, agganciato alle pause della voce).
La scena: trans.wav all'inizio, dissolvenza 0,4 s in entrata e in uscita, un riquadro alla volta (giallo finché la voce lo dice),
mappa intera ferma 4 s alla fine. Mai scheda muta: la voce parte subito, i 4 s finali hanno la coda della voce + trans.
"""
import json, os, re, subprocess, sys, shutil, argparse

def sh(c, **k): return subprocess.run(c, capture_output=True, text=True, **k)

def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)

def pause_voce(wav, soglia='-35dB', min_s=0.18):
    r = sh(['ffmpeg', '-i', wav, '-af', f'silencedetect=n={soglia}:d={min_s}', '-f', 'null', '-'])
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    return list(zip(ini, fin))

def allinea(wav, testi_box):
    """inizi dei riquadri: proporzionali alle parole, spostati sulla pausa più vicina (entro 1,2 s)."""
    D = dur(wav); parole = [max(1, len(t.split())) for t in testi_box]; tot = sum(parole)
    pa = pause_voce(wav); t = 0.0; inizi = []
    for p in parole:
        inizi.append(t); t += D * p / tot
    out = [0.0]
    for x in inizi[1:]:
        c = min(pa, key=lambda s: abs((s[0] + s[1]) / 2 - x), default=None)
        out.append(round((c[0] + c[1]) / 2 if c and abs((c[0] + c[1]) / 2 - x) < 1.2 else x, 2))
    return out

def scena(ins, suoni, lav, n):
    mp = ins['mappa']; voce = ins['voce']; Dv = dur(voce)
    passi = sorted(f for f in os.listdir(mp) if re.match(r'passo_\d+\.png', f))
    inizi = ins.get('inizi_box') or allinea(voce, ins['testi_box'])
    assert len(inizi) == len(passi), f'{len(inizi)} tempi ma {len(passi)} passi'
    coda = 4.0  # mappa intera ferma
    T = 0.4  # dissolvenza
    lista = []
    for i, p in enumerate(passi):
        a = inizi[i]; b = inizi[i + 1] if i + 1 < len(passi) else Dv
        lista.append((os.path.join(mp, p), max(0.2, b - a)))
    lista.append((os.path.join(mp, 'full.png'), coda))
    txt = os.path.join(lav, f'scena{n}.txt')
    with open(txt, 'w') as f:
        for p, d in lista: f.write(f"file '{os.path.abspath(p)}'\nduration {d:.3f}\n")
        f.write(f"file '{os.path.abspath(lista[-1][0])}'\n")
    tot = sum(d for _, d in lista)
    out = os.path.join(lav, f'scena{n}.mp4')
    # audio: voce a -16 LUFS, trans.wav all'inizio (a volume basso), coda muta di 4 s coperta dalla fine della voce + 0
    af = (f"[1:a]loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={Dv-0.03:.3f}:d=0.03,apad=whole_dur={tot:.3f}[v];"
          f"[2:a]aresample=48000,volume=0.8,apad=whole_dur={tot:.3f}[t];[v][t]amix=inputs=2:normalize=0,atrim=0:{tot:.3f}[a]")
    cmd = ['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', txt, '-i', voce, '-i', os.path.join(suoni, 'trans.wav'),
           '-filter_complex', f"[0:v]fps=30,format=yuv420p,fade=t=in:d={T},fade=t=out:st={tot-T:.3f}:d={T}[vv];{af}",
           '-map', '[vv]', '-map', '[a]', '-t', f'{tot:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
           '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out]
    r = sh(cmd); assert r.returncode == 0, r.stderr[-1500:]
    return out, tot

def main():
    a = argparse.ArgumentParser(); a.add_argument('piano'); a.add_argument('vin'); a.add_argument('vout'); a.add_argument('--lavoro', default='lavoro_mappe')
    o = a.parse_args(); os.makedirs(o.lavoro, exist_ok=True)
    P = json.load(open(o.piano)); suoni = P['suoni']
    ins = sorted(P['inserti'], key=lambda x: x['taglio_s'])
    segs = []; prec = 0.0; D = dur(o.vin)
    pezzi = []
    for n, i in enumerate(ins):
        s, t = scena(i, suoni, o.lavoro, n)
        pezzi.append((prec, i['taglio_s'], None)); pezzi.append((None, None, s)); prec = i['taglio_s']
    pezzi.append((prec, D, None))
    # ritaglia i tratti del video originale (ricodificati: tagli esatti a fotogramma) e concatena tutto
    elenco = []
    for k, (a_, b_, f) in enumerate(pezzi):
        if f: elenco.append(f); continue
        out = os.path.join(o.lavoro, f'orig{k}.mp4')
        r = sh(['ffmpeg', '-y', '-ss', f'{a_:.3f}', '-to', f'{b_:.3f}', '-i', o.vin, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-r', '30', out]); assert r.returncode == 0, r.stderr[-800:]
        elenco.append(out)
    with open(os.path.join(o.lavoro, 'tutto.txt'), 'w') as f:
        for e in elenco: f.write(f"file '{os.path.abspath(e)}'\n")
    r = sh(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(o.lavoro, 'tutto.txt'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
            '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-r', '30', '-movflags', '+faststart', o.vout]); assert r.returncode == 0, r.stderr[-800:]
    print('scritto', o.vout, round(dur(o.vout), 1), 's')

if __name__ == '__main__':
    main()
