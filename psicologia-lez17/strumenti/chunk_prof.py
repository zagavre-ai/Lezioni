# -*- coding: utf-8 -*-
# Costruisce, per ogni blocco, il pezzo «docente + slide»: slide a card in sincronia con la voce, riquadro 4:3, audio pulito.
import os, sys, json, subprocess, shutil
sys.path.insert(0, '/home/user/w/b')
import contenuti as c, slides, taglio_prof
from PIL import Image, ImageDraw
SRC = '/home/user/w/src/lez17.mp4'; OUT = '/home/user/w/out'; os.makedirs(OUT + '/st', exist_ok=True)
PAGE = json.load(open('/home/user/w/b/pagine.json')) if os.path.exists('/home/user/w/b/pagine.json') else {}
CAM = 'crop=184:138:871:343,scale=412:309:flags=lanczos,unsharp=5:5:0.8:3:3:0.0,eq=contrast=1.04:saturation=1.06'
def mask():
    f = OUT + '/mask.png'
    if not os.path.exists(f):
        m = Image.new('L', (412, 309), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 411, 308), 18, fill=255); m.save(f)
    return f
def stills(R, keys):
    for sk, lit in keys:
        f = f'{OUT}/st/{sk}_{lit}.png'
        if os.path.exists(f): continue
        sl = c.S[sk]
        R.load(slides.teacher_html(sl, c.ARG[sl['a']]['lab'], sl['a']+1, PAGE.get(sk, 0) or None), sk)
        R.shot(f, -1 if lit is None else lit)
def build(bi, cuts, cues, out, R, limit=None):
    q = lambda d: round(d*30)/30
    pcs = []; o = 0.0
    for (s, e, *_ ) in cuts:
        L = q(e - s); pcs.append((s, s+L, o)); o += L
    tot = o
    def omap(t):
        for (s, e, oo) in pcs:
            if s - 0.5 <= t <= e: return oo + max(0, t - s)
        return None
    ev = []
    for (t, sk, lit) in cues:
        m = omap(t)
        if m is not None: ev.append((q(m), sk, lit))
    ev.sort(); ev[0] = (0.0,) + ev[0][1:]
    dd = []                                      # elimina stati ripetuti consecutivi
    for e in ev:
        if dd and dd[-1][1:] == e[1:]: continue
        if dd and abs(dd[-1][0]-e[0]) < 1e-6: dd[-1] = e; continue
        dd.append(e)
    stills(R, [(e[1], e[2]) for e in dd])
    lst = []
    for i, e in enumerate(dd):
        d = (dd[i+1][0] if i+1 < len(dd) else tot) - e[0]
        lst.append(f"file '{OUT}/st/{e[1]}_{e[2]}.png'\nduration {d:.4f}")
    lst.append(f"file '{OUT}/st/{dd[-1][1]}_{dd[-1][2]}.png'")
    open(f'{OUT}/b{bi}_st.txt', 'w').write('\n'.join(lst))
    if limit: pcs = [(s, min(e, s+limit), oo) for (s, e, oo) in pcs[:1]]; tot = limit
    n = len(pcs); fv = []; fa = []; ins = []
    for i, (s, e, oo) in enumerate(pcs):
        ins += ['-ss', f'{s:.4f}', '-t', f'{e-s:.4f}', '-i', SRC]
        fv.append(f"[{i+2}:v]setpts=PTS-STARTPTS,{CAM}[v{i}]")
        fa.append(f"[{i+2}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={e-s-0.03:.4f}:d=0.03[a{i}]")
    cv = ''.join(f'[v{i}]' for i in range(n)); ca = ''.join(f'[a{i}]' for i in range(n))
    fc = ';'.join(fv + fa) + f";{cv}concat=n={n}:v=1:a=0[cam];{ca}concat=n={n}:v=0:a=1,aresample=48000,highpass=f=80,afftdn=nr=8:nf=-45,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.89[au]"
    fc += ";[0:v]fps=30,format=yuv420p[base];[cam]format=yuva420p[cm];[1:v]format=gray[mk];[cm][mk]alphamerge[cr];[base][cr]overlay=1428:148:shortest=1:format=auto,format=yuv420p[vo]"
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{OUT}/b{bi}_st.txt','-loop','1','-framerate','30','-i',mask(),*ins,'-filter_complex',fc,
        '-map','[vo]','-map','[au]','-t',f'{tot:.4f}','-c:v','libx264','-preset','veryfast','-crf','17','-r','30','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',out], check=True)
    return pcs, dd, tot
if __name__ == '__main__':
    only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 and sys.argv[1] != 'tutti' else None
    limit = float(sys.argv[2]) if len(sys.argv) > 2 else None
    P = taglio_prof.piano(); R = slides.Renderer(); info = {}
    import scene
    R.load(scene.cover_html(True), 'cov'); R.shot(f'{OUT}/st/cover_None.png', 0, 1.0)
    for bi in range(0, len(P)):
        if only is not None and bi not in only: continue
        o = f'{OUT}/prof{bi}.mkv'
        cues = [(0.0, 'cover', None)] if bi == 0 else c.BLOCCHI[bi-1]['cue']
        pcs, dd, tot = build(bi, P[bi], cues, o, R, limit)
        info[bi] = dict(durata=tot, pezzi=[(round(s,3),round(e,3),round(oo,3)) for s,e,oo in pcs], stati=len(dd))
        print('blocco', bi, 'durata', round(tot,2), 'stati', len(dd), flush=True)
    R.close(); json.dump(info, open(f'{OUT}/info_prof{"_t" if limit else ""}.json','w'))
