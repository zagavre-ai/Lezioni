# -*- coding: utf-8 -*-
# Montaggio della lezione: crea le scene (video muto + audio wav esatti) e il manifest. Riparte da dove si è fermato.
import os, sys, json, re, hashlib, wave, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw
import contenuto as C, gfx, sync
from util import *

B = '/home/user/w/b'; PNG = B + '/png'; SC = B + '/sc'; DOC = B + '/doc'; ASR = B + '/asr'; VOX = os.environ.get('VOX', B + '/vox')
KIT = '/home/user/Lezioni/kit'
for d in (PNG, SC, ASR, VOX): os.makedirs(d, exist_ok=True)
JING = {n: KIT + '/suoni/%s.wav' % n for n in ('titolo', 'repaso', 'quiz', 'trans', 'finale')}
BLU = '#0B1530'

def rdwav(p):
    with wave.open(p) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return x.reshape(-1, w.getnchannels()), w.getframerate()
def jingle(n):
    p = B + '/j_%s.wav' % n
    if not os.path.exists(p): sh(['ffmpeg', '-y', '-v', 'error', '-i', JING[n], '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', p])
    return rdwav(p)[0]
def componi(path, d, voce=None, voce_t=0.0, mix=()):
    """audio di scena esatto d secondi: voce (wav 48k stereo) a voce_t, più jingle [(nome, t, gain, max_s)]"""
    n = int(round(d * 48000)); y = np.zeros((n, 2), np.float32)
    def put(x, t, g=1.0, fade_out=0.0):
        i = int(round(t * 48000)); j = min(n, i + len(x))
        if j <= i: return
        s = x[:j - i] * g
        if fade_out:
            k = min(len(s), int(fade_out * 48000)); s[-k:] *= np.linspace(1, 0, k)[:, None]
        y[i:j] += s
    if voce is not None: put(voce, voce_t)
    for nome, t, g, mx in mix:
        x = jingle(nome)
        if mx: x = x[:int(mx * 48000)]
        put(x, t, g, 0.25 if mx else 0.0)
    y = np.clip(y, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes((y * 32767).astype(np.int16).tobytes())

def angoli():
    p = B + '/angoli.png'
    if not os.path.exists(p):
        im = Image.new('RGBA', (412, 309), (255, 255, 255, 255)); m = Image.new('L', (412 * 4, 309 * 4), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, 412 * 4 - 1, 309 * 4 - 1), radius=18 * 4, fill=255)
        m = m.resize((412, 309), Image.LANCZOS); a = Image.eval(m, lambda v: 255 - v)
        im.putalpha(a); im.save(p)
    return p
def banda():
    p = B + '/banda.png'
    if not os.path.exists(p):
        W, H = 900, 1080; a = np.zeros((H, W), np.float32)
        xs = np.arange(W)[None, :] + np.arange(H)[:, None] * 0.35
        c = (xs - W * 0.5) / (W * 0.22); a = np.exp(-c ** 2) * 0.13
        im = np.zeros((H, W, 4), np.uint8); im[..., :3] = 255; im[..., 3] = (a * 255).astype(np.uint8)
        Image.fromarray(im, 'RGBA').save(p)
    return p

