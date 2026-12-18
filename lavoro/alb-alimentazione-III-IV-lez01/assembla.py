# -*- coding: utf-8 -*-
# Assembla una Parte: concatena i video (copia, una sola codifica), unisce gli audio, normalizza -16 LUFS, codifica AAC, scrive timeline.
import os, sys, json, subprocess, re
sys.path.insert(0, '/tmp/w/eng')
import parts, scene as S, spec
W = '/tmp/w'; P = f'{W}/pezzi'; SC = S.SC
OUTD = f'{W}/uscita'; os.makedirs(OUTD, exist_ok=True)
NOME = 'Scienza_alimentazione_Lez1_Parte%d'

def sh(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, **k)
    if r.returncode: print(r.stderr[-1200:]); raise SystemExit(1)
    return r.stdout

def vdur(f):   # durata reale della traccia video (frame/30)
    o = sh(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f])
    return int(o.strip()) / 30.0

def pezzi(parte):
    L = []   # (nome_timeline, video, audio_wav, etichetta)
    for kind, a, pg in parts.manifest(parte):
        if kind == 'prof0': L.append(('D0', f'{P}/prof_a0.mkv', None, 'Introduzione della prof'))
        elif kind == 'prof': L.append((f'D{a}', f'{P}/prof_a{a}.mkv', None, 'La prof spiega: ' + spec.ARG[a][0]))
        else:
            nm = f'{kind}{a if a is not None else ""}'
            j = json.load(open(f'{P}/{nm}.json'))
            tn = {'titolo': f'T{a}', 'quiz': f'Q{a}', 'ap': f'A{a}', 'mappa': f'M{a}', 'pillola': f'R{a}', 'sigla': 'S0', 'cover': 'C0', 'argomenti': 'AR',
                  'spiegone': 'SP', 'glossario': 'GL', 'ripasso': 'RF', 'verifica': 'VF', 'sigla_finale': 'SF', 'chiusura1': 'FP'}[kind]
            L.append((tn, j['v'], j['a'], nm))
    return L

def main(parte):
    L = pezzi(parte)
    nome = NOME % parte
    wd = f'{OUTD}/lavoro{parte}'; os.makedirs(wd, exist_ok=True)
    tl = []; t = 0.0; vl = []; al = []
    for i, (tn, v, a, lab) in enumerate(L):
        d = vdur(v)
        wav = f'{wd}/a{i:03d}.wav'
        if a is None:   # audio PCM nel mkv della prof
            sh(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vn', '-af', f'apad,atrim=0:{d:.4f}', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', wav])
        else:
            sh(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f'apad,atrim=0:{d:.4f}', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', wav])
        vm = f'{wd}/v{i:03d}.mp4'
        sh(['ffmpeg', '-v', 'error', '-y', '-i', v, '-an', '-c:v', 'copy', '-movflags', '+faststart', vm])
        vl.append(vm); al.append(wav); tl.append([tn, round(t, 3), round(d, 3)]); t += d
        print(i, tn, round(d, 2), flush=True)
    json.dump(tl, open(f'{OUTD}/timeline_Parte{parte}.json', 'w'))
    # concat video (copia)
    with open(f'{wd}/v.txt', 'w') as fh:
        for v in vl: fh.write(f"file '{v}'\n")
    with open(f'{wd}/a.txt', 'w') as fh:
        for w in al: fh.write(f"file '{w}'\n")
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{wd}/a.txt', '-c:a', 'pcm_s16le', f'{wd}/tutto.wav'])
    # loudnorm a due passate
    o = subprocess.run(['ffmpeg', '-v', 'info', '-i', f'{wd}/tutto.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(o[o.rindex('{'):])
    ln = f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{wd}/tutto.wav', '-af', ln + ',aresample=48000', '-c:a', 'pcm_s16le', f'{wd}/tutto_norm.wav'])
    out = f'{OUTD}/{nome}_1080p.mp4'
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{wd}/v.txt', '-i', f'{wd}/tutto_norm.wav', '-map', '0:v', '-map', '1:a',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out])
    print('fatto', out, round(t, 1), 'loudnorm in', m['input_i'])

if __name__ == '__main__':
    main(int(sys.argv[1]))
