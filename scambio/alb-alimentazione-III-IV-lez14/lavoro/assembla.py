# -*- coding: utf-8 -*-
import os, sys, json, subprocess
SIG = '/home/user/Lezioni/scambio/caputi/sigle/Sigla_Scienza_alimentazione_15s.mp4'
FIN = '/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
TR = '/home/user/Lezioni/kit/suoni/trans.wav'
PZ = '/work/lez/pezzi'; SC = '/work/lez/scene'
OV = 0.5
SEQ = [('S0', SIG), ('C0', f'{SC}/C0.mp4'), ('D0', f'{PZ}/D0.mp4'), ('AR', f'{SC}/AR.mp4')]
def top(k, parts):
    SEQ.append((f'T{k}', f'{SC}/T{k}.mp4'))
    for n in parts:
        SEQ.append((n, f'{PZ}/{n}.mp4' if n.startswith('D') else f'{SC}/{n}.mp4'))
    for n in (f'M{k}', f'R{k}', f'Q{k}'): SEQ.append((n, f'{SC}/{n}.mp4'))
top(1, ['D1a', 'A1', 'D1b']); top(2, ['D2', 'A2']); top(3, ['D3', 'A3']); top(4, ['D4a', 'A4', 'D4b', 'A4B']); top(5, ['D5a', 'A5', 'D5b'])
# ordine: ..., M, R, Q dopo i pezzi
for n in ['GL', 'RF', 'MF', 'VE']: SEQ.append((n, f'{SC}/{n}.mp4'))
SEQ += [('FP', FIN), ('CI', f'{SC}/CI.mp4'), ('CO', f'{SC}/CO.mp4')]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def main(out, preview=False):
    L = [dur(f) for n, f in SEQ]; N = len(SEQ)
    starts = []; acc = 0
    for i, l in enumerate(L): starts.append(acc); acc += l - OV
    tot = acc + OV
    json.dump([[n, round(s, 3), round(l, 3)] for (n, f), s, l in zip(SEQ, starts, L)], open(out.replace('.mp4', '_timeline.json'), 'w'))
    ins = []; fl = []
    sc = 'scale=640:360' if preview else 'scale=1920:1080'
    for i, (n, f) in enumerate(SEQ):
        ins += ['-i', f]; fl.append(f'[{i}:v]{sc}:flags=bicubic,fps=30,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[v{i}]')
    prev = 'v0'
    for i in range(1, N):
        off = starts[i]; fl.append(f'[{prev}][v{i}]xfade=transition=fade:duration={OV}:offset={off:.3f}[x{i}]'); prev = f'x{i}'
    # audio: ogni pezzo al suo istante; suono di transizione a ogni cambio
    ai = N
    for i, (n, f) in enumerate(SEQ):
        ms = int(starts[i] * 1000)
        fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]')
    tr = []
    for i in range(1, N):
        ms = int((starts[i] - 0.1) * 1000); g = '-9dB' if SEQ[i][0][0] in 'TQR' or SEQ[i][0] in ('GL','RF','VE','CI') else '-4dB'
        fl.append(f'[{N}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={ms}|{ms}[t{i}]'); tr.append(f'[t{i}]')
    # N copie dello stesso input trans: ripeto l'input
    fl2 = []
    ins2 = ins + ['-i', TR] * 1
    # ffmpeg non ripete un input: uso asplit
    fl = [x for x in fl if not x.startswith(f'[{N}:a]')]
    fl.append(f'[{N}:a]aresample=48000,aformat=channel_layouts=stereo,asplit={N-1}' + ''.join(f'[s{i}]' for i in range(1, N)))
    for i in range(1, N):
        ms = int((starts[i] - 0.1) * 1000); g = '-9dB' if SEQ[i][0][0] in 'TQR' or SEQ[i][0] in ('GL','RF','VE','CI') else '-4dB'
        fl.append(f'[s{i}]volume={g},adelay={ms}|{ms}[t{i}]')
    allsrc = ''.join(f'[a{i}]' for i in range(N)) + ''.join(f'[t{i}]' for i in range(1, N))
    fl.append(f'{allsrc}amix=inputs={N + N - 1}:normalize=0:dropout_transition=0,atrim=0:{tot:.3f}[ao]')
    fc = ';\n'.join(fl)
    open(out + '.graph', 'w').write(fc)
    enc = (['-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '32'] if preview else ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19'])
    cmd = ['ffmpeg', '-v', 'error', '-y'] + ins2 + ['-filter_complex_script', out + '.graph', '-map', f'[{prev}]', '-map', '[ao]'] + enc + ['-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out]
    print('totale', round(tot, 1), 's'); subprocess.run(cmd, check=True)
if __name__ == '__main__': main(sys.argv[1], len(sys.argv) > 2)
