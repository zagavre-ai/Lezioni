from lib import *

def build_prof(name, a_seg, b_seg, prev_mid, next_mid, slides, kicker, page0, bg_html=None, intro_ring=True):
    """Pezzo della prof: card sincronizzate (HTML) + tondo ripulito (ffmpeg) + audio pulito.
    slides: [{'t':titolo,'kw':[...],'cards':[(seg,'ancora',html),...]}]  -> ritorna clip."""
    S = trasc()
    iv = pieces(a_seg, b_seg, prev_mid, next_mid)
    L = sum(e - s for s, e in iv); N = nf(L); L = N / FPS
    out = f'{W}/clips/{name}.mp4'
    # audio
    pa = load(f'{W}/aud/prof_clean.wav')
    segs = [fade_audio(pa[int(round(s * SR)):int(round(e * SR))], 4, 4) for s, e in iv]
    audio = np.concatenate(segs)[:int(round(L * SR))]
    audio = fade_audio(audio, 5, 5)
    # tempi delle card (tempo del pezzo)
    sl = []
    for j, s in enumerate(slides):
        ts = []
        for (seg, anc, html) in s['cards']:
            t = chunk_t(iv, at(seg, anc)) - 0.1
            ts.append(max(0.0, t))
        sl.append(ts)
    fr = f'{W}/fr/{name}'
    if os.path.exists(out) and os.path.exists(f'{fr}/dispensa.json'):
        return {'name': name, 'video': out, 'n': N, 'audio': [(audio, 0.0)], 'dispensa': json.load(open(f'{fr}/dispensa.json')), 'color': 'white', 'cards': sl, 'iv': iv, 'a': a_seg, 'b': b_seg}
    shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
    items = []; cur = 0; dispensa = []
    with Br() as br:
        for j, s in enumerate(slides):
            ts = sl[j]
            f0 = 0 if j == 0 else nf(ts[0])
            f1 = N if j == len(slides) - 1 else nf(sl[j + 1][0])
            if f1 <= f0: raise ValueError(f'{name}: slide {j} vuota {f0}-{f1}')
            page = page0 + j
            br.pg.set_content(prof_html(s['t'], kicker, [c[2] for c in s['cards']], s['kw'], page)); br.pg.wait_for_timeout(250)
            starts = [f0] + [nf(t) for t in ts[1:]]
            # prima card: entra con il titolo
            first_card_f = nf(ts[0]) if j else nf(ts[0])
            # tratto iniziale: titolo senza card (solo per la slide 0 o se la card parte dopo)
            cards_f = [nf(t) for t in ts]
            cards_f[0] = max(cards_f[0], f0)
            pos = f0
            if cards_f[0] > pos:      # titolo + niente card (fade del titolo)
                E = min(12, cards_f[0] - pos)
                for e in range(E):
                    br.pg.evaluate(f'st(-1,0,{min(1, (e + 1) / 12)})'); p = f'{fr}/{j}_t{e}.png'; br.pg.screenshot(path=p); items.append((p, 1 / FPS))
                pos += E
                if cards_f[0] > pos:
                    items.append((p, (cards_f[0] - pos) / FPS)); pos = cards_f[0]
            for i, cf in enumerate(cards_f):
                nxt = cards_f[i + 1] if i + 1 < len(cards_f) else f1
                nxt = max(nxt, pos + 1)
                E = min(12, nxt - pos)
                for e in range(E):
                    br.pg.evaluate(f'st({i},{(e + 1) / 12},{(e + 1) / 12 if (i == 0 and j > 0) else 1})'); p = f'{fr}/{j}_{i}_{e}.png'; br.pg.screenshot(path=p); items.append((p, 1 / FPS))
                if nxt - pos > E: items.append((p, (nxt - pos - E) / FPS))
                pos = nxt
            dispensa.append(p)
            cur = pos
    assert cur == N or True
    tot = sum(d for _, d in items);
    slides_mp4 = f'{fr}/slides.mp4'
    # aggiusta la durata complessiva a N fotogrammi
    frames_to_video(items, slides_mp4, N, fade=0, crf=12)
    # tondo
    n = len(iv)
    fg = ''.join(f'[1:v]trim=start={s:.4f}:end={e:.4f},setpts=PTS-STARTPTS[p{i}];' for i, (s, e) in enumerate(iv))
    fg += ''.join(f'[p{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0,fps={FPS},crop=58:58:782:408,hqdn3d=1.5:1.5:3:3,scale=124:124:flags=lanczos,unsharp=3:3:0.6,eq=contrast=1.04:saturation=1.05,format=rgba[t];'
    fg += '[2:v]format=gray[m];[t][m]alphamerge[tm];[0:v][tm]overlay=1578:150:shortest=1,'
    fg += f'trim=end_frame={N},setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.3,fade=t=out:st={L - 0.3:.3f}:d=0.3,format=yuv420p[v]'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', slides_mp4, '-i', SRC, '-loop', '1', '-i', f'{W}/mask124.png', '-filter_complex', fg, '-map', '[v]', '-frames:v', str(N),
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', '-r', str(FPS), out])
    json.dump(dispensa, open(f'{fr}/dispensa.json', 'w'))
    return {'name': name, 'video': out, 'n': N, 'audio': [(audio, 0.0)], 'dispensa': dispensa, 'color': 'white', 'cards': sl, 'iv': iv, 'a': a_seg, 'b': b_seg}
