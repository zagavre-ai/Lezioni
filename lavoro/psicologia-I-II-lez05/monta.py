# -*- coding: utf-8 -*-
# Montaggio della lezione: pezzi (still + webcam/voci) codificati con gli stessi parametri finali e concatenati senza ricodifica.
import os, sys, json, subprocess, hashlib, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import dati, grafica as g, mappe as M, scene as SC, voci
from grafica import font

SRC = '/home/user/w/lez5.mp4'; LAV = voci.LAV; SUONI = '/home/user/Lezioni/kit/suoni/'
SIGLA = '/home/user/w/sigla.mp4'; SIGLA_FIN = '/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
for d in ('png', 'pezzi', 'tmp'): os.makedirs(f'{LAV}/{d}', exist_ok=True)
FPS = 30
def sh(c, **k): return subprocess.run(c, capture_output=True, text=True, **k)
q30 = lambda t: round(t * FPS) / FPS

# ------------------------------------------------------------------ audio sorgente: livello di ogni istante
def rms_sorgente():
    p = f'{LAV}/rms.npy'
    if os.path.exists(p): return np.load(p)
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-vn', '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
    n = len(x) // 80; db = 20 * np.log10(np.sqrt((x[:n * 80].reshape(n, 80) ** 2).mean(1)) + 1e-7)  # 10 ms
    np.save(p, db); return db
def bordo(S):
    """Pausa più lunga nei 2 s prima dell'inizio S di una frase: (fine parlato prima, inizio parlato dopo)."""
    x = rms_sorgente(); pad = np.pad(x, 4, mode='edge'); db = np.median(np.stack([pad[i:i + len(x)] for i in range(9)]), axis=0); thr = np.percentile(db, 12) + 7
    lo = int((S - 2.0) * 100); hi = int((S + 0.25) * 100); best = (0, lo, lo); k = lo
    while k < hi:
        if db[k] < thr:
            j = k
            while j < hi and db[j] < thr: j += 1
            if j - k > best[0]: best = (j - k, k, j)
            k = j
        else: k += 1
    return best[1] / 100, best[2] / 100
def cut_fine(S):
    E, Sx = bordo(S); gap = Sx - E
    return E + min(0.5, 0.6 * gap)
def cut_ini(S):
    E, Sx = bordo(S); gap = Sx - E
    return Sx - min(0.45, 0.5 * gap)

# ------------------------------------------------------------------ pezzi
class P:
    def __init__(s, nome, dur, frames, audio=None, prof=None, trans_ini=True, trans_fine=False, fade=True, tipo=''):
        s.nome, s.dur, s.frames, s.audio, s.prof, s.ti, s.tf, s.fade, s.tipo = nome, q30(dur), frames, audio or [], prof, trans_ini, trans_fine, fade, tipo

PNG = {}
def salva(im, chiave):
    h = hashlib.md5(chiave.encode()).hexdigest()[:16]; p = f'{LAV}/png/{h}.png'
    if not os.path.exists(p): im.save(p, compress_level=1)
    return p

def anim(fn, dur, step=0.5, nome=''):
    """frames campionati ogni `step` s (sfondo che si muove lentamente)."""
    out = []; t = 0
    while t < dur - 1e-6:
        dt = min(step, dur - t); im = fn(t); out.append((salva(im, f'{nome}|{round(t, 2)}'), dt)); t += dt
    return out

