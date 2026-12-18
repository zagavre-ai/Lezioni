# Costruzione dei pezzi · Storia dell'arte V · lez06
import os, re, json, sys, glob
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '/tmp/w/build')
import lib, core, timing
from lib import W, H, font, NAVY, BLUE, YEL
from core import *
import content as K

VOCI = {k: (' '.join(v) if isinstance(v, list) else v) for k, v in json.load(open('/tmp/w/voci/testi_voci.json')).items()}
PAGES_F = '/tmp/w/build/pages.json'
def pg(key):
    P = json.load(open(PAGES_F)) if os.path.exists(PAGES_F) else {}
    if key not in P: P[key] = len(P) + 1; json.dump(P, open(PAGES_F, 'w'), indent=0)
    return P[key]

# ---------------- slide: schede a card ----------------
CARD_W = 1290
def slide_cards(slide, on=None, label=None, page=1, cam=True, width=CARD_W, kw=True):
    im = lib.base(label, page, cam, slide['kw'] if (cam and kw) else None)
    y = lib.title(im, slide['title'], 186, maxw=1290 if cam else 1700)
    tot = 0
    for k, (e, t, h) in enumerate(slide['cards']):
        st = 'on' if on == k else 'n'
        hgt = lib.draw_card(im, 80, y, width, e, t, st); y += hgt + 20; tot = y
    assert y < 972, ('card oltre il piede', slide['title'], y)
    return im

# ---------------- pezzi del prof ----------------
def build_teacher(name):
    P = K.PEZZI_PROF[name]; c0 = P['c0']; c1 = P['c1']
    n = nfr(c1 - c0); seq = Seq('tp_' + name)
    scenes = P['scene']; label = P['label']; first = True
    for si, sc in enumerate(scenes):
        t0 = max(0.0, sc[2] - c0) if si else 0.0
        ff = 0 if first else 9; first = False
        if sc[0] == 'cards':
            s = sc[1]; page = pg(f"{name}_{si}")
            seq.add(t0, slide_cards(s, None, label, page), ff)
            for k, (e, t, h) in enumerate(s['cards']):
                if h: seq.add(h - c0, slide_cards(s, k, label, page), 3)
    out = f'{PIECES}/{name}.mp4'
    video_teacher(seq, n, c0, out)
    return finish(name, n, out, teacher_audio(c0, n))

# ---------------- voce Kore (o segnaposto) ----------------
def voice(nome):
    x = load_audio(timing.voice_path(nome))
    if timing.is_real(nome):   # livello omogeneo, sempre con la voce intatta
        x = load_audio(timing.voice_path(nome), af='loudnorm=I=-16:TP=-1.5:LRA=7')
    return fade(x, 30, 40)

def voice_blocks(nome, blocks):
    W_ = timing.wav_words(nome, VOCI[nome]); return timing.align(blocks, W_)

def sentences(text): return [s for s in re.split(r'(?<=[.?!])\s+', text.strip()) if s]

# ---------------- schede blu ----------------
def dark_text(im, items):
    d = ImageDraw.Draw(im)
    for it in items: it(d)

def card_title(i):
    n = i; name = f'TIT{i}'
    t, short = K.ARGOMENTI[i - 1]; N = 120
    def frame(k):
        im = lib.dark_overlay_base(); d = ImageDraw.Draw(im)
        a = min(1.0, k)
        num = f'{i:02d}'
        big = font('t', 520); d.text((1130, 130), num, font=big, fill=(255, 255, 255, int(26 * a)))
        lib.spaced(d, (160, 360), 'ARGOMENTO %02d / %02d' % (i, len(K.ARGOMENTI)), font('b', 26), (255, 200, 60, int(255 * a)), 6)
        f = font('t', 92); words = t.split(); lines = []; cur = ''
        for w in words:
            tt = (cur + ' ' + w).strip()
            if f.getlength(tt) <= 1300: cur = tt
            else: lines.append(cur); cur = w
        lines.append(cur)
        for j, l in enumerate(lines): d.text((160, 420 + j * 104), l, font=f, fill=(255, 255, 255, int(255 * a)))
        yy = 420 + len(lines) * 104 + 18
        d.rounded_rectangle((160, yy, 330, yy + 6), 3, fill=(80, 170, 255, int(255 * a)))
        return im
    seq = Seq(name)
    for k, tt in enumerate([0.0, 0.15, 0.3, 0.45, 0.6]): seq.add(tt, frame(min(1, (k + 1) / 4)), 0)
    out = f'{PIECES}/{name}.mp4'; video_dark(seq, N, out)
    a = mix(N, [(0.0, jingle('titolo'), 0.8)])
    return finish(name, N, out, a)

