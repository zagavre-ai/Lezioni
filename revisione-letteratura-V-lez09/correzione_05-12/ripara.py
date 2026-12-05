#!/usr/bin/env python3
# 05/12 · Sostituzione delle voci Kore rifatte nei pezzi del montaggio consegnato il 25/11 (commit 0e72079).
# Per ogni pezzo: nuova voce al posto della vecchia (stesso inizio, stesso volume), animazione ritemporizzata
# sulla voce nuova con allineamento DTW (frasi corrispondenti), resto del video e dell'audio invariato.
import sys, os, json, subprocess, bisect
import numpy as np
V, TL, VOX, OLD, WD, PART = sys.argv[1:7]      # video, timeline.json, vox nuovi, vox vecchi, cartella lavoro, 1|2
FPS = 30; SR = 48000; SPF = SR // FPS
os.makedirs(WD, exist_ok=True)
OPS = {'1': [('P1_AN5','AP_P1_AN5'),('P1_AN8','AP_P1_AN8'),('P1_AN8b','AP_P1_AN8b')],
       '2': [('R19','INTRO'),('P2_AN1','AP_P2_AN1'),('P2_AN1b','AP_P2_AN1b'),('S5','S1'),('P2_AN3','AP_P2_AN3'),
             ('P2_AN5','AP_P2_AN5'),('P2_AN7b','AP_P2_AN7b'),('GL2','GL'),('RF2','RF')]}[PART]