def scena(nome, stati, d, wavp, cam=None, band=False, bg='white', fade_in=0.3, fade_out=0.3):
    """crea sc/nome.mp4 (video) esatto a d secondi; ritorna (mp4, wav)"""
    d = fq(d); out = '%s/%s.mp4' % (SC, nome)
    sig = hashlib.md5(json.dumps([[round(t, 3), p] for t, p in stati] + [d, cam, band, bg, os.path.getmtime(wavp)]).encode()).hexdigest()[:12]
    ok = out + '.' + sig
    if os.path.exists(ok) and os.path.exists(out): return out, wavp
    for f in glob.glob(out + '.*'): os.remove(f)
    lst, n = lista_stati(stati, d, '%s/t_%s' % (SC, nome))
    ins = ['-f', 'concat', '-safe', '0', '-i', lst]
    fc = '[0:v]fps=30,format=yuv420p,setsar=1[b]'
    last = 'b'; k = 1
    if cam:
        ins += ['-i', '%s/%s_cam.mp4' % (DOC, cam), '-i', angoli()]
        fc += ';[1:v]crop=412:309:0:0,format=yuv420p[c];[b][c]overlay=1428:148:shortest=1[x];[x][2:v]overlay=1428:148:format=auto[y]'; last = 'y'; k = 3
    if band:
        ins += ['-loop', '1', '-i', banda()]
        fc += ';[%s][%d:v]overlay=x=\'-900+(W+900)*t/%.3f\':y=0:format=auto:shortest=1[z]' % (last, k, d); last = 'z'
    fc += ';[%s]fade=t=in:st=0:d=%.2f:color=%s,fade=t=out:st=%.3f:d=%.2f:color=%s,trim=end_frame=%d,format=yuv420p[o]' % (last, fade_in, bg, d - fade_out, fade_out, bg, n)
    sh(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[o]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', out])
    open(ok, 'w').write('1'); return out, wavp

# ---------------- pagine (numerazione dispensa) ----------------
PAGINE = {}; _p = [0]
def pag(chiave):
    if chiave not in PAGINE: _p[0] += 1; PAGINE[chiave] = _p[0]
    return PAGINE[chiave]
def assegna_pagine():
    pag('cover'); pag('argomenti')
    for k in range(1, 6):
        for s in C.SLIDES[k]:
            for pi in range(len(s['pagine'])): pag(('slide', s['id'], pi))
        pag(('pillola', k))
    for p in range(3): pag(('glossario', p))
    pag('ripasso'); pag('compiti')

# ---------------- eventi delle carte ----------------
def eventi(s):
    """[(t_sorgente, indice_carta)] ordinati"""
    ev = []; ultimo = -1
    for i, (lead, tx, anc) in enumerate(s['carte']):
        if anc:
            ta, sa = sync.trova(anc, s['t0'], s['t1'], 'first')
            if ta and sa >= 0.7: ev.append((ta - 0.15, i))
        tr, sr = sync.trova(lead + ' ' + tx, s['t0'], s['t1'])
        if tr and sr >= 0.5 and tr > ultimo: ev.append((tr - 0.2, i)); ultimo = tr
    ev.sort()
    out = []
    for t, i in ev:
        if out and (t - out[-1][0] < 1.0): out[-1] = (t, i)
        elif out and out[-1][1] == i: continue
        else: out.append((t, i))
    return out
def _mappa(nome):
    return json.load(open('%s/%s_map.json' % (DOC, nome)))
def src2piece(mp, t):
    for a, b, off in mp:
        if t < a: return off
        if a <= t <= b: return off + (t - a)
    a, b, off = mp[-1]; return off + (b - a)

# ---------------- scena docente di un argomento ----------------
def stato_slide(k, s, pi, lit, jobs):
    cards = [(c[0], c[1]) for c in s['carte']]
    idx = s['pagine'][pi]
    label = '%02d · %s' % (k, C.ARG_BREVI[k - 1])
    if s['id'] == 'agil': label = s['etichetta']
    html = gfx.slide(label.upper() if False else label, s['titolo'], [cards[i] for i in idx], (idx.index(lit) if lit in idx else None), pag(('slide', s['id'], pi)), s['pk'], True)
    p = '%s/sl_%s.png' % (PNG, gfx.key(k, s['id'], pi, lit, label)); jobs.append((html, p)); return p

def scena_docente(k, jobs, subs):
    nome = 'D%d' % k; mp = _mappa(nome); T = json.load(open(DOC + '/tagli.json'))[nome]
    d = nfr(dur('%s/%s_cam.mp4' % (DOC, nome))) / 30
    stati = []; log = []
    for s in C.SLIDES[k]:
        ev = eventi(s); t_in = src2piece(mp, max(s['t0'], T['s']))
        pagina_corrente = 0
        # stato iniziale: prima pagina senza carta accesa
        stati.append((t_in, stato_slide(k, s, 0, None, jobs)))
        for t, i in ev:
            pi = [j for j, pg in enumerate(s['pagine']) if i in pg][0]
            stati.append((src2piece(mp, t), stato_slide(k, s, pi, i, jobs)))
        log.append((s['id'], [(round(t, 1), i) for t, i in ev]))
    # ordina e togli duplicati temporali
    stati.sort(key=lambda x: x[0]); out = []
    for t, p in stati:
        if out and t - out[-1][0] < 0.4: out[-1] = (t, p)
        elif out and out[-1][1] == p: continue
        else: out.append((t, p))
    out[0] = (0.0, out[0][1])
    return nome, out, d, log

def main_scenes(jobs, subs):
    assegna_pagine()
if __name__ == '__main__':
    pass