def render(p, rifai=False):
    out = f'{LAV}/pezzi/{p.nome}.mp4'
    if os.path.exists(out) and not rifai: return out
    N = round(p.dur * FPS); dur = N / FPS
    lst = f'{LAV}/tmp/{p.nome}.txt'
    with open(lst, 'w') as f:
        tot = 0
        for i, (png, d) in enumerate(p.frames):
            f.write(f"file '{png}'\nduration {d:.5f}\n"); tot += d
        f.write(f"file '{p.frames[-1][0]}'\n")
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst]
    fil = []
    nin = 1
    fade = f',fade=t=in:st=0:d=0.35,fade=t=out:st={dur - 0.35:.3f}:d=0.35' if p.fade else ''
    if p.prof:
        a, b = p.prof
        cmd += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', SRC, '-loop', '1', '-framerate', '30', '-i', f'{LAV}/maschera.png']
        fil.append("[1:v]crop=185:139:873:343,scale=412:309:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.04:saturation=1.06:brightness=0.01,format=rgba[c]")
        fil.append("[2:v]format=gray[m]"); fil.append("[c][m]alphamerge[cm]")
        fil.append(f"[0:v]fps=30,format=rgba[bg]"); fil.append("[bg][cm]overlay=1428:148:shortest=0,format=yuv420p" + fade + "[v]")
        nin = 3
        gain = prof_gain()
        fil.append(f"[1:a]highpass=f=75,afftdn=nr=7:nf=-32,volume={gain:.2f}dB,alimiter=limit=0.78:level=disabled,afade=t=in:d=0.03,afade=t=out:st={dur - 0.04:.3f}:d=0.035,atrim=0:{dur:.3f}[a]")
    else:
        fil.append(f"[0:v]fps=30,format=yuv420p{fade}[v]")
        ai = []
        sorg = list(p.audio)
        if p.ti and not p.prof: sorg.append((SUONI + 'trans.wav', 0.0, 0.8))
        if p.tf: sorg.append((SUONI + 'trans.wav', max(0, dur - 2.0), 0.8))
        for w, t, vol in sorg:
            cmd += ['-i', w]; ai.append((nin, t, vol)); nin += 1
        if ai:
            parts = []
            for k, (i, t, vol) in enumerate(ai):
                parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,volume={vol},adelay={int(t * 1000)}:all=1[x{k}]")
            fil += parts
            fil.append(''.join(f'[x{k}]' for k in range(len(ai))) + f"amix=inputs={len(ai)}:normalize=0:duration=longest,apad,atrim=0:{dur:.3f},afade=t=out:st={dur - 0.04:.3f}:d=0.035[a]")
        else:
            fil.append(f"anullsrc=r=48000:cl=mono,atrim=0:{dur:.3f}[a]")
    cmd += ['-filter_complex', ';'.join(fil), '-map', '[v]', '-map', '[a]', '-frames:v', str(N), '-t', f'{dur:.4f}',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', out]
    r = sh(cmd)
    if r.returncode: print('ERRORE', p.nome, r.stderr[-800:]); raise SystemExit(1)
    return out

_gain = None
def prof_gain():
    global _gain
    if _gain is None:
        r = sh(['ffmpeg', '-v', 'info', '-i', SRC, '-vn', '-af', 'highpass=f=75,afftdn=nr=7:nf=-32,ebur128', '-f', 'null', '-'])
        import re
        I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]); _gain = -16.0 - I
    return _gain

def maschera():
    p = f'{LAV}/maschera.png'
    if not os.path.exists(p):
        m = Image.new('L', (412, 309), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 411, 308), 14, fill=255); m.save(p)
maschera()

# ------------------------------------------------------------------ slide del prof
SL = {}
def S_(i, sez, tit, cards): SL[i] = dict(id=i, sez=sez, tit=tit, cards=cards)
S_('car', '01 · Il pensiero', 'Le caratteristiche del pensiero', [
  ('Attività cognitiva di livello più elevato', 'si manifesta attraverso la formazione di concetti, il ragionamento e la soluzione di problemi.'),
  ("Strumento dell'intelligenza", "si distingue da quella animale per la sua duttilità e l'elevata capacità di astrazione."),
  ('Attività incessante', 'le ricerche neurofisiologiche mostrano che il cervello rimane attivo anche nei momenti di riposo o di ozio mentale.'),
  ('Grammatica di base', 'il pensiero cambia continuamente contenuti, ma segue regole fisse basate su concetti e ragionamenti.')])