def card_quiz(i):
    name = f'QZ{i}'; N = 150; t, short = K.ARGOMENTI[i - 1]
    im = lib.dark_overlay_base(); d = ImageDraw.Draw(im)
    lib.spaced(d, (160, 330), 'PAUSA DEL VIDEO · QUIZ', font('b', 26), (80, 190, 255, 255), 6)
    d.text((160, 390), 'Quiz %d' % i, font=font('t', 120), fill=(255, 255, 255, 255))
    d.text((160, 535), short, font=font('b', 56), fill=(255, 200, 60, 255))
    d.rounded_rectangle((160, 650, 760, 712), 16, fill=(255, 255, 255, 28))
    d.text((184, 660), "5 domande · serve almeno l'80%", font=font('sb', 32), fill=(235, 242, 255, 255))
    d.text((160, 750), 'Rispondi alle domande, poi premi «Continua».', font=font('r', 30), fill=(170, 195, 235, 255))
    d.ellipse((1380, 400, 1620, 640), outline=(80, 200, 255, 255), width=5)
    d.polygon([(1470, 450), (1470, 590), (1570, 520)], fill=(80, 200, 255, 255))
    d.text((1190, 170), '?', font=font('t', 620), fill=(255, 255, 255, 18))
    seq = Seq(name); seq.add(0, im, 0)
    out = f'{PIECES}/{name}.mp4'; video_dark(seq, N, out)
    a = mix(N, [(0.5, jingle('quiz'), 0.9)])           # scatto a +0,5 s dall'inizio della scheda
    return finish(name, N, out, a)

