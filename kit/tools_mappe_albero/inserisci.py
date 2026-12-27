#!/usr/bin/env python3
"""Inserisce scene (mkv) in una Parte gia' codificata, senza rifare il montaggio: taglia al fotogramma esatto sul confine di un pezzo,
mette la scena, ricodifica la sola Parte (x264 veryfast CRF 19, AAC 192k 48 kHz). Aggiorna timeline, vtt e scheda.
uso: inserisci.py parte.mp4 timeline.json piano.json out_dir
piano.json: {"nome_uscita":"Laboratori_Lez1_Parte1_1080p", "inserti":[{"prima_di":"P1","scena":"M1.mkv","nome":"MAPPA1"}, ...],
             "vtt":"in.vtt","scheda":"scheda_pubblicazione_Parte1.json"}
"""
import json, os, sys, subprocess, re
FPS = 30; SR = 48000
def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def nfr(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout
    return int(r.strip().split(',')[0])
def main():
    part, tl, piano, outd = sys.argv[1:5]
    P = json.load(open(piano)); T = json.load(open(tl)); os.makedirs(outd, exist_ok=True)
    start = {n: s for n, s, d in T}
    ins = []
    for it in P['inserti']:
        if it['prima_di'] == 'FINE': t = T[-1][1] + T[-1][2]
        else: t = start[it['prima_di']]
        ins.append((round(t * FPS), it)); 
    ins.sort(key=lambda x: x[0])
    total_f = nfr(part)
    scene_f = [nfr(it['scena']) for _, it in ins]
    inputs = ['-i', part] + sum([['-i', it['scena']] for _, it in ins], [])
    fc = []; labs = []
    cur = 0
    for k, (fr, it) in enumerate(ins):
        if fr > cur:
            fc.append("[0:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS,fps=30[v%da];[0:a]atrim=start_sample=%d:end_sample=%d,asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[a%da]" % (cur, fr, k, round(cur / FPS * SR), round(fr / FPS * SR), k))
            labs.append('[v%da][a%da]' % (k, k))
        fc.append("[%d:v]setpts=PTS-STARTPTS,fps=30,format=yuv420p[v%db];[%d:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS[a%db]" % (k + 1, k, k + 1, k))
        labs.append('[v%db][a%db]' % (k, k)); cur = fr
    if cur < total_f:
        fc.append("[0:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS,fps=30[vz];[0:a]atrim=start_sample=%d,asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[az]" % (cur, total_f, round(cur / FPS * SR)))
        labs.append('[vz][az]')
    fc.append(''.join(labs) + 'concat=n=%d:v=1:a=1[v][a]' % len(labs))
    out = os.path.join(outd, P['nome_uscita'] + '.mp4')
    cmd = ['ffmpeg', '-y', '-v', 'error', '-stats'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-r', '30',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out]
    open(os.path.join(outd, 'ffmpeg_cmd.txt'), 'w').write(' '.join(cmd))
    subprocess.run(cmd, check=True)
    # nuova timeline: ogni inserto sposta tutto cio' che segue
    newT = []; shift = 0.0; k = 0
    ins_t = [(fr / FPS, it, scene_f[i] / FPS) for i, (fr, it) in enumerate(ins)]
    pos = []  # (tempo_originale, spostamento_cumulativo_dopo)
    cum = 0.0; ev = []
    for t, it, d in ins_t:
        ev.append((t, d, it['nome']))
    for n, s, d in T:
        add = sum(d_ for t_, d_, _ in ev if t_ <= s + 1e-6 and not (n == 'SIGF' and False))
        newT.append([n, round(s + add, 3), d])
    for t_, d_, nome in ev:
        add = sum(dd for tt, dd, _ in ev if tt < t_)
        newT.append([nome, round(t_ + add, 3), round(d_, 3)])
    newT.sort(key=lambda x: x[1])
    json.dump(newT, open(os.path.join(outd, P.get('nome_timeline', 'timeline.json')), 'w'))
    def spost(t):
        return t + sum(d for tt, d, _ in ev if tt <= t + 1e-6)
    if P.get('vtt'):
        def conv(m):
            def f(x):
                h, mi, s = x.split(':'); v = int(h) * 3600 + int(mi) * 60 + float(s); v = spost(v); return '%02d:%02d:%06.3f' % (v // 3600, (v % 3600) // 60, v % 60)
            return f(m.group(1)) + ' --> ' + f(m.group(2))
        txt = open(P['vtt']).read()
        open(os.path.join(outd, P['nome_uscita'].replace('_1080p', '') + '.vtt'), 'w').write(re.sub(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)', conv, txt))
    print(json.dumps(dict(out=out, frames_attesi=total_f + sum(scene_f), inserti=[(it['nome'], round(d, 2)) for _, it, d in ins_t])))
if __name__ == '__main__': main()