S_('conc', '01 · Il pensiero', 'I concetti', [
  ('Definizione', 'rappresentazione mentale che si riferisce a un insieme o a una classe di oggetti (es. «cane», «albero»).'),
  ('Estensione', "indica l'ampiezza del concetto, ovvero il numero di elementi che vi rientrano."),
  ('Intensione', 'indica il grado di precisione del concetto, ossia le caratteristiche specifiche dei suoi elementi.'),
  ('Ordine gerarchico', 'i concetti sono organizzati dal più generico (massima estensione) al più specifico (massima intensione).')])
S_('rag', '01 · Il pensiero', 'I ragionamenti', [
  ('Definizione', 'operazione mentale che, partendo da determinate premesse, porta a una conclusione attraverso passaggi logici.'),
  ('Ragionamento induttivo', "procede dal particolare al generale; formula conclusioni provvisorie e probabilistiche basate sull'esperienza."),
  ('Ragionamento deduttivo', 'procede dal generale al particolare. Se le premesse sono vere e i passaggi logici corretti, la conclusione è necessariamente vera.')])
S_('pro', '02 · Problem solving e creatività', 'Il problem solving', [
  ('Definizione', 'capacità di trovare la strada corretta per superare un ostacolo o risolvere un quesito.'),
  ('Pensiero produttivo', 'studiato dalla Gestalt, consiste in una ristrutturazione del campo percettivo (intuizione o insight) per trovare soluzioni creative e nuove.'),
  ('Pensiero riproduttivo', "consiste nell'applicazione meccanica di schemi d'azione già appresi in passato.")])
S_('cre', '02 · Problem solving e creatività', 'Creatività e pensiero divergente', [
  ('Creatività', "non è una facoltà d'élite, ma una forma di pensiero presente in chiunque venga adeguatamente stimolato."),
  ('Pensiero divergente (Guilford)', 'va oltre le soluzioni tradizionali, esercitando fluidità, flessibilità e originalità di idee.'),
  ('Pensiero convergente', 'logico, lineare e rigido; storicamente è quello più premiato e stimolato dai programmi scolastici tradizionali.')])
S_('cri', '02 · Problem solving e creatività', 'Il pensiero critico', [
  ('Definizione', 'attitudine ad analizzare in modo riflessivo e oggettivo le informazioni per decidere cosa credere o come agire.'),
  ('Chi pensa criticamente', 'fonda le proprie affermazioni su prove affidabili e logiche.'),
  ('Chi pensa criticamente', 'ascolta le opinioni altrui senza assumere posizioni parziali o egocentriche.'),
  ('Chi pensa criticamente', 'dimostra empatia e rispetto nei confronti dei propri interlocutori.')])
S_('tes', '03 · I test di intelligenza', 'I test di intelligenza e il calcolo del quoziente intellettivo', [
  ('Le origini (1904)', 'Alfred Binet crea in Francia i primi test per individuare gli alunni con ritardo mentale e supportarli.'),
  ('Età mentale e cronologica', "Binet confronta l'età anagrafica con il livello di abilità cognitive reali del bambino."),
  ('Il quoziente intellettivo (Q.I.) di Terman', 'introdotto per estendere i test agli adulti, si calcola con la formula Q.I. = (età mentale ÷ età cronologica) × 100. Il valore medio di riferimento è 100.')])
S_('eva', '03 · I test di intelligenza', 'Evoluzione e limiti dei test', [
  ('La Scala Wechsler (1939)', 'supera i test precedenti misurando quattro abilità distinte (comprensione verbale, ragionamento visuo-percettivo, memoria di lavoro, velocità di elaborazione).'),
  ('I rischi di abuso', 'spesso i test sono stati usati in modo discriminatorio o come rigido strumento di selezione meritocratica.'),
  ('Uso clinico ed educativo', "oggi in Italia vengono impiegati per diagnosticare disturbi specifici dell'apprendimento (DSA) e strutturare Piani Educativi Personalizzati.")])