def sh(c, **k): return subprocess.run(c, check=True, **k)
def pcm(p, sr, ch=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout, np.float32)
tl = json.load(open(TL)); T = {n: (s, d) for n, s, d in tl}
# ---- feature / DTW
def mel(x, sr=16000, nm=40, hop=640, nfft=1024):
    w = np.hanning(nfft); n = 1 + (len(x) - nfft) // hop
    fr = np.stack([x[i*hop:i*hop+nfft]*w for i in range(n)]); S = np.abs(np.fft.rfft(fr, axis=1))**2
    f = np.linspace(0, sr/2, nfft//2+1); m = lambda h: 2595*np.log10(1+h/700)
    pts = np.linspace(m(60), m(7500), nm+2); hz = 700*(10**(pts/2595)-1); B = np.zeros((nm, len(f)))
    for i in range(nm):
        a, b, c = hz[i], hz[i+1], hz[i+2]
        B[i] = np.clip(np.minimum((f-a)/(b-a), (c-f)/(c-b)), 0, None)
    L = np.log(S @ B.T + 1e-7); return L - L.mean(0)
def dtw_map(old, new):
    A = mel(old); B = mel(new); n, m = len(B), len(A)      # righe=nuova, colonne=vecchia
    C = np.sqrt(((B[:, None, :]-A[None, :, :])**2).mean(2)) if n*m < 4e6 else None
    if C is None:
        C = np.empty((n, m), np.float32)
        for i in range(n): C[i] = np.sqrt(((A-B[i])**2).mean(1))
    D = np.full((n+1, m+1), np.inf, np.float64); D[0, 0] = 0
    for i in range(1, n+1):
        Di1 = D[i-1]; Dc = D[i]; ci = C[i-1]
        t = np.minimum(Di1[:-1], Di1[1:])           # diag, su
        for j in range(1, m+1):
            v = t[j-1]; w = Dc[j-1]
            Dc[j] = ci[j-1] + (v if v < w else w)
    i, j = n, m; path = []
    while i > 0 and j > 0:
        path.append((i-1, j-1)); c = (D[i-1, j-1], D[i-1, j], D[i, j-1]); k = int(np.argmin(c))
        if k == 0: i -= 1; j -= 1
        elif k == 1: i -= 1
        else: j -= 1
    path.reverse(); g = np.zeros(n); cnt = np.zeros(n)
    for a, b in path: g[a] += b; cnt[a] += 1
    g = g/np.maximum(cnt, 1)
    k = 9; g = np.convolve(np.pad(g, (k//2, k//2), mode='edge'), np.ones(k)/k, 'valid'); g = np.maximum.accumulate(g)
    return g*0.04   # tempo vecchio (s) per ogni fotogramma nuovo (passo 40 ms)
# ---- audio originale
print('audio…', flush=True)
A = pcm(V, SR, 2).reshape(-1, 2)
tot_frames = int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip().split(',')[0])
ops = []
a16 = pcm(V, 16000, 1)
for nome, pezzo in OPS:
    ps, dur = T[pezzo]; psf = round(ps*FPS); durf = round(dur*FPS)
    vo = pcm(f'{OLD}/{nome}.wav', 16000); vn = pcm(f'{VOX}/{nome}.wav', 16000)
    # inizio esatto della vecchia voce nel video (correlazione cruda 16 kHz, +-0,4 s attorno a +0,5 s)
    s0 = int((psf/FPS)*16000); lo = s0 - 3200; hi = s0 + 12800
    seg = a16[lo:hi+len(vo)]; best = (-1, 0)
    xo = (vo - vo.mean())/ (vo.std()+1e-9)
    nfft = 1 << int(np.ceil(np.log2(len(seg)+len(xo))))
    cc = np.fft.irfft(np.fft.rfft(seg, nfft)*np.fft.rfft(xo[::-1], nfft), nfft)[len(xo)-1:len(seg)]
    i = int(np.argmax(cc[:hi-lo+1])); L = (lo + i)/16000 - psf/FPS
    Vo = len(vo)/16000; Vn = len(vn)/16000
    Ls = int(round((psf/FPS + L)*SR))
    vo48 = pcm(f'{OLD}/{nome}.wav', SR, 1); vn48 = pcm(f'{VOX}/{nome}.wav', SR, 1)
    reg = A[Ls:Ls+len(vo48)].mean(1)
    gain = float(np.sqrt((reg**2).mean())/np.sqrt((vo48**2).mean()))
    g = dtw_map(vo, vn)
    delta_f = int(round((Vn-Vo)*FPS))
    ops.append(dict(nome=nome, pezzo=pezzo, psf=psf, durf=durf, L=L, Ls=Ls, Vo=Vo, Vn=Vn, gain=gain, g=g, delta_f=delta_f,
                    vo48=vo48, vn48=vn48))
    print(f'{nome:8s} {pezzo:10s} inizio {ps:9.3f} voce@+{L:.3f} vecchia {Vo:.2f} nuova {Vn:.2f} dFr {delta_f:+d} gain {gain:.3f}', flush=True)
ops.sort(key=lambda o: o['psf'])
def old_tau(o, tn):          # tempo locale vecchio per tempo locale nuovo (s)
    if tn < o['L']: return tn
    if tn < o['L']+o['Vn']:
        t = tn - o['L']; return o['L'] + float(np.interp(t/0.04, np.arange(len(o['g'])), o['g'], right=o['Vo']))
    return tn - (o['Vn']-o['Vo'])
# ---- audio nuovo (intero)
parts = []; cur = 0
for o in ops:
    parts.append(A[cur*SPF:o['psf']*SPF])
    pa = A[o['psf']*SPF:(o['psf']+o['durf'])*SPF]
    nv = o['vn48']*o['gain']; k = int(0.02*SR); nv = nv.copy(); nv[:k] *= np.linspace(0, 1, k); nv[-k:] *= np.linspace(1, 0, k)
    ln = o['Ls'] - o['psf']*SPF
    new = np.concatenate([pa[:ln], np.repeat(nv[:, None], 2, 1), pa[ln+len(o['vo48']):]])
    n_f = (o['durf']+o['delta_f'])*SPF
    new = new[:n_f] if len(new) >= n_f else np.concatenate([new, np.zeros((n_f-len(new), 2), np.float32)])
    parts.append(new); cur = o['psf']+o['durf']
parts.append(A[cur*SPF:]); AN = np.concatenate(parts); del A
new_total = tot_frames + sum(o['delta_f'] for o in ops)
assert abs(len(AN) - new_total*SPF) < SPF, (len(AN), new_total*SPF)
AN = AN[:new_total*SPF]
AN.astype('<f4').tofile(WD+'/audio.f32')
sh(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',WD+'/audio.f32','-c:a','aac','-b:a','192k','-ar','48000',WD+'/audio.m4a'])
# ---- mappe per i sottotitoli e la timeline
meta = []
cum = 0
for o in ops:
    meta.append(dict(nome=o['nome'], pezzo=o['pezzo'], ps_old=o['psf']/FPS, dur_old=o['durf']/FPS, delta_s=o['delta_f']/FPS, cum_prima=cum/FPS,
                     L=o['L'], Vo=o['Vo'], Vn=o['Vn'], gain=o['gain'],
                     g=[round(float(x), 4) for x in o['g']]))
    cum += o['delta_f']
json.dump(meta, open(WD+'/meta.json', 'w'))
# ---- video: finestre tra fotogrammi chiave
pk = subprocess.run(['ffprobe','-v','error','-select_streams','v','-skip_frame','nokey','-show_entries','frame=pts_time','-of','csv=p=0',V],capture_output=True,text=True).stdout.split()
K = sorted(float(x.strip(',')) for x in pk); Kf = [round(x*FPS) for x in K] + [tot_frames]
wins = []
for o in ops:
    a = Kf[bisect.bisect_right(Kf, o['psf'])-1]; b = Kf[bisect.bisect_left(Kf, o['psf']+o['durf'])]
    if wins and a <= wins[-1][1]: wins[-1][1] = max(wins[-1][1], b); wins[-1][2].append(o)
    else: wins.append([a, b, [o]])
PATCH = None
if PART == '2': PATCH = json.load(open(WD+'/patch.json')) if os.path.exists(WD+'/patch.json') else None
parts = []; curf = 0; W, H = 1920, 1080; FS = W*H*3//2
import patchcard
def run_window(i, a, b, wops):
    out = f'{WD}/w{i}.mp4'
    n_old = b-a; n_new = n_old + sum(o['delta_f'] for o in wops)
    # mappa fotogramma nuovo -> vecchio (relativo ad a)
    mp = []; pos = a
    for o in wops:
        mp += list(range(pos-a, o['psf']-a)); pos = o['psf']
        for m in range(o['durf']+o['delta_f']):
            tau = old_tau(o, m/FPS); k = int(round(tau*FPS)); k = min(max(k, 0), o['durf']-1); mp.append(o['psf']-a+k)
        pos = o['psf']+o['durf']
    mp += list(range(pos-a, b-a)); assert len(mp) == n_new, (len(mp), n_new)
    patches = {}
    for o in wops:
        if o['pezzo'] == 'INTRO' and PART == '2':
            for m in range(o['durf']+o['delta_f']): patches[o['psf']-a+0 + 0] = None
    dec = subprocess.Popen(['ffmpeg','-v','error','-ss','%.5f'%(a/FPS),'-i',V,'-frames:v',str(n_old),'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-profile:v','high','-level','4.0','-pix_fmt','yuv420p','-an',out],stdin=subprocess.PIPE)
    cur = -1; fr = None
    intro = [o for o in wops if o['pezzo'] == 'INTRO' and PART == '2']
    for idx, m in enumerate(mp):
        while cur < m:
            buf = dec.stdout.read(FS)
            if len(buf) < FS: raise SystemExit('fine anticipata del video')
            fr = np.frombuffer(buf, np.uint8).copy(); cur += 1
        out_fr = fr
        for o in intro:
            if o['psf']-a <= m < o['psf']-a+o['durf']:
                out_fr = patchcard.applica(fr, m-(o['psf']-a))
        enc.stdin.write(out_fr.tobytes())
    dec.stdout.close(); enc.stdin.close(); enc.wait(); dec.wait()
    return out, n_new
for i, (a, b, wops) in enumerate(wins):
    if a > curf:
        p = f'{WD}/c{i}.mp4'; sh(['ffmpeg','-v','error','-y','-ss','%.5f'%(curf/FPS),'-i',V,'-map','0:v','-frames:v',str(a-curf),'-c','copy','-an',p]); parts.append(p)
    print('finestra', i, a/FPS, b/FPS, [o['nome'] for o in wops], flush=True)
    p, n = run_window(i, a, b, wops); parts.append(p); curf = b
if curf < tot_frames:
    p = f'{WD}/cfin.mp4'; sh(['ffmpeg','-v','error','-y','-ss','%.5f'%(curf/FPS),'-i',V,'-map','0:v','-frames:v',str(tot_frames-curf),'-c','copy','-an',p]); parts.append(p)
open(WD+'/c.txt','w').write(''.join("file '%s'\n"%os.path.abspath(p) for p in parts))
sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',WD+'/c.txt','-i',WD+'/audio.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',WD+'/finale.mp4'])
print('FATTO', WD+'/finale.mp4', new_total)
