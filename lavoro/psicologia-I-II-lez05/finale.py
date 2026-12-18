# -*- coding: utf-8 -*-
import os, sys, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monta as m, dati, voci
from multiprocessing import Pool
LAV = m.LAV; OUT = '/home/user/w/out'; os.makedirs(OUT, exist_ok=True)
NOME = 'Psicologia_Lez5_Parte1_1080p.mp4'

def ricod(path, nome):
    out = f'{LAV}/pezzi/{nome}.mp4'
    if not os.path.exists(out):
        d = float(m.sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).stdout)
        N = round(d * 30)
        r = m.sh(['ffmpeg', '-y', '-v', 'error', '-i', path, '-frames:v', str(N), '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '30', '-g', '60',
                  '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-af', f'volume=-5dB,alimiter=limit=0.78:level=disabled,atrim=0:{N / 30:.4f},apad', '-t', f'{N / 30:.4f}', out])
        if r.returncode: print(r.stderr[-500:]); raise SystemExit(1)
    return out, round(float(m.sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]).stdout) * 30) / 30

def rend(p): return m.render(p)

if __name__ == '__main__':
    pezzi, tl = m.costruisci()
    pezzi += [m.compiti_intro(), m.compiti_pezzo()]
    for p in pezzi:  # le schede non-prof seguite dal prof: trans in coda
        pass
    for i, p in enumerate(pezzi[:-1]):
        if pezzi[i + 1].prof and not p.prof: p.tf = True
    with Pool(1) as pool: files = pool.map(rend, pezzi)
    seq = []; t = 0.0; tlj = []
    s1, d1 = ricod(m.SIGLA, 'SIGLA'); seq.append(s1); t += d1
    marche = {}
    # timeline: istante d'inizio di ogni pezzo marcato
    for (nome, tt, lab) in tl: marche[nome] = (tt + d1, lab)
    sf, df = ricod(m.SIGLA_FIN, 'SIGLA_FIN')
    parte = [(p, f) for p, f in zip(pezzi, files)]
    t_acc = d1; ev = {}
    for p, f in parte:
        if p.nome == 'COMPITI_INTRO':
            seq.append(sf); ev['SIGLA_FIN'] = t_acc; t_acc += df
        seq.append(f); ev[p.nome] = t_acc; t_acc += p.dur
    lst = f'{LAV}/tmp/concat.txt'
    with open(lst, 'w') as fo:
        for f in seq: fo.write(f"file '{f}'\n")
    out = f'{OUT}/{NOME}'
    r = m.sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out])
    print(r.stderr[-500:])
    json.dump(dict(ev=ev, durata=t_acc, marche={k: v for k, v in marche.items()}), open(f'{OUT}/eventi.json', 'w'), indent=1)
    print('OK', out, round(t_acc / 60, 2), 'min', round(os.path.getsize(out) / 1e6), 'MB')