S_('gen', '04 · Le intelligenze', 'Intelligenze e differenze di genere', [
  ('Nessuna differenza biologica', 'la ricerca scientifica dimostra che le minime differenze di dimensione cerebrale non incidono sulle capacità intellettuali.'),
  ('Plasticità cerebrale', "il cervello si modifica costantemente con l'esperienza, l'educazione e gli stimoli ricevuti."),
  ('Fattori socio-culturali', 'il minor numero di donne nelle facoltà STEM (scienze, tecnologia, ingegneria e matematica) o nei ruoli di vertice è legato alla persistenza di stereotipi di genere interiorizzati.')])
S_('teo', '04 · Le intelligenze', 'Le teorie di Thurstone, Gardner e Sternberg', [
  ('Thurstone (teoria multifattoriale)', "rifiuta l'idea di un'intelligenza unica, individuando 7 fattori e abilità mentali primarie indipendenti."),
  ('Gardner (intelligenze multiple)', 'mappa 9 tipologie distinte di intelligenza (linguistica, logico-matematica, spaziale, corporea, musicale, interpersonale, intrapersonale, naturalistica, spirituale).'),
  ('Sternberg (teoria tripolare)', 'individua tre macro-categorie di intelligenza: critico-analitica, creativo-sintetica e pratico-contestuale.')])
S_('gol', '04 · Le intelligenze', 'Goleman: intelligenza emotiva e sociale', [
  ('Intelligenza emotiva', 'capacità di monitorare, comprendere e gestire le proprie emozioni, oltre a saperle utilizzare per raggiungere i propri obiettivi.'),
  ('Alfabetizzazione emotiva', "pilastro educativo fondamentale per il benessere personale e sociale dell'individuo."),
  ('Intelligenza sociale', 'divisa in consapevolezza sociale (empatia verso gli altri) e abilità sociale (capacità di interazione costruttiva).')])
S_('life', '04 · Le intelligenze', 'Le life skills (OMS, 1992)', [
  ("Definizione dell'OMS (Organizzazione Mondiale della Sanità)", 'competenze necessarie per mettersi in relazione efficace con gli altri e affrontare le sfide quotidiane.'),
  ('Area emotiva', 'consapevolezza di sé, gestione delle emozioni e dello stress.'),
  ('Area relazionale', 'empatia, comunicazione efficace, relazioni efficaci.'),
  ('Area cognitiva', 'risolvere problemi, prendere decisioni, pensiero critico, pensiero creativo.'),
  ('Sviluppo scolastico', 'si coltivano preferibilmente tramite didattica attiva, lavori di gruppo e giochi di ruolo.')])
SL['life']['sez2'] = 'Le 10 competenze fondamentali sono divise in 3 macro-aree'

def gruppi(sid):
    """partizione greedy delle card in schermate da massimo 3 e che stanno nello spazio."""
    s = SL[sid]
    if 'gr' in s: return s['gr']
    h = g.altezza_cards(dati, s['cards']); gr = []; cur = []; tot = 0
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    y0 = 205 + 78 * min(2, len(g.wrap(d, s['tit'], font('bri', 66), 1260))) + 50
    avail = 960 - y0 - 10
    for i, hh in enumerate(h):
        if cur and (len(cur) >= 3 or tot + hh + 18 > avail): gr.append(cur); cur = []; tot = 0
        cur.append(i); tot += hh + 18
    if cur: gr.append(cur)
    s['gr'] = gr; s['avail'] = avail; s['h'] = h; return gr

PAGINE = {}
def pagina(sid, gi):
    k = (sid, gi)
    if k not in PAGINE: PAGINE[k] = len(PAGINE) + 3
    return PAGINE[k]

def init_pagine():
    for sid in ['car', 'conc', 'rag', 'pro', 'cre', 'cri', 'tes', 'eva', 'gen', 'teo', 'gol', 'life']:
        for gi in range(len(gruppi(sid))): pagina(sid, gi)

def schermata(sid, gi):
    s = SL[sid]; gr = gruppi(sid); idx = list(gr[gi]); h = s['h']
    while len(idx) < 3 and idx[0] > 0 and sum(h[i] + 18 for i in idx) + h[idx[0] - 1] + 18 <= s['avail']: idx.insert(0, idx[0] - 1)
    return idx

