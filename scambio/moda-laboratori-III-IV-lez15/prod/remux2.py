import sys, subprocess, re, json
sys.path.insert(0, '/home/user/w/prod')
import assemble as A
O = '/home/user/w/out'; lim = sys.argv[1] if len(sys.argv) > 1 else '0.7'
sh = lambda c: subprocess.run(c, check=True, capture_output=True, text=True)
a = json.load(open(f'{O}/assembla.json')); ORD = a['ordine']; F = [A.fil(p) for p in ORD]; inp = [x for f in F for x in ('-i', f)]
import os
if '--rifai' in sys.argv or not os.path.exists(f'{O}/mix_prov.f32'):
    sh(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex_script', f'{O}/g_a.txt', '-map', '[a]', '-ar', '48000', '-c:a', 'pcm_f32le', f'{O}/mix_prov.wav']); open(f'{O}/mix_prov.f32', 'w').write('1')
def lufs(p, af=''):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', p] + (['-af', af] if af else []) + ['-af', (af + ',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
# (mix_prov float già pronto: salto il rifacimento)
# guadagno per arrivare a -16 LUFS DOPO il limitatore (iterazione)
g = a.get('gain_db', 0.0)
for k in range(3):
    af = f'volume={g:.3f}dB,aresample=192000,alimiter=limit={lim}:level=disabled:attack=1:release=60,aresample=48000'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{O}/mix_prov.wav', '-af', af, '-c:a', 'pcm_f32le', f'{O}/mix_lim.wav'])
    I, P = lufs(f'{O}/mix_lim.wav'); print('iter', k, 'gain', round(g, 2), 'LUFS', I, 'peak', P, flush=True)
    if abs(I + 16) < 0.25: break
    g += (-16 - I)
a['gain_db'] = g; json.dump(a, open(f'{O}/assembla.json', 'w'))
sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{O}/mix_lim.wav', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', f'{O}/mix_finale.m4a'])
sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/gruppi/lista.txt', '-i', f'{O}/mix_finale.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', f'{O}/Stesura_e_taglio_Lez_Parte1_1080p.mp4'])
print('finale', lufs(f'{O}/Stesura_e_taglio_Lez_Parte1_1080p.mp4'))
