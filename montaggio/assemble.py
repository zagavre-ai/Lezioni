import sys, wave
from main import *

def act_rms(a):
    m = a.mean(axis=1); x = m[np.abs(m) > 0.01]
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9) if len(x) else -99

def run():
    build_all()
    starts = []; t = 0
    for c in CL:
        starts.append(t); t += c['n']
    TOT = t; total_s = TOT / FPS
    mix = np.zeros((int(total_s * SR) + SR * 4, 2), np.float32)
    def put(a, off):
        i = int(round(off * SR))
        if i < 0: a = a[-i:]; i = 0
        mix[i:i + len(a)] += a[:len(mix) - i]
    for k, c in enumerate(CL):
        s0 = starts[k] / FPS
        for a, off in c['audio']:
            if len(a) / SR > 4 and not c['name'].startswith('sigla'):
                g = 10 ** ((-20 - act_rms(a)) / 20); a = a * g
            put(a, s0 + off)
        if c.get('trans_off') is not None and k > 0:
            put(snd('trans') * 0.6, s0 + c['trans_off'])
    mix = mix[:int(total_s * SR)]
    pk = np.abs(mix).max(); print('picco mix', pk)
    raw = f'{W}/aud/mix.f32'; mix.astype(np.float32).tofile(raw)
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw, f'{W}/aud/mix.wav'])
    # loudnorm a due passaggi
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', f'{W}/aud/mix.wav', '-af', 'loudnorm=I=-16:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1]); print(j)
    af = f"loudnorm=I=-16:TP=-2.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/aud/mix.wav', '-af', af, '-ar', str(SR), f'{W}/aud/final.wav'])
    sh(['ffmpeg','-v','error','-y','-i',f'{W}/aud/final.wav','-af',"volume=0.35:enable='between(t,2800.95,2801.03)',alimiter=limit=0.66:attack=2:release=60:level=0",f'{W}/aud/final_l.wav'])
    # video: concat + codifica unica
    lst = f'{W}/clips/all.txt'
    with open(lst, 'w') as f:
        for c in CL: f.write(f"file '{c['video']}'\n")
    out = f'{W}/Cucina_Lez4_Parte1_1080p.mp4'
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', f'{W}/aud/final_l.wav', '-map', '0:v', '-map', '1:a',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out])
    tl = []
    for k, c in enumerate(CL):
        for lab, off in c.get('tl', []): tl.append([lab, round(starts[k] / FPS + off, 3), round(c['n'] / FPS, 3)])
    json.dump(tl, open(f'{W}/timeline_Parte1.json', 'w'))
    json.dump([[c['name'], round(starts[i] / FPS, 3), round(c['n'] / FPS, 3)] for i, c in enumerate(CL)], open(f'{W}/clips_elenco.json', 'w'), indent=0)
    print('totale', total_s, 'min', total_s / 60, 'mancanti', sorted(MISSING))

if __name__ == '__main__': run()