def slide_png(sid, att):
    s = SL[sid]; gr = gruppi(sid)
    gi = 0 if att is None else next(i for i, gg in enumerate(gr) if att in gg)
    idx = schermata(sid, gi); cs = [s['cards'][i] for i in idx]; pos = None if att is None else idx.index(att)
    im = g.slide_cards(dati, s['sez'], s['tit'], pagina(sid, gi), cs, pos)
    return salva(im, f'slide2|{sid}|{gi}|{pos}')

init_pagine()
# eventi sorgente: (t_sorgente, slide, card attiva | None)
EV = [(0.0, 'car', None), (57.0, 'car', None), (61.0, 'car', 0), (80.0, 'car', 1), (106.0, 'car', 2), (159.0, 'car', 3),
      (172.0, 'conc', None), (174.0, 'conc', 0), (214.0, 'conc', 1), (221.0, 'conc', 2), (280.0, 'conc', None), (296.0, 'rag', 0), (306.0, 'conc', 3), (317.0, 'rag', 0), (332.0, 'rag', 1), (382.0, 'rag', 2),
      (438.0, 'pro', None), (440.0, 'pro', 0), (455.0, 'pro', 1), (482.0, 'pro', 2),
      (576.0, 'cre', None), (601.0, 'cre', 0), (610.0, 'cre', 1), (618.0, 'cre', 2),
      (681.0, 'cri', None), (685.0, 'cri', 0), (730.0, 'cri', 1), (747.0, 'cri', 2), (768.0, 'cri', 3),
      (775.0, 'tes', None), (834.0, 'tes', 0), (860.0, 'tes', 1), (902.0, 'tes', 2),
      (931.0, 'eva', 0), (959.0, 'eva', 1), (1083.0, 'eva', 2),
      (1127.0, 'tes', 0), (1135.0, 'tes', 1), (1223.0, 'tes', 2), (1280.0, 'eva', 0), (1300.0, 'eva', 2),
      (1310.0, 'gen', None), (1311.0, 'gen', None), (1324.0, 'gen', 0), (1373.0, 'gen', 1), (1385.0, 'gen', 2),
      (1471.0, 'teo', 0), (1486.0, 'teo', 1), (1633.0, 'teo', 2),
      (1658.0, 'gol', None), (1670.0, 'gol', 0), (1724.0, 'gol', 2),
      (1744.0, 'life', None), (1749.0, 'life', 0), (1768.0, 'life', 1), (1774.0, 'life', 2), (1778.0, 'life', 3), (1784.0, 'life', 4),
      (1875.0, 'gol', None)]

def stati_prof(a, b):
    """lista (png, durata) per l'intervallo sorgente [a,b]."""
    ev = [e for e in EV]; cur = None; out = []
    pts = [(t, s, k) for t, s, k in ev]
    # stato all'inizio
    prev = None
    for t, s, k in pts:
        if t <= a: prev = (s, k)
    ts = [(a, prev)] + [(t, (s, k)) for t, s, k in pts if a < t < b] + [(b, None)]
    for (t0, st), (t1, _) in zip(ts[:-1], ts[1:]):
        if st is None: continue
        d = t1 - t0
        if d > 0.01: out.append((slide_png(*st), d))
    return out

def prof_piece(nome, a, b, tf=False):
    a = q30(a); b = q30(b)
    return P(nome, b - a, stati_prof(a, b), prof=(a, b), trans_ini=False, tipo='prof')

# ------------------------------------------------------------------ costruzione lezione
def A_voce(nome, scene_spec, etichetta):
    v = voci.info(nome); fr = v['starts']; dur = v['dur'] + 1.2
    t_ini = fr + [dur]
    frames = []
    for k, (tit, tipo, items, cap) in enumerate(scene_spec):
        t0 = t_ini[k]; t1 = t_ini[k + 1] if k + 1 < len(scene_spec) else dur
        if k == 0: t0 = 0
        n = SC.nitems(tipo, items); span = max(t1 - t0, 0.5)
        # una voce alla volta nel corso della frase
        for j in range(1, n + 1):
            ta = t0 + span * (j - 1) / n if n > 1 else t0
            tb = t0 + span * j / n if n > 1 else t1
            im = SC.scena(tipo, tit, items, cap, j, k, etichetta)
            frames.append((salva(im, f'app|{nome}|{k}|{j}'), tb - ta))
    return P(f'{nome}', dur, frames, audio=[(v['path'], 0.15, 1.0)], tipo='voce')

