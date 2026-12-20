import sys, os, json, glob
sys.path.insert(0, '/home/user/work/b')
from eng import *
from align import *
from scenes_html import *
import prof as PF
import quizdata
VT = {v['nome']: v['testo'] for v in json.load(open(B + '/testi_voci.json'))}
make_dark_bg()
TL = []          # timeline: (nome, inizio, durata)
SCENES = []      # (nome, file, durata)
TRANS = SND + '/trans.wav'

def png(name): return f'{ST}/{name}.png'
def need(p, fn):
    if not os.path.exists(p): fn()
    return p

def add(name, f):
    d = dur(f); SCENES.append((name, f, d)); return d

def gen_audio(name, total, parts):
    out = f'{SC}/{name}.wav'
    mix_audio(parts, total, out); return out

def scene(name, states, total, parts, base=None, fin=0.4, fout=0.4):
    """states [(png, durata)] ricalcolata a total; parts audio"""
    s = sum(d for _, d in states)
    states = [(p, d) for p, d in states]
    states[-1] = (states[-1][0], states[-1][1] + (total - s))
    out = f'{SC}/{name}.mkv'
    if os.path.exists(out + '.ok') and not os.environ.get('REDO'):
        add(name, out); return out
    a = gen_audio(name, total, parts)
    states_video(states, out, base=base, fin=fin, fout=fout, audio=a)
    open(out + '.ok', 'w').write('1')
    add(name, out); return out

def timed(states_times, total):
    """states_times: [(png, t_inizio)] ordinati -> [(png,durata)]"""
    res = []
    for i, (p, t) in enumerate(states_times):
        t2 = states_times[i + 1][1] if i + 1 < len(states_times) else total
        if t2 - t > 0.01: res.append((p, t2 - t))
    return res

def prof(name, a, b, sched):
    o, d = PF.prof_scene(name, a, b, sched); SCENES.append((name, o, d)); return o

# ---------------------------------------------------------------- stati statici
def render_static(r):
    PF_ = ST
    # titoli argomento
    for i, t in enumerate(ARGS, 1):
        need(png(f'titolo{i}'), lambda i=i, t=t: card_titolo(r, png(f'titolo{i}'), i, t))
        need(png(f'quiz{i}'), lambda i=i: card_quiz(r, png(f'quiz{i}'), QT[i]))
    need(png('verifica'), lambda: card_quiz(r, png('verifica'), 'Verifica finale', "10 domande · per continuare serve almeno l'80%").__class__)  # placeholder

QT = {1: 'Che cosa studia la sociologia', 2: "L'immaginazione sociologica", 3: 'La sociologia come scienza e i suoi caratteri', 4: 'La sociologia e le altre scienze umane'}

# ---------------------------------------------------------------- pillole
PIL = {
 1: ('A1_PILLOLA', ['La sociologia è lo studio scientifico della società.', "Per Aristotele l'uomo è un animale politico: la società è il suo destino.", 'Per Thomas Hobbes ci si unisce per utilità, con un patto sociale.', 'Per la sociologia contemporanea la società è il contesto in cui siamo immersi fin dalla nascita.', 'Il baciale mostra come anche le scelte private dipendano dal contesto sociale.']),
 2: ('A2_PILLOLA', ["L'immaginazione sociologica è la capacità di comprendere il legame tra le biografie individuali e la storia collettiva.", 'Permette di interpretare i problemi personali come riflesso di problemi sociali più ampi.', 'Il suo obiettivo è trasformare il disagio personale in una consapevolezza attiva e collettiva.']),
 3: ('A3_PILLOLA', ['Il termine sociologia è stato coniato dal filosofo Auguste Comte, nell\'Ottocento.', 'I tre criteri della scientificità sono: metodi di indagine empirici e sistematici, schemi concettuali e teorici verificabili, obiettività dei risultati.', 'La ricerca ha bisogno sia dei dati empirici sia delle teorie.', "L'oggettività è garantita da procedure ripetibili e controllabili da altri studiosi.", 'Per Max Weber il sociologo separa la descrizione dei fatti dai propri giudizi di valore.']),
 4: ('A4_PILLOLA', ["L'antropologia studia le culture umane, spesso lontane nello spazio o nel tempo.", 'La psicologia sociale analizza come il contesto influenzi la mente e il comportamento del singolo.', 'La storia studia la dimensione temporale degli eventi passati e offre alla sociologia contesti di lungo periodo.', 'Le discipline dialogano e si integrano, ognuna con il proprio campo di indagine.']),
}

