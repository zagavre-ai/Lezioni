import sys, subprocess, re, json
O = '/home/user/w/out'; lim = sys.argv[1] if len(sys.argv) > 1 else '0.66'
g = json.load(open(f'{O}/assembla.json'))['gain_db']
sh = lambda c: subprocess.run(c, check=True, capture_output=True, text=True)
sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{O}/mix_prov.wav', '-af', f'volume={g:.3f}dB,alimiter=limit={lim}:level=disabled:attack=3:release=60', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', f'{O}/mix_finale.m4a'])
sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{O}/gruppi/lista.txt', '-i', f'{O}/mix_finale.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', f'{O}/Stesura_e_taglio_Lez_Parte1_1080p.mp4'])
r = subprocess.run(['ffmpeg', '-nostats', '-i', f'{O}/Stesura_e_taglio_Lez_Parte1_1080p.mp4', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