def mappa_pezzo(nome, mid):
    m = M.configura(mid); v = voci.info(mid); fr = v['starts']; dur_v = v['dur']
    # istante di ogni passo
    frasi = dati.V[mid]
    ev = []
    for (k, sub, nodi, archi, etich) in m['passi']:
        f = frasi[k]; t0 = fr[k]; t1 = fr[k + 1] if k + 1 < len(fr) else dur_v
        pos = f.find(sub) if sub else 0
        if pos < 0: pos = 0
        t = t0 + (t1 - t0) * (pos / max(1, len(f))) * 0.95
        ev.append((t + 0.1, nodi, archi, etich))
    # titolo = frase 0: il titolo della mappa compare subito
    ev.sort(key=lambda e: e[0])
    t_fin = max(dur_v, ev[-1][0] + 1.0) + 0.6
    TOT = q30(t_fin + 4.0)
    vis_n, vis_e, vis_l = set(), set(), set(); frames = []; t = 0.0
    # stato 0: solo titolo
    stati = [(0.0, set(), set(), set(), set())]
    lit = set()
    for i, (te, nodi, archi, etich) in enumerate(ev):
        vis_n |= set(nodi); vis_e |= set(archi); vis_l |= set(etich)
        tend = ev[i + 1][0] if i + 1 < len(ev) else t_fin
        stati.append((te, set(vis_n), set(vis_e), set(vis_l), set(nodi), tend))
    # frames
    out = []
    im0 = M.disegna(m, set(), set(), set(), set()); t_first = ev[0][0]
    out.append((salva(im0, f'map|{mid}|0'), t_first))
    for s in stati[1:]:
        te, vn, ve, vl, lt, tend = s
        im = M.disegna(m, vn, ve, vl, lt); out.append((salva(im, f'map|{mid}|{te:.2f}'), tend - te))
    imf = M.disegna(m, {n['id'] for n in m['nodi']}, set(range(len(m['archi']))), set(range(len(m['etich']))), set())
    out.append((salva(imf, f'map|{mid}|fin'), TOT - t_fin))
    return P(nome, TOT, out, audio=[(v['path'], 0.0, 1.0), (SUONI + 'trans.wav', t_fin + 0.1, 1.0), (SUONI + 'trans.wav', t_fin + 1.9, 1.0)], tipo='mappa')

def pillola(nome, tit, sotto, R, jingle='repaso.wav'):
    v = voci.info(R); fr = v['starts']; dur = v['dur'] + 0.8; righe = dati.V[R]
    def att(t):
        a = 0
        for i, s in enumerate(fr):
            if t >= s + 0.15: a = i
        return a
    def f(t): return g.scheda(dati, t, 'Pillola di ripasso', tit, sotto, righe, att(t), ft=96, y0=170)
    frames = anim(f, dur, 0.5, f'pill|{R}')
    return P(nome, dur, frames, audio=[(SUONI + jingle, 0.2, 0.9), (v['path'], 3.2, 1.0)], tipo='pillola') if False else \
        P(nome, dur + 3.2, [(frames[0][0], 3.2)] + frames, audio=[(SUONI + jingle, 0.2, 0.9), (v['path'], 3.2, 1.0)], tipo='pillola')

def titolo_arg(n):
    a = dati.ARGOMENTI[n - 1]
    f = lambda t: g.scheda(dati, t, f'Argomento {n}', a['titolo'], ft=104, y0=330)
    fr = anim(f, 4.0, 0.5, f'tit{n}')
    return P(f'T{n}_titolo', 4.0, fr, audio=[(SUONI + 'titolo.wav', 0.3, 0.9)], tipo='titolo')