def build_pillola(r, k):
    vn, lines = PIL[k]; text = VT[vn]
    sents = sentences(text)                       # la prima è «Ripassiamo.»
    marks = [i for _, i in sents]
    ts, D, real = char_times(vn, text, marks)
    lead = 1.8
    total = lead + D + 1.2
    st = [(png(f'pil{k}_x'), 0.0)]
    need(png(f'pil{k}_x'), lambda: card_lines(r, png(f'pil{k}_x'), 'RIPASSO', QT[k], lines, on=None))
    stt = [(png(f'pil{k}_x'), 0.0)]
    for j in range(len(lines)):
        need(png(f'pil{k}_{j}'), lambda j=j: card_lines(r, png(f'pil{k}_{j}'), 'RIPASSO', QT[k], lines, on=j))
        stt.append((png(f'pil{k}_{j}'), lead + ts[j + 1]))
    stt[0] = (stt[0][0], 0.0)
    f, _ = voice(vn, text)
    scene(f'P{k}_pillola', timed(stt, total), total, [(SND + '/repaso.wav', 0.0, -2), (f, lead, 0)], base='dark')

def build_quiz(r, k):
    total = 5.5
    need(png(f'quiz{k}'), lambda: card_quiz(r, png(f'quiz{k}'), QT[k]))
    scene(f'Q{k}', [(png(f'quiz{k}'), total)], total, [(SND + '/quiz.wav', 0.5, 0)], base='dark')

def build_titolo(r, k):
    total = 4.0
    need(png(f'titolo{k}'), lambda: card_titolo(r, png(f'titolo{k}'), k, ARGS[k - 1]))
    scene(f'T{k}', [(png(f'titolo{k}'), total)], total, [(SND + '/titolo.wav', 0.0, 0)], base='dark')

# ---------------------------------------------------------------- mappe
MREAD = {   # voce, [(nodo, frase che inizia la lettura del riquadro)]
 1: ('A1_MAPPA', [('R', 'La sociologia è il discorso'), ('L1', 'il discorso scientifico'), ('L2', "l'analisi della realtà"), ('R1', 'La sociologia studia'), ('R2', 'la particolare organizzazione'), ('R3', 'norme, strutture')]),
 2: ('A2_MAPPA', [('R', "L'immaginazione sociologica è la capacità"), ('L1', 'la capacità di valutare'), ('L2', 'le azioni degli individui'), ('R1', 'permette di capire'), ('R2', 'interpretare le proprie')]),
 3: ('A3_MAPPA', [('R', 'Il metodo sociologico si basa'), ('A1', 'quadri teorici'), ('A2', 'strumenti empirici'), ('A3', 'carattere pubblico'), ('B1', 'Indaga gli esseri umani'), ('B2', 'non hanno comportamenti'), ('B3', 'conferiscono scopi'), ('C1', "Prevede l'avalutatività"), ('C2', 'la capacità di separare')]),
 4: ('A4_MAPPA', [('R', 'La sociologia intrattiene'), ('L1', 'le altre scienze umane'), ('L2', 'le quali hanno'), ('R1', 'e con altre discipline'), ('R2', 'in particolare la storia')]),
}
PAGE_MAP = {1: 11, 2: 12, 3: 13, 4: 14}

def map_marks(k, text):
    vn, steps = MREAD[k]; pos = 0; marks = []
    for nid, ph in steps:
        i = text.lower().find(ph.lower(), pos)
        if i < 0: raise SystemExit(f'frase mappa non trovata: {ph}')
        marks.append(i); pos = i + 1
    # la radice compare subito (dopo la domanda), il primo segno è la radice
    return marks

