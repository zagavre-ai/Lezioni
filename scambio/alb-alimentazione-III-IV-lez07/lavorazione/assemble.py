import json, sys, os, subprocess, re
sys.path.insert(0, '/tmp/w/prod')
from engine import *
OUTD = f'{W}/fin'; os.makedirs(OUTD, exist_ok=True)
ORDER = ['SIGLA', 'COP', 'P0']
def topic(k, mids): return [f'T{k}'] + mids + [f'M{k}', f'PIL{k}', f'Q{k}']
ORDER += topic(1, ['P1', 'I1']) if False else ['T1', 'P1', 'I1', 'M1', 'PIL1', 'Q1']
ORDER += ['T2', 'P2a', 'I2A', 'P2b', 'I2B', 'P2c', 'M2', 'PIL2', 'Q2']
ORDER += ['T3', 'P3a', 'I3', 'P3b', 'M3', 'PIL3', 'Q3']
ORDER += ['T4', 'P4', 'I4', 'M4', 'PIL4', 'Q4']
ORDER += ['T5', 'P5a', 'I5A', 'P5b', 'I5B', 'P5c', 'M5', 'PIL5', 'Q5']
ORDER += ['GLOSS', 'RIPASSO', 'MAPPAFIN', 'VERIFICA', 'SIGLAFIN', 'COMPITI_INTRO', 'COMPITI']
SRC = {'SIGLA': f'{W}/sigla.mp4', 'SIGLAFIN': f'{KIT}/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'}
def src(n): return SRC.get(n) or (f'{SEG}/raw_{"COP" if n=="COP" else n}.mkv')
def run(parte='Parte1', only=None):
    prev = None; tl = []; t = 0.0; fl = []
    for n in ORDER:
        out = f'{OUTD}/{n}.mp4'
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src(n)):
            prev_png = prev if (prev and n != 'SIGLA') else None
            finalize(src(n), out, prev_png, trans=(n != 'SIGLA'), gain=(-0.7 if n in ('P2a','P2b','P3b','P5a','P2c') else 0), tune=(None if re.fullmatch(r'P[0-5][abc]?', n) else 'animation'))
        else:
            pass
        prev = out.replace('.mp4', '_last.png'); d = dur(out)
        tl.append([n, round(t, 3), round(d, 3)]); t += d; fl.append(out)
    open(f'{OUTD}/list.txt', 'w').write(''.join(f"file '{f}'\n" for f in fl))
    json.dump(tl, open(f'{W}/out/timeline_{parte}.json', 'w'))
    video = f'{W}/out/Scienza_e_cultura_dell_alimentazione_Lez7_{parte}_1080p.mp4'
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUTD}/list.txt', '-c', 'copy', '-movflags', '+faststart', video])
    print(video, dur(video), os.path.getsize(video) / 1e6)
if __name__ == '__main__': run()