def quiz_card(n, tit):
    f = lambda t: g.scheda(dati, t, 'Pausa del video · Quiz', f'Quiz {n}', tit, ft=110, y0=300, nota='5 domande · rispondi, premi Controlla, poi Continua · serve almeno l\'80%', play=True)
    fr = anim(f, 4.6, 0.5, f'quiz{n}')
    return P(f'Q{n}_quiz', 4.6, fr, audio=[(SUONI + 'quiz.wav', 0.45, 0.9), (SUONI + 'trans.wav', 2.5, 0.9)], tipo='quiz')

def glossario_pezzo():
    v = voci.info('GLOSSARIO'); fr = v['starts']; dur = v['dur'] + 0.8; T = dati.GLOSSARIO
    def att(t):
        a = -1
        for i, s in enumerate(fr[1:]):
            if t >= s + 0.1: a = i
        return a
    def f(t):
        a = att(t); pg = max(a, 0) // 4; vis = T[pg * 4: pg * 4 + 4]
        righe = [f'{x}: {y}' for x, y in vis]
        return g.scheda(dati, t, 'Glossario', 'Le parole della lezione', None, righe, (a - pg * 4) if a >= 0 else None, ft=90, y0=170, fr=36)
    return P('GLOSSARIO', dur, anim(f, dur, 0.5, 'glos'), audio=[(SUONI + 'repaso.wav', 0.2, 0.9), (v['path'], 0.9, 1.0)], tipo='glossario')

def riepilogo_pezzo():
    v = voci.info('RIEPILOGO'); fr = v['starts']; dur = v['dur'] + 0.8
    righe = [f"{a['n']}. {a['titolo']}" for a in dati.ARGOMENTI]
    sub = ['Il pensiero è l\'attività cognitiva di livello più elevato: concetti e ragionamenti.', 'Produttivo o riproduttivo, divergente o convergente, critico.',
           'Binet, Terman e Wechsler: il quoziente intellettivo medio vale 100.', 'Thurstone, Gardner, Sternberg, Goleman e le life skills.']
    def att(t):
        a = 0
        for i, s in enumerate(fr):
            if t >= s + 0.1: a = i
        return a
    f = lambda t: g.scheda(dati, t, 'Riepilogo della lezione', 'RIEPILOGO', None, [f'{r} — {s}' for r, s in zip(righe, sub)], att(t), ft=100, y0=170, fr=34)
    return P('RIEPILOGO', dur, anim(f, dur, 0.5, 'riep'), audio=[(SUONI + 'repaso.wav', 0.2, 0.9), (v['path'], 0.9, 1.0)], tipo='riepilogo')

def verifica_pezzo():
    f = lambda t: g.scheda(dati, t, 'Verifica di sbarramento', 'Verifica finale', 'Dieci domande · serve almeno l\'80%', ft=110, y0=300,
                           nota="Rispondi, premi Controlla, poi Continua: il video riparte con almeno l'80%", play=True)
    return P('VERIFICA', 4.6, anim(f, 4.6, 0.5, 'verifica'), audio=[(SUONI + 'quiz.wav', 0.45, 0.9), (SUONI + 'trans.wav', 2.5, 0.9)], tipo='verifica')

def compiti_intro():
    f = lambda t: g.scheda(dati, t, 'Per te', 'Compiti', ft=130, y0=330)
    return P('COMPITI_INTRO', 3.5, anim(f, 3.5, 0.5, 'compint'), audio=[(SUONI + 'titolo.wav', 0.2, 0.9)], tipo='titolo')

def compiti_pezzo():
    v = voci.info('COMPITI'); fr = v['starts']; dur = v['dur'] + 1.5
    # frasi: 0 "Primo compito." 1 testo ... 8 chiusura
    def stato(t):
        k = -1
        for i in range(4):
            if t >= fr[2 * i] + 0.05: k = i
        return 'fine' if t >= fr[8] else k
    def f(t):
        s = stato(t)
        if s == 'fine': return g.scheda(dati, t, 'Compiti', 'Consegna', "Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.", ft=110, y0=300)
        return SC.card_compito(max(s, 0) + 1, dati.COMPITI[max(s, 0)], t)
    return P('COMPITI', dur, anim(f, dur, 0.5, 'compiti'), audio=[(v['path'], 0.3, 1.0)], tipo='compiti')