def build_mappa(r, k, final_only=False):
    vn, steps = MREAD[k]; text = VT[vn]
    marks = map_marks(k, text)
    ts, D, real = char_times(vn, text, marks)
    lead = 0.8; total = lead + D + 0.6 + 4.0
    f, _ = voice(vn, text)
    stt = []
    shown = set()
    pngs = []
    allk = [n for n, _ in steps]
    # stato iniziale: solo titolo e legenda (domanda) fino alla radice
    p0 = png(f'map{k}_s'); need(p0, lambda: map_png(r, p0, k, set(), page=PAGE_MAP[k]))
    stt.append((p0, 0.0))
    for j, (nid, ph) in enumerate(steps):
        t0 = lead + (ts[j] if j else 0.9)         # la radice compare mentre la voce legge la domanda
        if j == 0: t0 = lead + 0.9
        # dissolvenza in 3 passi che finiscono all'inizio della lettura
        for q, pr in enumerate((0.33, 0.66)):
            pp = png(f'map{k}_{j}f{q}'); sh_ = set(shown)
            need(pp, lambda pp=pp, sh_=sh_, nid=nid, pr=pr: map_png(r, pp, k, sh_, prog={nid: pr}, page=PAGE_MAP[k]))
            stt.append((pp, max(0.05, t0 - 0.24 + q * 0.12)))
        shown.add(nid)
        pp = png(f'map{k}_{j}h'); sh2 = set(shown)
        need(pp, lambda pp=pp, sh2=sh2, nid=nid: map_png(r, pp, k, sh2, hl=nid, page=PAGE_MAP[k]))
        stt.append((pp, t0))
    pf = png(f'map{k}_fin'); need(pf, lambda: map_png(r, pf, k, set(allk), page=PAGE_MAP[k]))
    stt.append((pf, lead + D + 0.4))
    # ordina e rendi monotono
    stt2 = []; last = -1
    for p, t in stt:
        t = max(t, last + 0.04); stt2.append((p, t)); last = t
    scene(f'M{k}', timed(stt2, total), total, [(TRANS, 0.0, -9), (f, lead, 0)])
    return total

# ---------------------------------------------------------------- approfondimenti
def A(x, y, w, h, html, cls='', kind=None):
    return dict(x=x, y=y, w=w, h=h, html=html, cls=cls, kind=kind)
