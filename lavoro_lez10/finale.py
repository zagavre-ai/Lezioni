import sys, json, glob
import build as B
from lib import *
def main():
    B.build()
    out = f'{W}/consegna'; os.makedirs(out, exist_ok=True)
    tl = B.assembla(out)
    names = {n: i for i, (n, f) in enumerate(B.seq)}
    # timeline: [nome, inizio, durata] per i segmenti con nome speciale
    starts = []; t = 0
    for n, f in B.seq: d = dur(f); starts.append((t, d)); t += d
    T = []
    for n, i in B.TL:
        a, d = starts[i]; T.append([n, round(a, 3), round(d, 3)])
    T.append(['FINE', round(t, 3), 0])
    nome = 'Psicologia_Lez10_Parte1_1080p'
    v = f'{out}/{nome}.mp4'; tmp = f'{out}/_v.mp4'; wv = f'{out}/_a.wav'
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/lista_v.txt', '-c', 'copy', tmp])
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/lista_a.txt', '-c', 'copy', wv])
    m = sh(['ffmpeg', '-v', 'info', '-i', wv, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-']).stderr
    j = json.loads(m[m.rfind('{'):m.rfind('}') + 1]); print('prima', j['input_i'], j['input_tp'])
    af = f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    sh(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-i', wv, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', v])
    os.remove(tmp); os.remove(wv)
    # sottotitoli + timeline con segmenti D* (pezzi del prof)
    items = []
    for n, f in B.seq:
        pass
    pr = [(f[:-4] + '.wav', starts[i][0]) for i, (n, f) in enumerate(B.seq) if n.startswith('prof') or n == 'intro_prof']
    for i, (n, f) in enumerate(B.seq):
        if n == 'intro_prof': T.append(['D0', round(starts[i][0], 3), round(starts[i][1], 3)])
    json.dump(T, open(f'{out}/timeline_Parte1.json', 'w'), indent=0)
    import sub; sub.main(pr, f'{out}/{nome}.vtt')
    print('VIDEO', v, round(dur(v), 2), 's', 'segnaposto:', sorted(B.SEGNAPOSTO))
if __name__ == '__main__': main()
