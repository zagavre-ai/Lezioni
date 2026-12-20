# -*- coding: utf-8 -*-
# Costruisce tutte le scene nell'ordine della lezione e scrive manifest.json (riparte da dove era).
import os, sys, json, re, glob, subprocess
import numpy as np
import contenuto as C, gfx, sync, montaggio as M
from montaggio import *
from util import *

KORE_LEAD, KORE_TAIL = 0.8, 0.7
PLACEHOLDER = []

def vox_path(nome):
    for suff in ('_R2', ''):
        p = '%s/%s%s.wav' % (VOX, nome, suff)
        if os.path.exists(p): return p
    return None
def stima(nome):
    return len(' '.join(C.VOCI[nome]).split()) / 2.45 + 0.4
def asr_voce(nome, p):
    j = '%s/%s.json' % (ASR, nome)
    if not os.path.exists(j):
        sh([sys.executable, '/home/user/Lezioni/kit/tools/trascrivi.py', p, '%s/%s' % (ASR, nome)])
    segs = json.load(open(j)); T = []
    for s in segs:
        for t, w in s['parole']: T.append((t, w))
    W = []; cur = None
    for t, w in T:
        if w.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur = [t, w.strip()]
        else: cur[1] += w
    if cur: W.append(cur)
    out = []
    for t, w in W:
        for n in sync.norm(w): out.append((t, n))
    return out
def tempi_battute(nome, battute, p, d):
    """inizio (s dall'inizio della voce) di ogni battuta"""
    if p is None:
        tot = sum(len(b) for b in battute); t = 0.0; r = []
        for b in battute: r.append(t); t += d * len(b) / tot
        return r, False
    W = asr_voce(nome, p); res = []; pos = 0
    for i, b in enumerate(battute):
        P = sync.norm(b)[:4]
        if i == 0: res.append(0.0); continue
        best = (0, None, pos)
        for j in range(pos, len(W)):
            seg = [w for t, w in W[j:j + 6]]
            m = sum(1 for x in P if x in seg[:len(P) + 2]) / max(1, len(P))
            if W[j][1] == P[0]: m += 0.25
            if m > best[0] + 1e-9: best = (m, W[j][0], j)
            if m >= 1.2: break
        if best[1] is not None and best[0] >= 0.75: res.append(best[1]); pos = best[2] + 1
        else: res.append(None)
    # riempi i buchi per interpolazione
    for i, t in enumerate(res):
        if t is None:
            a = max([x for x in res[:i] if x is not None] or [0.0]); bnext = [x for x in res[i + 1:] if x is not None]
            res[i] = a + 0.5 if not bnext else (a + bnext[0]) / 2
    return res, True
def voce_pronta(nome):
    """ritorna (wav_normalizzato, durata, placeholder)"""
    p = vox_path(nome)
    out = '%s/vn_%s.wav' % (M.B, nome)
    if p is None:
        d = stima(nome); PLACEHOLDER.append(nome)
        silenzio(out, d); return out, d, None
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(p):
        sh(['ffmpeg', '-y', '-v', 'error', '-i', p, '-af', 'highpass=f=60,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,afade=t=in:d=0.03', '-ac', '2', '-c:a', 'pcm_s16le', out])
    return out, wavdur(out), p

MAN = []   # manifest
def aggiungi(nome, kind, mp4, wav, d, **k):
    MAN.append(dict(nome=nome, kind=kind, mp4=mp4, wav=wav, dur=fq(d), **k))

