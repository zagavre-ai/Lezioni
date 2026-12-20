# -*- coding: utf-8 -*-
# Assemblaggio finale: audio a -16 LUFS, un'unica codifica 1080p, sottotitoli, timeline.
import os, sys, json, re, subprocess, wave
import numpy as np
import contenuto as C, sync
from util import *
import montaggio as M
B = M.B; DOC = M.DOC
NOME0 = 'Scienze_umane_Lez11_Parte1_1080p'
OUT = B + '/consegna'; os.makedirs(OUT, exist_ok=True)
def misura(w):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', w, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return json.loads(r[r.rfind('{'):r.rfind('}') + 1])
def normalizza(src, dst):
    j = misura(src)
    af = 'loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,aresample=48000' % (j['input_i'], j['input_tp'], j['input_lra'], j['input_thresh'], j['target_offset'])
    sh(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', af, '-ac', '2', '-c:a', 'pcm_s16le', dst])
    return float(j['input_i'])

CORR = [(r'\bPersons?\b', 'Parsons'), (r'\bPerssons\b', 'Parsons'), (r'\b[Aa]gile\b', 'AGIL'), (r'\bAgile\b', 'AGIL'), (r'\bAltocet\b', 'Althusser'), (r'\bUrkheimer\b', 'Horkheimer'), (r'\bFroom\b', 'Fromm'), (r'\bHeinrich Fromm\b', 'Erich Fromm'),
        (r'\bSchultz\b', 'Schütz'), (r'\bSchutz\b', 'Schütz'), (r'\bKerafinka\b', 'Garfinkel'), (r'\bErwing\b', 'Erving'), (r'\bRisman\b', 'Riesman'), (r'\bMerto\b', 'Merton'), (r'\bMarcuset\b', 'Marcuse'),
        (r'\bBlohmer\b', 'Blumer'), (r'\bMorell\b', 'Merrell'), (r'\bMarrell\b', 'Merrell'), (r'\bLind\b', 'Lynd'), (r'\bEmil\b', 'Émile'), (r'\bEmile\b', 'Émile'), (r'\bDurkheim\b', 'Durkheim'), (r'\bCotinuiamo\b', 'Continuiamo'),
        (r'\bMoonsi\b', 'Muncie'), (r'\bamunse\b', 'Muncie'), (r'\bReineke\b', 'Reinecke'), (r'\bSabin Trept\b', 'Sabine Trepte'), (r'\bUrkheimer\b', 'Horkheimer'), (r'\bGire\b', 'agire'), (r'\bIn Europeano\b', 'In Europa'), ('А', 'A')]
def pulisci(t):
    for a, b in CORR: t = re.sub(a, b, t)
    return t.strip()
def righe(txt, maxc=42):
    w = txt.split(); L = []; cur = ''
    for x in w:
        if len(cur) + len(x) + 1 > maxc and cur: L.append(cur); cur = x
        else: cur = (cur + ' ' + x).strip()
    if cur: L.append(cur)
    return L
def vtt_t(t):
    h, r = divmod(t, 3600); m, r = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, m, r)
def cues_docente(man):
    segs = json.load(open('/home/user/w/trasc.json')); out = []
    for s in man:
        if s['kind'] != 'D': continue
        mp = json.load(open('%s/%s_map.json' % (DOC, s['piece']))); T = json.load(open(DOC + '/tagli.json'))[s['piece']]
        for g in segs:
            if g['inizio'] < T['s'] - 0.05 or g['fine'] > T['e'] + 0.4: continue
            txt = pulisci(g['testo'])
            if len(re.sub(r'[^A-Za-zÀ-ú]', '', txt)) < 3: continue
            a = s['t0'] + M.src2piece(mp, g['inizio']); b = s['t0'] + M.src2piece(mp, g['fine'])
            b = max(b, a + 1.0)
            # spezza in blocchi da 2 righe
            R = righe(txt); blocchi = [R[i:i + 2] for i in range(0, len(R), 2)]
            for i, bl in enumerate(blocchi):
                ta = a + (b - a) * i / len(blocchi); tb = a + (b - a) * (i + 1) / len(blocchi)
                out.append((ta, tb, '\n'.join(bl)))
    return out
def cues_kore(man):
    out = []
    for s in man:
        if not s.get('cues'): continue
        c = s['cues']
        for i, (t, txt) in enumerate(c):
            tb = c[i + 1][0] if i + 1 < len(c) else s['d'] - 0.4
            R = righe(txt); 
            for j in range(0, len(R), 2):
                n = (len(R) + 1) // 2; k = j // 2
                out.append((s['t0'] + t + (tb - t) * k / n, s['t0'] + t + (tb - t) * (k + 1) / n - 0.05, '\n'.join(R[j:j + 2])))
    return out
def scrivi_vtt(cues, path):
    cues = sorted(cues); prev = 0
    with open(path, 'w') as f:
        f.write('WEBVTT\n\n')
        for a, b, t in cues:
            a = max(a, prev); b = max(b, a + 0.6); prev = b
            f.write('%s --> %s\n%s\n\n' % (vtt_t(a), vtt_t(b), t))
if __name__ == '__main__':
    man = json.load(open(B + '/manifest.json'))
    LIM = int(os.environ.get('LIMIT', '0'))
    NOME = NOME0 + ('_prova' if LIM else '')
    if LIM: man = man[:LIM]
    # audio: docente normalizzato a parte
    wl = []
    for s in man:
        w = s['wav']
        if s['kind'] == 'D':
            n = '%s/%s_n.wav' % (DOC, s['piece'])
            if not os.path.exists(n) or os.path.getmtime(n) < os.path.getmtime(w): print(s['piece'], 'LUFS prima %.1f' % normalizza(w, n))
            w = n
        wl.append(w)
    open(B + '/aud.txt', 'w').write(''.join("file '%s'\n" % w for w in wl))
    open(B + '/vid.txt', 'w').write(''.join("file '%s'\n" % s['mp4'] for s in man))
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', B + '/aud.txt', '-c:a', 'pcm_s16le', B + '/full.wav'])
    ln = normalizza(B + '/full.wav', B + '/norm.wav'); print('audio intero prima: %.1f LUFS' % ln)
    tot = sum(s['d'] for s in man); print('durata attesa %.2f s' % tot, 'audio %.2f' % wavdur(B + '/norm.wav'))
    final = '%s/%s.mp4' % (OUT, NOME)
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', B + '/vid.txt', '-i', B + '/norm.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '16M', '-bufsize', '32M',
        '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', final])
    print('codificato', round(os.path.getsize(final) / 2 ** 20), 'MB', dur(final))
    scrivi_vtt(cues_docente(man) + cues_kore(man), '%s/%s.vtt' % (OUT, NOME))
    tl = [[s['nome'], round(s['t0'], 3), round(s['d'], 3)] for s in man]
    json.dump(tl, open(OUT + '/timeline_Parte1.json', 'w'))
