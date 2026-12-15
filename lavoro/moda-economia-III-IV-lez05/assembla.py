import sys; sys.path.insert(0, '/home/user/w/prod')
import pezzi as P
from lib import *
def ordine():
    o = [('SIGLA', P.W + '/p_sigla.mkv'), ('COPERTINA', P.W + '/p_copertina.mkv')]
    for k, t, a, b in ARGOMENTI:
        o += [(f'T{k}', f'{W}/p_titolo{k}.mkv'), (f'D{k}', f'{W}/p_prof{k}.mkv'), (f'A{k}', f'{W}/p_approf{k}.mkv'), (f'M{k}', f'{W}/p_mappa{k}.mkv'), (f'R{k}', f'{W}/p_pill{k}.mkv'), (f'Q{k}', f'{W}/p_quiz{k}.mkv')]
    o += [('GLOSS', f'{W}/p_glossario.mkv'), ('RIPFIN', f'{W}/p_ripasso.mkv'), ('MAPFIN', f'{W}/p_mappafin.mkv'), ('QV', f'{W}/p_verifica.mkv'),
          ('SIGLAFIN', f'{W}/p_siglafin.mkv'), ('COMPITI_INTRO', f'{W}/p_compiti_intro.mkv'), ('COMPITI', f'{W}/p_compiti.mkv')]
    return o
def main(out_mp4):
    o = ordine(); t = 0; tl = []
    with open(W + '/concat.txt', 'w') as f:
        for n, p in o:
            d = dur(p); tl.append([n, round(t, 3), round(d, 3)]); t += d; f.write(f"file '{p}'\n")
    json.dump(tl, open(W + '/timeline_Parte1.json', 'w'))
    master = W + '/master.mkv'
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + '/concat.txt', '-c', 'copy', master])
    i, pk = lufs(master); g = -16 - i
    print('master', round(dur(master), 2), 'LUFS', i, 'picco', pk, 'gain', g)
    af = f"volume={g:.2f}dB,alimiter=limit=0.89:level=disabled"
    sh(['ffmpeg', '-v', 'error', '-y', '-i', master, '-vf', 'fps=30,format=yuv420p', '-af', af, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out_mp4])
    print(out_mp4, dur(out_mp4), os.path.getsize(out_mp4) / 1e6, 'MB')
if __name__ == '__main__': main(sys.argv[1])