def scena_kore(nome_scena, kind, voce, stati_fn, jobs, tail_extra=0.0, mix=(), bg='white', band=False, mapfinal=None, cam=None):
    """stati_fn(beat_index, n_beat) -> html della scheda; ritorna scena con una scheda per battuta"""
    battute = C.VOCI[voce]
    vw, vd, vp = voce_pronta(voce)
    bt, reale = tempi_battute(voce, battute, vp, vd)
    d = KORE_LEAD + vd + KORE_TAIL + tail_extra
    stati = []
    for i, t in enumerate(bt):
        h = stati_fn(i)
        p = '%s/%s_%02d_%s.png' % (PNG, nome_scena, i, gfx.key(h)); jobs.append((h, p)); stati.append((0.0 if i == 0 else KORE_LEAD + t, p))
    fine = None
    if mapfinal is not None:
        h = mapfinal; p = '%s/%s_fin_%s.png' % (PNG, nome_scena, gfx.key(h)); jobs.append((h, p)); stati.append((KORE_LEAD + vd + 0.5, p))
    wavp = '%s/%s.wav' % (SC, nome_scena)
    vox = rdwav(vw)[0]
    componi(wavp, fq(d), vox, KORE_LEAD, list(mix))
    return dict(nome=nome_scena, kind=kind, stati=stati, d=d, wav=wavp, bg=bg, band=band, cam=cam,
                cues=[(KORE_LEAD + t, battute[i]) for i, t in enumerate(bt)], reale=reale, voce=voce, vd=vd, ph=(vp is None))