INFO = {
 1: dict(kick='APPROFONDIMENTO', title='Società: destino o contesto?', items={
   'hd': A(80, 290, 850, 80, '<div class=h style="margin:0">DESTINO · LA VISIONE CLASSICA</div>', 'c'),
   'hc': A(990, 290, 850, 80, '<div class=h style="margin:0">CONTESTO · LA VISIONE CONTEMPORANEA</div>', 'p'),
   'ar': A(80, 390, 850, 290, '<div class=h>ARISTOTELE · IV SECOLO A.C.</div><b>L\'uomo è un «animale politico»</b><div style="margin-top:14px;font-size:36px">famiglia → villaggio → pòlis</div><div style="font-size:32px;margin-top:6px;color:#2060AF;font-weight:700">la pòlis è la città stato dell\'antica Grecia</div>', 'y'),
   'ho': A(80, 700, 850, 250, '<div class=h>THOMAS HOBBES · EPOCA MODERNA</div><b>Stato di natura:</b> guerra di tutti contro tutti<div style="margin-top:8px;font-size:36px">→ patto sociale per la propria incolumità</div>', 'y'),
   'co': A(990, 390, 850, 170, '<div class=h>CONTESTO ORIGINARIO</div>Non scegliamo di entrare in società: ci siamo <b>immersi fin dalla nascita</b>', 'v'),
   'sc': A(990, 580, 850, 170, '<div class=h>ANCHE LE SCELTE PIÙ INTIME</div>come il matrimonio dipendono da <b>regole e aspettative</b> già stabilite da altri', 'v'),
   'ba': A(990, 770, 850, 180, '<div class=h>IL BACIALE · SENSALE DI MATRIMONIO</div>Metteva in contatto le famiglie, valutando la <b>compatibilità economica</b> dei futuri coniugi', 'g')},
   beats=[['hd', 'hc'], [], ['hd'], ['ar'], ['ho'], ['co'], ['sc'], ['ba']]),
 2: dict(kick='APPROFONDIMENTO', title='Dal disagio privato alla consapevolezza collettiva', items={
   'bio': A(80, 330, 640, 190, '<div class=h>BIOGRAFIA INDIVIDUALE</div>la vita di ciascuno di noi', 'c'),
   'sto': A(1200, 330, 640, 190, '<div class=h>STORIA COLLETTIVA</div>la società e il suo tempo', 'c'),
   'lk': A(740, 340, 440, 170, '<div class=h style="text-align:center">IMMAGINAZIONE SOCIOLOGICA</div><div style="text-align:center;font-size:34px">il legame tra le due</div>', 'p'),
   'nj': A(80, 560, 880, 150, '<b>Non giudicare</b> le esperienze personali restando chiusi in noi stessi', 'y'),
   'nx': A(980, 560, 860, 150, '<b>Cogliere il nesso</b> tra le vicende biografiche e la storia del mondo', 'y'),
   'e1': A(80, 750, 420, 100, 'struttura economica', 'g'), 'e2': A(520, 750, 420, 100, 'struttura politica', 'g'), 'e3': A(960, 750, 420, 100, 'periodo storico', 'g'),
   'ef': A(1400, 740, 440, 120, 'comportamenti, valori e disagi del singolo', 'v'),
   'df': A(80, 880, 560, 80, 'difficoltà personali ≠ problemi strutturali', 'y'),
   'cs': A(660, 880, 1180, 80, '→ disagio privato diventa <b>consapevolezza sociale attiva</b>', 'p')},
   beats=[[], ['bio', 'sto', 'lk'], ['nj', 'nx'], ['e1', 'e2', 'e3', 'ef'], ['df', 'cs']]),
 3: dict(kick='APPROFONDIMENTO', title='Come lavora una scienza della società', items={
   'em': A(80, 300, 850, 140, '<div class=h>ASPETTO EMPIRICO</div>raccolta di dati sul campo', 'c'),
   'te': A(990, 300, 850, 140, '<div class=h>ASPETTO TEORICO</div>quadri di riferimento e interpretazioni', 'c'),
   'p1': A(80, 480, 540, 150, '<div class=h>1 · PUNTO DI PARTENZA</div>un problema e alcune ipotesi', 'p'),
   'p2': A(690, 480, 540, 150, '<div class=h>2 · SUL CAMPO</div>dati raccolti, per esempio con questionari', 'y'),
   'p3': A(1300, 480, 540, 150, '<div class=h>3 · AMPLIAMENTO</div>ricerca strutturata, neutrale, obiettiva', 'y'),
   'a1': A(620, 520, 70, 70, '→', kind='ar'), 'a2': A(1230, 520, 70, 70, '→', kind='ar'),
   'p4': A(690, 700, 1150, 130, '<div class=h>4 · VERIFICA</div>conferma o smentisce le ipotesi, oppure amplia il filone d\'indagine', 'g'),
   'ri': A(80, 860, 1760, 100, '<b>Rischio dell\'induzione:</b> generalizzare le leggi sociali da pochi casi o da esperienze personali ristrette', 'v')},
   beats=[[], ['em', 'te'], ['p1', 'p2', 'p3', 'a1', 'a2'], ['p4'], ['ri']]),
 4: dict(kick='APPROFONDIMENTO', title='Una stessa materia, tanti sguardi', items={
   'an': A(80, 300, 850, 280, '<div class=h>ANTROPOLOGIA</div>studia le culture umane, spesso di società <b>distanti nello spazio o nel tempo</b>', 'y'),
   'ps': A(990, 300, 850, 280, '<div class=h>PSICOLOGIA SOCIALE</div>analizza le interazioni sociali e come il <b>contesto influenza la mente</b> e il comportamento del singolo', 'c'),
   'st': A(80, 620, 850, 330, '<div class=h>STORIA</div>studia la <b>dimensione temporale</b> degli eventi passati e offre alla sociologia contesti e dinamiche di lungo periodo', 'g'),
   'so': A(990, 620, 850, 330, '<div class=h>SOCIOLOGIA</div>si concentra sul <b>contesto sociale</b> e sulle strutture istituzionali', 'p'),
   'dl': A(660, 560, 600, 80, 'dialogo tra le discipline', 'v')},
   beats=[[], ['an'], ['ps'], ['st'], ['so'], ['dl']]),
}

