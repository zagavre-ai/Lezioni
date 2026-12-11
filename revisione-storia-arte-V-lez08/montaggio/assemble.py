import sys, json, os
sys.path.insert(0, '/tmp/w')
from eng import *
PARTE = {
 1: ['SIGLA', 'COVER', 'D0'] + sum([[f'T{n}', f'D{n}', f'S{n}', f'P{n}', f'Q{n}'] for n in (1, 2, 3, 4)], []),
 2: ['SIGLA', 'SP'] + sum([[f'T{n}', f'D{n}', f'S{n}', f'P{n}', f'Q{n}'] for n in (5, 6)], []) + ['GL', 'RF', 'MAP', 'VE', 'SIGLAF', 'CI', 'COMP'],
}
def main(p):
    nomi = PARTE[p]; files = [B + n + '.mkv' for n in nomi]
    miss = [f for f in files if not os.path.exists(f)]
    if miss: raise SystemExit('mancano: ' + ' '.join(os.path.basename(m) for m in miss))
    seq = []; tl = []; t = 0.0; k = 0
    for i, (n, f) in enumerate(zip(nomi, files)):
        if i > 0:
            k += 1; bn = f'BR{k:02d}'; bf = B + f'{p}_{bn}.mkv'
            if not os.path.exists(bf): ponte(files[i-1], f, bf)
            seq.append(bf); d = nframes(bf) / FPS; tl.append([bn, round(t, 3), round(d, 3)]); t += d
        seq.append(f); d = nframes(f) / FPS; tl.append([n, round(t, 3), round(d, 3)]); t += d
    json.dump(tl, open(f'/tmp/w/consegna/timeline_Parte{p}.json', 'w'), indent=0)
    open(f'/tmp/w/lista_Parte{p}.txt', 'w').write(''.join(f"file '{x}'\n" for x in seq))
    print('durata', round(t, 1), 'min', round(t / 60, 1))
main(int(sys.argv[1]))