def build():
    gfx_jobs = []; scenes = []
    assegna_pagine()
    # --- sigle
    for nome, src in (('SIGLA', '/home/user/w/sigla.mp4'), ('SIGLA_FIN', KIT + '/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')):
        v = '%s/%s.mp4' % (SC, nome); w = '%s/%s.wav' % (SC, nome)
        if not os.path.exists(v):
            d = dur(src)
            sh(['ffmpeg', '-y', '-v', 'error', '-i', src, '-an', '-vf', 'fps=30,scale=1920:1080,format=yuv420p', '-frames:v', str(round(d * 30)), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', v])
            audio_a_durata(src, w, round(d * 30) / 30)
        scenes.append(dict(nome=nome, kind='SIGLA' if nome == 'SIGLA' else 'F', mp4=v, wav=w, d=nfr(dur(v)) / 30, pre=True))
    # --- copertina + benvenuto (Kore) e D0 (docente)
    cover_html = gfx.copertina(C.TITOLO, C.ARGOMENTI, cam=False, pagina=pag('cover'))
    s = scena_kore('W1', 'W', 'W1_COPERTINA', lambda i: cover_html, gfx_jobs, mix=[('trans', 0.0, 1.0, 1.0)], band=False); scenes.append(s)
    cam_cover = gfx.copertina(C.TITOLO, C.ARGOMENTI, cam=True, pagina=pag('cover'))
    p = '%s/cov_cam_%s.png' % (PNG, gfx.key(cam_cover)); gfx_jobs.append((cam_cover, p))
    dd = nfr(dur(DOC + '/D0_cam.mp4')) / 30
    scenes.append(dict(nome='D0', kind='D', stati=[(0.0, p)], d=dd, wav=DOC + '/D0.wav', cam='D0', bg='white', docente=True, piece='D0'))
    # --- argomenti Kore
    arg_html = lambda i: gfx.argomenti_scheda(C.ARGOMENTI, pag('argomenti'), None if i in (0, len(C.VOCI['W2_ARGOMENTI']) - 1) else i - 1)
    s = scena_kore('W2', 'W', 'W2_ARGOMENTI', arg_html, gfx_jobs, mix=[('trans', 0.0, 1.0, 1.0)]); scenes.append(s)
    # --- argomenti
    APP = {1: ['A1_APPROF2', 'A1_APPROF'], 2: ['A2_APPROF'], 3: ['A3_APPROF', 'A3_APPROF2'], 4: ['A4_APPROF'], 5: ['A5_APPROF', 'A5_APPROF2']}
    SHOWN = {'A1_APPROF': [0, 1, 2, 3, 4, 4, 4], 'A1_APPROF2': [0, 0, 1, 2, 3, 6, 6], 'A2_APPROF': [0, 1, 2, 3, 4, 4], 'A3_APPROF': [0, 1, 2, 2, 3, 4, 4], 'A3_APPROF2': [0, 1, 2, 3, 4, 5],
             'A4_APPROF': [0, 1, 2, 3, 4, 5], 'A5_APPROF': [0, 1, 2, 3, 4], 'A5_APPROF2': [0, 1, 2, 2, 3, 4]}
    BANNER_AT = {'A2_APPROF': 5, 'A3_APPROF': 6}
    for k in range(1, 6):
        # titolo argomento
        h1 = gfx.blu('ARGOMENTO %d' % k, C.ARGOMENTI[k - 1], None, size=84 if len(C.ARGOMENTI[k - 1]) < 40 else 72)
        pth = '%s/T%d_%s.png' % (PNG, k, gfx.key(h1)); gfx_jobs.append((h1, pth))
        wv = '%s/T%d.wav' % (SC, k); componi(wv, 4.0, None, 0, [('trans', 0.0, 1.0, 0.9), ('titolo', 0.5, 1.0, 0)])
        scenes.append(dict(nome='T%d' % k, kind='T', stati=[(0.0, pth)], d=4.0, wav=wv, bg=BLU, band=True))
        # docente
        nome, stati, d, log = scena_docente(k, gfx_jobs, [])
        scenes.append(dict(nome='D%d' % k, kind='D', stati=stati, d=d, wav='%s/D%d.wav' % (DOC, k), cam='D%d' % k, bg='white', docente=True, piece='D%d' % k, log=log))
        # approfondimenti
        for v in APP[k]:
            tit, kick, tiles, banner = C.APPROF[v]
            sh_ = SHOWN[v]; bat = BANNER_AT.get(v)
            fn = (lambda tit, kick, tiles, banner, sh_, bat: (lambda i: gfx.approf(tit, kick, tiles, sh_[i], banner, banner_on=(bat is not None and i >= bat), cols=None)))(tit, kick, tiles, banner, sh_, bat)
            def fn2(i, tit=tit, kick=kick, tiles=tiles, banner=banner, sh_=sh_, bat=bat):
                n = sh_[i]
                return gfx.approf(tit, kick, tiles, n, banner if (bat is not None and i >= bat) else None, banner_on=(bat is not None and i >= bat), cols=None)
            # il banner compare solo quando tutte le tessere sono visibili: lo gestisce approf (shown>=n)
            def fn3(i, tit=tit, kick=kick, tiles=tiles, banner=banner, sh_=sh_, bat=bat):
                n = sh_[i]
                show_b = banner if (bat is not None and i >= bat) else None
                return gfx.approf(tit, kick, tiles, max(n, len(tiles)) if show_b else n, show_b, banner_on=bool(show_b))
            scenes.append(scena_kore(v, 'A', v, fn3, gfx_jobs, mix=[('trans', 0.0, 1.0, 1.0)]))
        # mappa
        if k in (1, 2, 3, 5):
            mk = {1: 1, 2: 2, 3: 3, 5: 4}[k]; m = C.MAPPE[mk]; ordine = m['ordine']
            def fm(i, m=m, ordine=ordine):
                n = min(i, len(ordine)); lit = ordine[n - 1] if n >= 1 else None
                return gfx.mappa(m['domanda'], m['nodi'], m['archi'], n, lit)
            fin = gfx.mappa(m['domanda'], m['nodi'], m['archi'], len(ordine), None)
            scenes.append(scena_kore('M%d' % mk, 'M', m['voce'], fm, gfx_jobs, mix=[('trans', 0.0, 1.0, 1.0)], mapfinal=fin, tail_extra=4.0 - KORE_TAIL + 0.0))
        # pillola
        tit, righe = C.PILLOLE[k]
        fp = lambda i, tit=tit, righe=righe: gfx.pillola('RIPASSO', tit, righe, i - 1 if i >= 1 else None, pag(('pillola', k)))
        # una battuta per riga: la prima battuta della voce è già la prima riga -> luce = i
        fp = lambda i, tit=tit, righe=righe, k=k: gfx.pillola('RIPASSO', tit, righe, i, pag(('pillola', k)))
        scenes.append(scena_kore('P%d' % k, 'P', 'P%d' % k, fp, gfx_jobs, mix=[('repaso', 0.0, 1.0, 0)], bg=BLU, band=True))
        # quiz
        hq = gfx.blu('QUIZ', 'Quiz · ' + C.QUIZ[k][0], '5 domande · per continuare serve almeno l’80%', size=72)
        pq = '%s/Q%d_%s.png' % (PNG, k, gfx.key(hq)); gfx_jobs.append((hq, pq))
        wq = '%s/Q%d.wav' % (SC, k); componi(wq, 4.0, None, 0, [('quiz', 0.5, 1.0, 0)])
        scenes.append(dict(nome='Q%d' % k, kind='Q', stati=[(0.0, pq)], d=4.0, wav=wq, bg=BLU, band=True))
    # --- fine
    def fg(i):
        i = max(i, 1); p = (i - 1) // 5
        return gfx.glossario(C.GLOSSARIO[p * 5:min(i, (p + 1) * 5)], pag(('glossario', p)))
    scenes.append(scena_kore('G', 'G', 'G1_GLOSSARIO', fg, gfx_jobs, mix=[('trans', 0.0, 1.0, 1.0)]))
    fr = lambda i: gfx.riepilogo('Che cosa abbiamo visto', C.RIEPILOGO, (i - 1) if i >= 1 else None, pag('ripasso'))
    scenes.append(scena_kore('R', 'R', 'R1_RIPASSO', fr, gfx_jobs, mix=[('repaso', 0.0, 1.0, 0)], bg=BLU, band=True))
    hv = gfx.blu('VERIFICA FINALE', 'Verifica finale', '10 domande · per continuare serve almeno l’80%', size=84)
    pv = '%s/V_%s.png' % (PNG, gfx.key(hv)); gfx_jobs.append((hv, pv))
    wv = '%s/V.wav' % SC; componi(wv, 4.0, None, 0, [('quiz', 0.5, 1.0, 0)])
    scenes.append(dict(nome='V', kind='V', stati=[(0.0, pv)], d=4.0, wav=wv, bg=BLU, band=True))
    scenes.append([s for s in scenes if s['nome'] == 'SIGLA_FIN'][0]); scenes.pop(scenes.index([s for s in scenes if s['nome'] == 'SIGLA_FIN'][0]))
    # SIGLA_FIN va dopo la verifica: spostala in coda
    sf = [s for s in scenes if s['nome'] == 'SIGLA_FIN']
    # --- compiti
    hc = gfx.blu('COMPITI', 'Compiti', 'a cura del docente', size=96)
    pc = '%s/CI_%s.png' % (PNG, gfx.key(hc)); gfx_jobs.append((hc, pc))
    wc = '%s/CI.wav' % SC; componi(wc, 3.5, None, 0, [('trans', 0.0, 1.0, 0.9), ('titolo', 0.4, 1.0, 0)])
    scenes.append(dict(nome='CI', kind='CI', stati=[(0.0, pc)], d=3.5, wav=wc, bg=BLU, band=True))
    fcmp = lambda i: gfx.compiti(C.COMPITI, (i - 1) if 1 <= i <= len(C.COMPITI) else None, pag('compiti'))
    scenes.append(scena_kore('C', 'C', 'COMPITI', fcmp, gfx_jobs))
    # sigla finale subito dopo la verifica, prima dei compiti
    sfin = [s for s in scenes if s['nome'] == 'SIGLA_FIN']
    scenes = [s for s in scenes if s['nome'] != 'SIGLA_FIN']
    iv = [i for i, s in enumerate(scenes) if s['nome'] == 'V'][0]
    scenes[iv + 1:iv + 1] = sfin
    ov = gfx.render_all(gfx_jobs)
    return scenes, ov

if __name__ == '__main__':
    scenes, ov = build()
    print('overflow:', ov)
    t = 0.0; man = []
    for s in scenes:
        if not s.get('pre'):
            mp4, wav = scena(s['nome'], s['stati'], s['d'], s['wav'], cam=s.get('cam'), band=s.get('band', False), bg=s.get('bg', 'white'))
            s['mp4'] = mp4
        s['t0'] = t; s['d'] = nfr(dur(s['mp4'])) / 30; t += s['d']
        man.append({k: v for k, v in s.items() if k in ('nome', 'kind', 'mp4', 'wav', 'd', 't0', 'cues', 'piece', 'ph', 'reale', 'voce', 'log')})
        print('%-8s %6.1f  %s' % (s['nome'], s['t0'], '(segnaposto)' if s.get('ph') else ''), flush=True)
    json.dump(man, open(B + '/manifest.json', 'w'), indent=1)
    json.dump(sorted(set(PLACEHOLDER)), open(B + '/placeholder.json', 'w'))
    print('TOTALE %.1f s = %.1f min' % (t, t / 60), 'segnaposto:', len(set(PLACEHOLDER)))