def build_approf(r, k):
    vn = f'A{k}_APPROF'; text = VT[vn]; I = INFO[k]
    sents = sentences(text)
    ts, D, real = char_times(vn, text, [i for _, i in sents])
    lead = 0.8; total = lead + D + 1.0
    beats = I['beats']
    nb = len(beats)
    # le frasi si raggruppano nei beat: beat j <- frase j (se i beat sono meno delle frasi, le ultime frasi restano sull'ultimo)
    shown = set(); stt = []
    p = png(f'ap{k}_s'); need(p, lambda: info_png(r, p, I['kick'], I['title'], I['items'], set()))
    stt.append((p, 0.0))
    for j in range(nb):
        for it in beats[j]: shown.add(it)
        t0 = lead + (ts[j] if j < len(ts) else ts[-1])
        if j == 0: t0 = lead + 0.4
        pp = png(f'ap{k}_{j}'); sh_ = set(shown); hl = beats[j][-1] if beats[j] else None
        need(pp, lambda pp=pp, sh_=sh_, hl=hl: info_png(r, pp, I['kick'], I['title'], I['items'], sh_, hl=hl))
        stt.append((pp, t0))
    stt2 = []; last = -1
    for pth, t in stt:
        t = max(t, last + 0.04); stt2.append((pth, t)); last = t
    f, _ = voice(vn, text)
    scene(f'AP{k}', timed(stt2, total), total, [(TRANS, 0.0, -9), (f, lead, 0)])

# ---------------------------------------------------------------- scheda di apertura: copertina, argomenti
def build_intro(r):
    vn = 'W0_BENVENUTO'; text = VT[vn]
    f, real = voice(vn, text); D = dur(f)
    lead = 1.0; total = lead + D + 2.4
    p0 = png('cov0'); need(p0, lambda: cover(r, p0, prof=False, vis=0, title_vis=False))
    p1 = png('cov1'); need(p1, lambda: cover(r, p1, prof=False, vis=0))
    p2 = png('cov2'); need(p2, lambda: cover(r, p2, prof=False, vis=4))
    scene('C0_copertina', timed([(p0, 0), (p1, 0.6), (p2, lead + D * 0.55)], total), total, [(f, lead, 0), (TRANS, total - 2.02, -9)])
    # argomenti
    vn = 'W1_ARGOMENTI'; text = VT[vn]; sents = sentences(text)
    ts, D, real = char_times(vn, text, [i for _, i in sents])
    f, _ = voice(vn, text)
    lead = 0.9; total = lead + D + 1.0
    sts = [(p2, 0.0)]
    for j in range(4):
        pp = png(f'arg{j}'); need(pp, lambda pp=pp, j=j: cover(r, pp, prof=False, vis=4, hl=j))
        sts.append((pp, lead + ts[j + 1]))
    scene('C2_argomenti', timed(sts, total), total, [(TRANS, 0.0, -9), (f, lead, 0)])

# ---------------------------------------------------------------- piano del prof (tempi sorgente)
CUT = dict(P0=(0.5, 115.7, 117.2), T1=(117.2, 709.1, 714.4), T2=(714.4, 921.6, 923.9), T3=(923.9, 1270.0, 1271.6), T4=(1271.6, 1505.45, None))
def pcut(tE, tN):
    return PF.cut(tE, tN) if tN else tE + 0.4
def piani():
    P = {}
    from taglio import snap, level
    A = PF.AUDIO_SRC
    st = lambda tN: snap(tN, A, before=0.9, after=0.0)           # inizio pezzo: pausa subito prima della frase
    en = lambda tE: snap(tE + 1.2, A, before=1.0, after=0.0)     # fine pezzo: pausa subito dopo la frase
    P['P0'] = (0.3, en(115.7)); P['T1'] = (st(117.2), 710.45); P['T2'] = (st(714.4), en(921.6))
    P['T3'] = (st(923.9), en(1270.0)); P['T4'] = (st(1271.6), 1506.0)
    for k, (a, b) in P.items(): P[k] = (round(a, 3), round(b, 3))
    return P