def sigla(nome, path, dur):
    return None

def costruisci():
    pezzi = []; tl = []; t_acc = [0.0]
    def add(p, marca=None):
        if marca: tl.append((marca[0], t_acc[0], marca[1]))
        pezzi.append(p); t_acc[0] += p.dur
    # sigla (file) gestita a parte
    cop1v = voci.info('BENVENUTO')
    f = lambda t: SC.copertina(False)
    add(P('COP1', cop1v['dur'] + 1.0, [(salva(SC.copertina(False), 'cop0'), cop1v['dur'] + 1.0)], audio=[(cop1v['path'], 0.4, 1.0)], tipo='copertina'), ('COP', 'Copertina'))
    # introduzione del prof sulla copertina (≤ 3 minuti)
    a0 = 0.0; b0 = cut_fine(57.09)
    intro = P('INTRO', q30(b0 - a0), [(salva(SC.copertina(True), 'cop1'), q30(b0 - a0))], prof=(0.0, q30(b0)), trans_ini=False, tipo='prof')
    add(intro)
    va = voci.info('ARGOMENTI'); dur = va['dur'] + 1.0
    def att_arg(t):
        a = None
        for i, s in enumerate(va['starts'][1:]):
            if t >= s + 0.1: a = i
        return a
    fr = []; ts = [0.0] + [s + 0.1 for s in va['starts'][1:]] + [dur]
    for i in range(len(ts) - 1):
        a = None if i == 0 else i - 1
        fr.append((salva(SC.argomenti_slide(a if a is not None else -1), f'arg|{a}'), ts[i + 1] - ts[i]))
    add(P('ARGOMENTI', dur, fr, audio=[(va['path'], 0.3, 1.0)], tipo='voce'), ('ARG', 'Gli argomenti'))
    # confini degli argomenti nel video del prof
    ini = {1: 57.09, 2: 439.05, 3: 802.2, 4: 1311.0}; fine = {1: 439.05, 2: 802.2, 3: 1311.0, 4: 1943.0}
    ap = {1: 'A1', 2: 'A2', 3: 'A3', 4: 'A4'}; mp = {1: 'M1', 2: 'M2', 3: 'M3', 4: 'M4'}; rp = {1: 'R1', 2: 'R2', 3: 'R3', 4: 'R4'}
    for n in (1, 2, 3, 4):
        a = dati.ARGOMENTI[n - 1]
        add(titolo_arg(n), (f'T{n}', a['titolo']))
        sa = cut_ini(ini[n]); sb = cut_fine(fine[n]) if n < 4 else cut_fine(1943.0)
        add(prof_piece(f'PROF{n}', sa, sb))
        add(A_voce(ap[n], SC.S[ap[n]], f'Approfondimento · {n}'), (f'AP{n}', 'Approfondimento'))
        add(mappa_pezzo(f'MAPPA{n}', mp[n]), (f'MP{n}', 'Mappa'))
        add(pillola(f'RIP{n}', 'RIPASSO', a['breve'], rp[n]), (f'R{n}', 'Ripasso'))
        add(quiz_card(n, a['titolo']), (f'Q{n}', 'Quiz'))
    add(glossario_pezzo(), ('GLOSSARIO', 'Glossario'))
    add(riepilogo_pezzo(), ('RIEPILOGO', 'Riepilogo'))
    add(mappa_pezzo('MAPPA_FIN', 'M5'), ('MAPPA_FIN', 'Mappa finale'))
    add(verifica_pezzo(), ('VERIFICA', 'Verifica di sbarramento'))
    return pezzi, tl

if __name__ == '__main__':
    pezzi, tl = costruisci()
    print(len(pezzi), 'pezzi', round(sum(p.dur for p in pezzi) / 60, 1), 'min (senza sigle/compiti)')