def card_pillola(i):
    p = K.PILLOLE[f'R{i}']; name = f'RIP{i}'; vname = p['voce']
    sents = sentences(VOCI[vname]); p = dict(p); p['righe'] = sents
    A = voice(vname); tm = voice_blocks(vname, sents)
    lead = 1.6                                      # il jingle apre la scheda, la voce parte dopo
    dur = lead + len(A) / SR + 1.6; N = nfr(dur)
    def frame(on, shown):
        im = lib.dark_overlay_base(); d = ImageDraw.Draw(im)
        lib.spaced(d, (160, 170), 'PILLOLA DI RIPASSO', font('b', 26), (255, 200, 60, 255), 6)
        d.text((160, 205), 'RIPASSO', font=font('t', 78), fill=(255, 255, 255, 255))
        d.text((160, 300), p['titolo'], font=font('b', 40), fill=(90, 200, 255, 255))
        y = 370
        for k, r in enumerate(p['righe']):
            if k >= shown: break
            f = font('sb', 36); lines = lib.wrap_runs([(r, ('sb', 36))], 1440); hh = len(lines) * 46 + 26
            act = (k == on)
            d.rounded_rectangle((160, y, 1760, y + hh), 18, fill=(255, 255, 255, 40 if act else 16), outline=(255, 230, 0, 255) if act else (255, 255, 255, 40), width=5 if act else 2)
            d.ellipse((186, y + hh // 2 - 11, 208, y + hh // 2 + 11), fill=(255, 230, 0, 255) if act else (120, 150, 200, 255))
            yy = y + 13
            for ln in lines:
                d.text((232, yy), ' '.join(w for w, _ in ln), font=f, fill=(255, 255, 255, 255 if act else 175)); yy += 46
            y += hh + 12
        assert y < 1060, ('pillola oltre il fondo', name, y)
        return im
    seq = Seq(name); seq.add(0, frame(-1, 0), 0)
    for k, (a, b) in enumerate(tm): seq.add(lead + a - 0.1, frame(k, k + 1), 4)
    seq.add(lead + tm[-1][1] + 0.4, frame(-1, len(tm)), 4)
    out = f'{PIECES}/{name}.mp4'; video_dark(seq, N, out)
    a = mix(N, [(0.0, jingle('repaso'), 0.7), (lead, A, 1.0)])
    return finish(name, N, out, a)

# ---------------- approfondimento (voce Kore + schema animato dal materiale del prof) ----------------
def approf_frame(key, shown=None, on=-1):
    a = K.APPROF[key]; name = 'APP_' + key; sents = sentences(VOCI[a['voce']]); page = pg(name)
    im0 = lib.base('Approfondimento', page, False); lib.title(im0, a['titolo'], 186, maxw=1700)
    punti = [(sents[i - 1], i) for i in a['punti']]
    if shown is None: shown = len(punti)
    im = im0.copy(); d = ImageDraw.Draw(im)
    lib.shadow(im, (80, 330, 560, 900), 22, 18, (0, 10), 50)
    d.rounded_rectangle((80, 330, 560, 900), 22, fill=BLUE)
    tl = lib.wrap_runs([(a['titolo'], ('t', 50))], 400); yy = 390
    for ln in tl: d.text((120, yy), ' '.join(w for w, _ in ln), font=font('t', 50), fill=(255, 255, 255)); lib.rec(' '.join(w for w, _ in ln), 120, yy, 50); yy += 62
    d.rounded_rectangle((120, yy + 14, 200, yy + 20), 3, fill=YEL)
    d.ellipse((330, 700, 530, 880), outline=(150, 190, 245), width=4); d.ellipse((365, 735, 495, 845), outline=(255, 230, 0), width=4)
    cx = 600; y = 330
    for k, (txt, si) in enumerate(punti):
        if k >= shown: break
        hh = lib.card_height(None, txt, 1840 - cx, 36, 48)
        lib.draw_card(im, cx, y, 1840 - cx, None, txt, 'on' if k == on else 'n', 36, 48); y += hh + 16
    assert y < 975, (name, y)
    return im

def build_approf(key):
    a = K.APPROF[key]; name = 'APP_' + key; vname = a['voce']
    sents = sentences(VOCI[vname]); A = voice(vname); tm = voice_blocks(vname, sents)
    lead = 0.8; dur = lead + len(A) / SR + 1.6; N = nfr(dur)
    punti = [(sents[i - 1], i) for i in a['punti']]
    seq = Seq(name); seq.add(0, approf_frame(key, 0, -1), 0)
    for k, (txt, si) in enumerate(punti):
        seq.add(lead + tm[si - 1][0] - 0.1, approf_frame(key, k + 1, k), 4)
    seq.add(lead + tm[-1][1] + 0.3, approf_frame(key, len(punti), -1), 4)
    out = f'{PIECES}/{name}.mp4'; video_white(seq, N, out)
    return finish(name, N, out, mix(N, [(lead, A, 1.0)]))

# ---------------- cover, agenda ----------------
def cover_img(cam, shown=5, on=None):
    im = lib.base(None, 1, cam)
    d = ImageDraw.Draw(im)
    lib.spaced(d, (80, 148), "PSICOLOGIA · VIDEOLEZIONE", font('b', 22), BLUE, 4)
    f = font('t', 92); words = K.TITOLO.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= (1290 if cam else 1700): cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    y = 210
    for l in lines: d.text((80, y), l, font=f, fill=NAVY); y += 104
    d.rounded_rectangle((80, y + 4, 180, y + 10), 3, fill=BLUE)
    y += 50
    bx0, bx1 = 80, (1360 if cam else 1500)
    lib.shadow(im, (bx0, y, bx1, 960), 20, 16, (0, 8), 36)
    d.rounded_rectangle((bx0, y, bx1, 960), 20, fill=(247, 249, 252), outline=(214, 223, 236), width=2)
    lib.spaced(d, (bx0 + 36, y + 26), 'ARGOMENTI', font('b', 24), BLUE, 4)
    yy = y + 76; step = min(104, (960 - yy - 24) // 5)
    for k, (t, short) in enumerate(K.ARGOMENTI):
        act = (on == k)
        if k >= shown: break
        if act: d.rounded_rectangle((bx0 + 20, yy - 6, bx1 - 20, yy + step - 14), 14, fill=(255, 252, 228), outline=(255, 214, 0), width=4)
        d.ellipse((bx0 + 44, yy + 16, bx0 + 66, yy + 38), fill=YEL if act else (190, 205, 228), outline=NAVY if act else None, width=2)
        d.text((bx0 + 90, yy + 4), t, font=font('sb', 40), fill=NAVY); yy += step
    return im

def build_cover():
    name = 'COVER'; vname = 'B0_BENVENUTO'; A = voice(vname)
    blocks = sentences(VOCI[vname]); assert len(blocks) == 8, len(blocks)
    tm = voice_blocks(vname, blocks); lead = 0.8; dur = lead + len(A) / SR + 1.2; N = nfr(dur)
    seq = Seq(name); seq.add(0, cover_img(False, 0, None), 0)
    for k in range(5): seq.add(lead + tm[k + 2][0] - 0.1, cover_img(False, k + 1, k), 4)
    seq.add(lead + tm[7][0] - 0.1, cover_img(False, 5, None), 4)
    out = f'{PIECES}/{name}.mp4'; video_white(seq, N, out)
    return finish(name, N, out, mix(N, [(lead, A, 1.0)]))

def build_agenda_im():
    im = lib.base('Argomenti della lezione', pg('agenda'), True, None)
    y = lib.title(im, 'Argomenti', 186, maxw=1290)
    for k, (t, s_) in enumerate(K.ARGOMENTI):
        h = lib.draw_card(im, 80, y, 1290, '%d' % (k + 1), t, 'n'); y += h + 14
    return im

def build_intro():
    """il prof sopra la copertina, poi la slide degli argomenti (negli ultimi secondi)"""
    name = 'INTRO'; c0, c1 = K.cut(0.9, 154.5)
    n = nfr(c1 - c0); seq = Seq(name)
    seq.add(0, cover_img(True, 5, None), 0)
    seq.add(n / FPS - 14.0, build_agenda_im(), 9)
    out = f'{PIECES}/{name}.mp4'; video_teacher(seq, n, c0, out)
    return finish(name, n, out, teacher_audio(c0, n))

# ---------------- glossario, ripasso finale, verifica ----------------
def build_glossario():
    name = 'GLOSS'; vname = 'GL_GLOSSARIO'; A = voice(vname)
    S = sentences(VOCI[vname]); assert len(S) == 11, len(S)
    GL = [tuple(x.split(': ', 1)) for x in S[1:]]
    tm = voice_blocks(vname, S); lead = 0.8; N = nfr(lead + len(A) / SR + 1.6)
    pages = [[0, 1, 2], [3, 4, 5], [6, 7], [8, 9]]
    seq = Seq(name)
    def slide(pi, on):
        im = lib.base('Glossario', pg(f'gloss{pi}'), False); y = lib.title(im, 'Glossario', 186, maxw=1700)
        for k in pages[pi]:
            t, dfn = GL[k]
            h = lib.draw_card(im, 80, y, 1760, t, dfn, 'on' if k == on else 'n'); y += h + 22
        assert y < 975, (pi, y); return im
    seq.add(0, slide(0, -1), 0)
    for k in range(10):
        pi = [i for i, p in enumerate(pages) if k in p][0]
        seq.add(lead + tm[k + 1][0] - 0.1, slide(pi, k), 9 if (k == pages[pi][0] and k) else 3)
    out = f'{PIECES}/{name}.mp4'; video_white(seq, N, out)
    return finish(name, N, out, mix(N, [(lead, A, 1.0)]))

def build_ripasso_finale():
    name = 'RIEPILOGO'; vname = 'F_RIPASSO_FINALE'; A = voice(vname)
    S = sentences(VOCI[vname]); blocks = [S[0]]; cur = []; RF = []
    for s_ in S[1:]:
        if re.match(r'^(Primo|Secondo|Terzo|Quarto|Quinto) argomento\.$', s_):
            if cur: blocks.append(' '.join(cur)); RF.append(' '.join(cur)); cur = []
        else: cur.append(s_)
    blocks.append(' '.join(cur)); RF.append(' '.join(cur))
    # i blocchi devono includere anche la frase «Primo argomento.» per il tempo giusto
    blocks = [S[0]] + [S[1 + 2 * i] + ' ' + S[2 + 2 * i] for i in range(5)]
    assert len(blocks) == 6 and len(RF) == 5, (len(blocks), len(RF))
    tm = voice_blocks(vname, blocks); lead = 1.6; N = nfr(lead + len(A) / SR + 1.6)
    TIT = [t for t, _ in K.ARGOMENTI]
    def frame(on, shown):
        im = lib.dark_overlay_base(); d = ImageDraw.Draw(im)
        lib.spaced(d, (160, 150), 'ARGOMENTO PER ARGOMENTO', font('b', 26), (255, 200, 60, 255), 6)
        d.text((160, 185), 'RIPASSO FINALE', font=font('t', 76), fill=(255, 255, 255, 255))
        y = 295
        for k in range(5):
            if k >= shown: break
            txt = RF[k]; act = (k == on); lines = lib.wrap_runs([(txt, ('r', 32))], 1000); hh = max(len(lines) * 42, 90) + 26
            d.rounded_rectangle((160, y, 1760, y + hh), 18, fill=(255, 255, 255, 40 if act else 16), outline=(255, 230, 0, 255) if act else (255, 255, 255, 40), width=5 if act else 2)
            d.ellipse((186, y + hh // 2 - 11, 208, y + hh // 2 + 11), fill=(255, 230, 0, 255) if act else (120, 150, 200, 255))
            tl = lib.wrap_runs([(TIT[k], ('b', 32))], 400); yy0 = y + (hh - len(tl) * 42) // 2
            for ln in tl: d.text((232, yy0), ' '.join(w for w, _ in ln), font=font('b', 32), fill=(120, 215, 255, 255 if act else 190)); yy0 += 42
            yy = y + 13
            for ln in lines:
                d.text((690, yy), ' '.join(w for w, _ in ln), font=font('r', 32), fill=(255, 255, 255, 255 if act else 175)); yy += 42
            y += hh + 10
        assert y < 1075, y; return im
    seq = Seq(name); seq.add(0, frame(-1, 0), 0)
    for k in range(5): seq.add(lead + tm[k + 1][0] - 0.1, frame(k, k + 1), 4)
    seq.add(lead + tm[5][1] + 0.3, frame(-1, 5), 4)
    out = f'{PIECES}/{name}.mp4'; video_dark(seq, N, out)
    return finish(name, N, out, mix(N, [(0.0, jingle('repaso'), 0.7), (lead, A, 1.0)]))

def build_verifica():
    name = 'VERIFICA'; vname = 'V_VERIFICA'; A = voice(vname); lead = 1.0; N = nfr(lead + len(A) / SR + 2.0)
    im = lib.dark_overlay_base(); d = ImageDraw.Draw(im)
    lib.spaced(d, (160, 330), 'PAUSA DEL VIDEO · VERIFICA', font('b', 26), (80, 190, 255, 255), 6)
    d.text((160, 390), 'Verifica finale', font=font('t', 112), fill=(255, 255, 255, 255))
    d.text((160, 530), 'Verifica di sbarramento', font=font('b', 54), fill=(255, 200, 60, 255))
    d.rounded_rectangle((160, 640, 900, 702), 16, fill=(255, 255, 255, 28))
    d.text((184, 650), "10 domande · serve almeno l'80%", font=font('sb', 32), fill=(235, 242, 255, 255))
    d.text((160, 740), 'Rispondi alle domande, poi premi «Continua».', font=font('r', 30), fill=(170, 195, 235, 255))
    d.ellipse((1380, 400, 1620, 640), outline=(80, 200, 255, 255), width=5)
    d.polygon([(1470, 450), (1470, 590), (1570, 520)], fill=(80, 200, 255, 255))
    seq = Seq(name); seq.add(0, im, 0)
    out = f'{PIECES}/{name}.mp4'; video_dark(seq, N, out)
    return finish(name, N, out, mix(N, [(0.0, jingle('titolo'), 0.7), (lead + 1.0, A, 1.0)]))

# ---------------- sigle ----------------
def build_sigla(path, name, gain=1.0):
    d = float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).stdout)
    N = nfr(d); out = f'{PIECES}/{name}.mp4'
    sh(['ffmpeg', '-y', '-v', 'error', '-i', path, '-vf', 'scale=1920:1080:flags=lanczos,fps=30,format=yuv420p', '-frames:v', str(N)] + ENC + ['-force_key_frames', kf(N), '-an', out])
    A = load_audio(path)[:N * SPF]
    if len(A) < N * SPF: A = np.vstack([A, np.zeros((N * SPF - len(A), 2), np.float32)])
    return finish(name, N, out, A * gain)