SCHED = {
 'P0': [(0, 'cover', None)],
 'T1': [(0, 's1', None), (120.7, 's1', 0), (218.3, 's1', 1), (230.0, 's1', 2), (253.3, 's1', 0), (268.7, 's1', 1), (289.9, 's1', 2),
        (306.0, 's2', None), (327.5, 's2', 0), (391.4, 's2', 1),
        (444.7, 's3', 0), (498.8, 's3', 1),
        (580.0, 's2', 0), (610.3, 's2', 1),
        (647.0, 's3', None), (647.3, 's3', 0), (690.0, 's3', 1)],
 'T2': [(0, 's4', None), (727.4, 's4', 0), (767.9, 's4', 1), (892.0, 's4', 0), (905.4, 's4', 1), (916.1, 's4', 2)],
 'T3': [(0, 's6', None), (956.4, 's6', 0), (1023.5, 's5', 0), (1040.5, 's6', 1), (1079.9, 's7', 0), (1110.5, 's7', 1),
        (1146.4, 's5', 0), (1166.4, 's5', 1), (1179.0, 's6', None), (1179.5, 's6', 0), (1195.5, 's6', 1), (1231.0, 's7', None), (1231.7, 's7', 0), (1241.2, 's7', 1)],
 'T4': [(0, 's8', None), (1301.1, 's8', 0), (1331.1, 's8', 1), (1363.9, 's8', 2), (1406.7, 's8', 0), (1413.6, 's8', 1), (1421.6, 's8', 2), (1432.4, 's8', None)],
}

def render_prof_states(r):
    from render_slides import slide_html
    for sid in ORDER:
        for on in [None] + list(range(len(SLIDES[sid]['cards']))):
            p = f'{B}/out/{sid}_{"n" if on is None else on}.png'
            if not os.path.exists(p):
                b, c = slide_html(sid, on); r.shot(b, c, p)
    p = f'{B}/out/cover_n.png'
    cover(r, p, prof=True, vis=4)

# ---------------------------------------------------------------- fine lezione
GLOS = [
 ('Sociologia', 'lo studio scientifico della società. La parola unisce il latino «socius», compagno, e il greco «logos», discorso.'),
 ('Animale politico', "così Aristotele definisce l'essere umano, che per natura tende a unirsi in comunità."),
 ('Contratto sociale', "il patto con cui, per Thomas Hobbes, l'uomo esce dallo stato di lotta continua per trarre vantaggi dalla cooperazione."),
 ('Contesto originario', 'la società a cui apparteniamo da sempre, che regola comportamenti, valori e identità.'),
 ('Baciale', 'il mediatore matrimoniale, o sensale di matrimonio.'),
 ('Immaginazione sociologica', 'la capacità di comprendere il legame tra le biografie individuali e la storia collettiva.'),
 ('Aspetto empirico', "la raccolta di dati attraverso l'osservazione e l'esperienza."),
 ('Aspetto teorico', 'la costruzione di quadri di riferimento e interpretazioni dei dati.'),
 ('Induzione', 'la tendenza a generalizzare le leggi sociali partendo da pochi casi.'),
 ('Oggettività', 'garantita da procedure e metodi di ricerca ripetibili e controllabili da altri studiosi.'),
 ('A-valutatività', 'il sociologo separa la descrizione dei fatti dai propri giudizi di valore.'),
]
def build_glossario(r):
    vn = 'Z1_GLOSSARIO'; text = VT[vn]
    marks = []; pos = 0
    for t, d in GLOS:
        key = t + ':' if t != 'Sociologia' else 'Sociologia:'
        i = text.find(key, pos); assert i >= 0, key; marks.append(i); pos = i + 1
    ts, D, real = char_times(vn, text, marks)
    f, _ = voice(vn, text)
    lead = 1.0; total = lead + D + 1.0
    p0 = png('gl_x'); need(p0, lambda: gloss_png(r, p0, GLOS, None))
    stt = [(p0, 0.0)]
    for k in range(len(GLOS)):
        pp = png(f'gl_{k}'); need(pp, lambda pp=pp, k=k: gloss_png(r, pp, GLOS, k))
        stt.append((pp, lead + (ts[k] if k else 0.3)))
    scene('Z1_glossario', timed(stt, total), total, [(SND + '/repaso.wav', 0.0, -4), (f, lead + 0.8, 0)], base='dark')

