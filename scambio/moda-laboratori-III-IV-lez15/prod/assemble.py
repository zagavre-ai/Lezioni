# Montaggio finale: corpi dei pezzi + giunzioni da 0,6 s (dissolvenza video 0,3 s nel silenzio, audio in sequenza)
import sys, json, os, subprocess, re
sys.path.insert(0, '/home/user/w/prod')
import build_pezzi as B
from engine import sh
KIT = '/home/user/Lezioni/kit/sigle'; O = '/home/user/w/out'
def fil(pid):
    if pid == 'SIG': return f'{KIT}/Sigla_Laboratori_moda_15s.mp4'
    if pid == 'SF': return f'{KIT}/Sigla_finale_5s_con_avviso_diritti.mp4'
    return f'{O}/{pid}.mp4' if pid[0] == 'D' else f'{O}/np/{pid}.mp4'
def nfr(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip()
    return int(r.rstrip(','))
def grafo(ORD, N, video=True, jx=9):
    S = []; seg = []; k = 0
    def vtrim(i, a, b, tag): return f"[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[{tag}]"
    def atrim(i, a, b, tag): return f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=start={a/30:.5f}:end={b/30:.5f},asetpts=PTS-STARTPTS[{tag}]"
    n = len(ORD)
    for i in range(n):
        s = 0 if i == 0 else jx; e = N[i] if i == n - 1 else N[i] - jx
        if video: S.append(vtrim(i, s, e, f'bv{i}'))
        S.append(atrim(i, s, e, f'ba{i}'))
        seg.append(('b', i))
        if i < n - 1:
            if video:
                S.append(vtrim(i, N[i] - jx, N[i], f'xa{i}') .replace(f'[xa{i}]', f'[xa{i}r]'))
                S.append(f"[xa{i}r]tpad=stop_mode=clone:stop_duration={jx/30:.4f}[xa{i}]")
                S.append(vtrim(i + 1, 0, jx, f'yb{i}r'))
                S.append(f"[yb{i}r]tpad=start_mode=clone:start_duration={jx/30:.4f}[yb{i}]")
                S.append(f"[xa{i}][yb{i}]blend=all_expr='A*(1-min(1,max(0,(T-0.15)/0.3)))+B*min(1,max(0,(T-0.15)/0.3))',format=yuv420p[jv{i}]")
            S.append(atrim(i, N[i] - jx, N[i], f'xs{i}')); S.append(atrim(i + 1, 0, jx, f'ys{i}'))
            S.append(f"[xs{i}][ys{i}]concat=n=2:v=0:a=1[ja{i}]")
            seg.append(('j', i))
    if video: ins = ''.join(f"[{'bv' if t == 'b' else 'jv'}{i}][{'ba' if t == 'b' else 'ja'}{i}]" for t, i in seg); S.append(f"{ins}concat=n={len(seg)}:v=1:a=1[v][a]")
    else: ins = ''.join(f"[{'ba' if t == 'b' else 'ja'}{i}]" for t, i in seg); S.append(f"{ins}concat=n={len(seg)}:v=0:a=1[a]")
    return ';\n'.join(S)
def segmenti(n): 
    L = []
    for i in range(n):
        L.append(('b', i))
        if i < n - 1: L.append(('j', i))
    return L
def grafo_video(ORD, N, seg, jx=9):
    need = sorted({x for t, i in seg for x in ((i,) if t == 'b' else (i, i + 1))}); loc = {p: k for k, p in enumerate(need)}; S = []; n = len(ORD)
    def vtrim(i, a, b, tag): return f"[{loc[i]}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[{tag}]"
    for t, i in seg:
        if t == 'b':
            s0 = 0 if i == 0 else jx; e = N[i] if i == n - 1 else N[i] - jx; S.append(vtrim(i, s0, e, f'bv{i}'))
        else:
            S.append(vtrim(i, N[i] - jx, N[i], f'xa{i}r')); S.append(f"[xa{i}r]tpad=stop_mode=clone:stop_duration={jx/30:.4f}[xa{i}]")
            S.append(vtrim(i + 1, 0, jx, f'yb{i}r')); S.append(f"[yb{i}r]tpad=start_mode=clone:start_duration={jx/30:.4f}[yb{i}]")
            S.append(f"[xa{i}][yb{i}]blend=all_expr='A*(1-min(1,max(0,(T-0.15)/0.3)))+B*min(1,max(0,(T-0.15)/0.3))',format=yuv420p[jv{i}]")
    ins = ''.join(f"[{'bv' if t == 'b' else 'jv'}{i}]" for t, i in seg); S.append(f"{ins}concat=n={len(seg)}:v=1:a=0[v]")
    return need, ';\n'.join(S)
def run(ORD=None, out=f'{O}/Stesura_e_taglio_Lez_Parte1_1080p.mp4', gsize=10):
    ORD = ORD or B.ORD
    F = [fil(p) for p in ORD]; N = [nfr(f) for f in F]; inp = [x for f in F for x in ('-i', f)]
    open(f'{O}/g_a.txt', 'w').write(grafo(ORD, N, video=False))
    wav = f'{O}/mix_prov.wav'
    sh(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex_script', f'{O}/g_a.txt', '-map', '[a]', '-ar', '48000', '-c:a', 'pcm_f32le', wav])
    r = subprocess.run(['ffmpeg', '-nostats', '-i', wav, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); g = -16 - I; print('LUFS provvisorio', I, 'gain', g, flush=True)
    af = f'{O}/mix_finale.m4a'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', f'volume={g:.3f}dB,alimiter=limit=0.85:level=disabled:attack=5:release=80', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', af])
    n = len(ORD); W = f'{O}/gruppi'; os.makedirs(W, exist_ok=True); parts = []; jx = 9
    enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', '30', '-pix_fmt', 'yuv420p', '-g', '60', '-an']
    for i in range(n):
        s0 = 0 if i == 0 else jx; e = N[i] if i == n - 1 else N[i] - jx; fb = f'{W}/b{i:02d}.mp4'
        if not os.path.exists(fb + '.ok'):
            sh(['ffmpeg', '-v', 'error', '-y', '-i', F[i], '-vf', f'trim=start_frame={s0}:end_frame={e},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1'] + enc + [fb]); open(fb + '.ok', 'w').write('1')
        parts.append(fb); print('corpo', ORD[i], flush=True)
        if i < n - 1:
            fj = f'{W}/j{i:02d}.mp4'
            if not os.path.exists(fj + '.ok'):
                gr = (f"[0:v]fps=30,format=yuv420p,setsar=1,trim=end_frame={jx},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={jx/30:.4f}[x];"
                      f"[1:v]fps=30,format=yuv420p,setsar=1,trim=end_frame={jx},setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration={jx/30:.4f}[y];"
                      "[x][y]blend=all_expr='A*(1-min(1,max(0,(T-0.15)/0.3)))+B*min(1,max(0,(T-0.15)/0.3))',format=yuv420p[v]")
                sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{(N[i]-jx)/30:.5f}', '-i', F[i], '-i', F[i + 1], '-filter_complex', gr, '-map', '[v]', '-frames:v', str(2 * jx)] + enc + [fj]); open(fj + '.ok', 'w').write('1')
            parts.append(fj)
    open(f'{W}/lista.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/lista.txt', '-i', af, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', out])
    tl = []; t = 0.0
    for i, p in enumerate(ORD):
        s = 0 if i == 0 else 9; e = N[i] if i == len(ORD) - 1 else N[i] - 9
        tl.append((p, round(t - (0.3 if i else 0), 3), N[i] / 30)); t += (e - s) / 30 + (0.6 if i < len(ORD) - 1 else 0)
    json.dump(dict(ordine=ORD, frames=N, ctimeline=tl, gain_db=g), open(f'{O}/assembla.json', 'w'))
    print('fatto', out, flush=True)
if __name__ == '__main__': run()
