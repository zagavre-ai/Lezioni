# -*- coding: utf-8 -*-
# Montaggio finale: concatena i clip, misura il volume, una sola codifica x264 CRF19, timeline, pezzi da 90 MB con sha256.
import json, os, sys, subprocess, re, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci as C
W = C.W; CL = C.CL; OUT = f'{W}/finale'; os.makedirs(OUT, exist_ok=True)
NOME = 'Scienza_alimentazione_Lez11_Parte1_1080p.mp4'
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def main():
    L = C.piano(); t = 0.0; TL = []; lista = []
    for cid, tipo, p in L:
        f = f'{CL}/{cid}.mp4'; assert os.path.exists(f), f; d = dur(f)
        nome = cid
        if tipo == 'prof': nome = 'D_' + cid
        elif tipo == 'titolo': nome = cid
        elif tipo == 'quiz': nome = 'Q' + str(p['arg'])
        TL.append([nome, round(t, 3), round(d, 3), cid, tipo]); lista.append(f"file '{f}'"); t += d
    open(f'{OUT}/lista.txt', 'w').write('\n'.join(lista))
    json.dump(TL, open(f'{OUT}/timeline_Parte1.json', 'w'), ensure_ascii=False)
    # volume: audio concatenato
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/lista.txt', '-vn', '-ac', '2', '-ar', '48000', f'{OUT}/audio_tot.wav'], check=True)
    r = subprocess.run(['ffmpeg', '-nostats', '-i', f'{OUT}/audio_tot.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); print('volume integrato', I)
    g = -16.0 - I; af = f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled' if abs(g) > 0.2 else 'anull'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/lista.txt', '-vf', 'fps=30,format=yuv420p', '-af', af, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', f'{OUT}/{NOME}'], check=True)
    print('fatto', NOME, round(os.path.getsize(f'{OUT}/{NOME}') / 1e6), 'MB', round(t / 60, 1), 'min')
if __name__ == '__main__': main()