RIP = ["Primo argomento: la sociologia studia scientificamente la società, vista come destino per Aristotele e per Hobbes, e come contesto originario per la sociologia contemporanea.",
       "Secondo argomento: l'immaginazione sociologica collega le biografie individuali alla storia collettiva e trasforma il disagio personale in consapevolezza collettiva.",
       "Terzo argomento: la sociologia è una scienza che unisce l'aspetto empirico e l'aspetto teorico, ed è oggettiva e a-valutativa.",
       "Quarto argomento: la sociologia dialoga con antropologia, psicologia sociale e storia, ciascuna con il proprio campo di indagine."]
def build_ripasso(r):
    vn = 'Z2_RIPASSO'; text = VT[vn]
    sents = sentences(text)
    ts, D, real = char_times(vn, text, [i for _, i in sents])
    f, _ = voice(vn, text)
    lead = 1.8; total = lead + D + 1.0
    lines = [s.split(': ', 1)[1].capitalize() if False else s for s in RIP]
    lines = [l.replace('Primo argomento: ', '1 · ').replace('Secondo argomento: ', '2 · ').replace('Terzo argomento: ', '3 · ').replace('Quarto argomento: ', '4 · ') for l in lines]
    lines = [l[:4] + l[4].upper() + l[5:] for l in lines]
    p0 = png('rp_x'); need(p0, lambda: card_lines(r, p0, 'RIPASSO FINALE', 'Argomento per argomento', lines))
    stt = [(p0, 0.0)]
    for j in range(4):
        pp = png(f'rp_{j}'); need(pp, lambda pp=pp, j=j: card_lines(r, pp, 'RIPASSO FINALE', 'Argomento per argomento', lines, on=j))
        stt.append((pp, lead + ts[j]))
    scene('Z2_ripasso', timed(stt, total), total, [(SND + '/repaso.wav', 0.0, -2), (f, lead, 0)], base='dark')

def build_mappafinale(r):
    vn = 'Z3_MAPPAFINALE'; text = VT[vn]
    sents = sentences(text)
    ts, D, real = char_times(vn, text, [i for _, i in sents])
    f, _ = voice(vn, text)
    lead = 0.8; total = lead + D + 0.8 + 4.0
    stt = []
    for j in range(4):
        pp = png(f'mf_{j}'); need(pp, lambda pp=pp, j=j: map_png(r, pp, j + 1, set(MAPS[j + 1]['nodes']), page=PAGE_MAP[j + 1] + 4, kicker='MAPPA FINALE · %d DI 4' % (j + 1)))
        stt.append((pp, 0.0 if j == 0 else lead + ts[j + 1] - 0.3))
    # ogni mappa resta almeno 4 s: l'ultima fino alla fine
    scene('Z3_mappafinale', timed(stt, total), total, [(TRANS, 0.0, -9), (f, lead, 0)])

def build_verifica(r):
    vn = 'Z4_VERIFICA'; text = VT[vn]
    f, real = voice(vn, text); D = dur(f)
    lead = 1.4; total = lead + D + 1.0
    p = png('verifica'); card_text(r, p, 'VERIFICA DI SBARRAMENTO', 'Verifica finale', "10 domande · per continuare serve almeno l'80%", top=380)
    scene('VERIFICA', [(p, total)], total, [(SND + '/quiz.wav', 0.5, 0), (f, lead + 1.2, 0)], base='dark')
    # nota: la voce parte dopo lo scatto

COMPITI = ["Quali differenze distinguono la concezione della società elaborata da Aristotele rispetto alla visione moderna di Thomas Hobbes, e in che modo l'esempio storico del baciale dimostra l'influenza del contesto sociale sulle scelte individuali?",
           "Che cosa intende Charles Wright Mills per immaginazione sociologica e qual è la sua funzione nella comprensione del rapporto tra biografia individuale e storia collettiva?",
           "In che modo la sociologia si configura come scienza secondo Auguste Comte e perché la ricerca sociologica richiede l'integrazione tra l'aspetto empirico e quello teorico?",
           "Che cosa si intende per oggettività e per a-valutatività secondo Max Weber e quali differenze distinguono la sociologia dall'antropologia, dalla psicologia sociale e dalla storia?"]
FINALE_COMPITI = 'Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.'
def build_compiti(r):
    p = png('compiti_intro'); card_text(r, p, 'ORA TOCCA A TE', 'Compiti', top=400)
    scene('Z5a_compiti_intro', [(p, 3.5)], 3.5, [(SND + '/titolo.wav', 0.0, 0)], base='dark')
    vn = 'Z5_COMPITI'; text = VT[vn]
    keys = ['Compito uno.', 'Compito due.', 'Compito tre.', 'Compito quattro.', 'Svolgi i compiti']
    marks = [text.index(k) for k in keys]
    ts, D, real = char_times(vn, text, marks)
    f, _ = voice(vn, text)
    lead = 1.0; total = lead + D + 3.0
    stt = []
    for j in range(5):
        pp = png(f'co_{j}')
        if j < 4: need(pp, lambda pp=pp, j=j: single_card(r, pp, f'COMPITO {j+1}', COMPITI[j], fs=42))
        else: need(pp, lambda pp=pp: single_card(r, pp, 'CONSEGNA', FINALE_COMPITI, fs=48))
        stt.append((pp, 0.0 if j == 0 else lead + ts[j] - 0.1))
    scene('Z5_compiti', timed(stt, total), total, [(TRANS, 0.0, -9), (f, lead, 0)], base='dark')

def video_asset(name, src, vol_db=0):
    out = f'{SC}/{name}.mkv'
    if not os.path.exists(out):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'scale=1920:1080,fps={FR},format=yuv420p', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '14',
            '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', out])
    add(name, out)

# ---------------------------------------------------------------- montaggio completo
def main():
    P = piani()
    json.dump(P, open(B + '/piani.json', 'w'))
    with R() as r:
        render_prof_states(r)
    prof('P0', *P['P0'], [(P['P0'][0], 'cover', None)])
    for k in (1, 2, 3, 4):
        a, b = P[f'T{k}']
        prof(f'D{k}', a, b, [(a if t == 0 else t, s_, c) for t, s_, c in SCHED[f'T{k}']])
    with R() as r:
        video_asset('S0_sigla', B + '/sigla.mp4')
        build_intro(r)
        for k in (1, 2, 3, 4):
            build_titolo(r, k); build_approf(r, k); build_mappa(r, k); build_pillola(r, k); build_quiz(r, k)
        build_glossario(r); build_ripasso(r); build_mappafinale(r); build_verifica(r)
        video_asset('Z4b_sigla_finale', B + '/sigla_fin.mp4')
        build_compiti(r)
    # ordine finale
    seq = ['S0_sigla', 'C0_copertina', 'P0', 'C2_argomenti']
    for k in (1, 2, 3, 4):
        seq += [f'T{k}', f'D{k}', f'AP{k}', f'M{k}', f'P{k}_pillola', f'Q{k}']
    seq += ['Z1_glossario', 'Z2_ripasso', 'Z3_mappafinale', 'VERIFICA', 'Z4b_sigla_finale', 'Z5a_compiti_intro', 'Z5_compiti']
    D = {n: (f, d) for n, f, d in SCENES}
    t = 0.0; tl = []; lst = []
    for n in seq:
        f, d = D[n]; tl.append([n, round(t, 3), round(d, 3)]); lst.append(f"file '{f}'"); t += d
    open(B + '/lista.txt', 'w').write('\n'.join(lst) + '\n')
    json.dump(tl, open(B + '/timeline_raw.json', 'w'))
    print('scene', len(seq), 'durata totale', round(t, 1), 's =', round(t / 60, 1), 'min')

if __name__ == '__main__':
    main()
