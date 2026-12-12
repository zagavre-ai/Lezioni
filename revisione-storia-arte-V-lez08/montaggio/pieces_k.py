from eng import *
import slides_lez8 as S
import lib
from lib import font, wrap, text_sp, logo, NOTTE, BLU, GIALLO, BIANCO, scheda
import mappa_lez8 as M
ARG, AB = S.ARG, S.ARG_BREVE
TAIL = 0.9

def vname(base):
    try:
        vox_path(base + '_R2'); return base + '_R2'
    except FileNotFoundError: return base

U = {'uno':1,'due':2,'tre':3,'tré':3,'quattro':4,'cinque':5,'sei':6,'sette':7,'otto':8,'nove':9,'dieci':10,'undici':11,'dodici':12,'tredici':13,'quattordici':14,'quindici':15,'sedici':16,'diciassette':17,'diciotto':18,'diciannove':19}
T10 = {'venti':20,'trenta':30,'quaranta':40,'cinquanta':50,'sessanta':60,'settanta':70,'ottanta':80,'novanta':90}
def _parse(w):
    n = 0; r = w
    if r.startswith('mille'): n += 1000; r = r[5:]
    m = re.match(r'(due|tre|quattro|cinque|sei|sette|otto|nove)?cento', r)
    if m and r.startswith(m.group(0)): n += 100 * (U[m.group(1)] if m.group(1) else 1); r = r[len(m.group(0)):]
    for k in sorted(T10, key=len, reverse=True):
        if r.startswith(k):
            n += T10[k]; r = r[len(k):]
            if r[:1] in 'aeiou' and r == '': pass
            break
    else:
        pass
    if r:
        for k in sorted(U, key=len, reverse=True):
            if r == k or r == k.replace('é','e'): n += U[k]; r = ''; break
    if r in ('',) : return n
    return None
def cifre(s):
    def rep(m):
        w = m.group(0); v = _parse(w.lower().replace('novantotto','novantaotto').replace('ottantotto','ottantaotto'))
        return str(v) if v and v > 1 else w
    s = re.sub(r"\b(sessantasette milioni)\b", "67 milioni", s)
    return re.sub(r"\bmille[a-zàéèì]+\b", rep, s)
def sents(testo):
    return re.split(r'(?<=[.?!]) (?=[A-ZÈÀÉ"«])', testo)
def strip_ord(s):
    s = re.sub(r'^(Primo|Secondo|Terzo|Quarto|Quinto|Sesto)( argomento)?:\s*', '', s)
    return s[:1].upper() + s[1:]

def scheda_fit(titolo, etichetta, righe, accese, size=44, titolo_size=76):
    for sz in (size, 40, 36, 33, 30):
        im = scheda(titolo, etichetta, righe, accese, trasp=True, size=sz, titolo_size=titolo_size)
        bb = im.getchannel('A').getbbox()
        if bb[3] <= 1040: return im
    return im

def finish(nome, voices, states_fn, off=0.5, tail=TAIL, extra=None, hold=0.0):
    """pezzo scuro animato con voce: voices = [(file, offset)], states_fn -> [(t, RGBA)]"""
    vend = max(o + dur(f) for f, o in voices)
    total = vend + tail + hold
    nfr = fr(total)
    parts = [(f, o, 0) for f, o in voices] + (extra or [])
    au = mix(parts, nfr / FPS, B + f'a_{nome}.wav')
    states = [(fr(t), im) for t, im in states_fn]
    lst = stills_list(states, nfr, nome, rgba=True)
    compose(B + nome + '.mkv', nfr, au, base='bg', fg=lst)
    return B + nome + '.mkv'

# ----- schede semplici -----
def build_T(n):
    nfr = fr(3.9)
    au = mix([(SUONI + 'titolo.wav', 0.25, 0)], nfr / FPS, B + f'a_T{n}.wav')
    lst = stills_list([(0, scheda(ARG[n], f'Argomento {n}', trasp=True))], nfr, f'T{n}', blend=False, rgba=True)
    compose(B + f'T{n}.mkv', nfr, au, base='bg', fg=lst)

def build_Q(nome, titolo, etichetta, righe):
    nfr = fr(4.6)
    au = mix([(SUONI + 'quiz.wav', 0.5, 0)], nfr / FPS, B + f'a_{nome}.wav')
    lst = stills_list([(0, scheda(titolo, etichetta, righe, len(righe), trasp=True))], nfr, nome, blend=False, rgba=True)
    compose(B + nome + '.mkv', nfr, au, base='bg', fg=lst)

def build_Qn(n):
    build_Q(f'Q{n}', f'Quiz · {AB[n]}', 'Domande a risposta multipla', ['Cinque domande', "Per continuare serve almeno l'80%"])
def build_VE():
    build_Q('VE', 'Verifica finale', 'Sbarramento', ['Dieci domande su tutta la lezione', "Per superarla serve almeno l'80%"])

def build_CI():
    nfr = fr(3.6)
    au = mix([(SUONI + 'titolo.wav', 0.2, 0)], nfr / FPS, B + 'a_CI.wav')
    lst = stills_list([(0, scheda('Compiti', 'Da svolgere nel quaderno dei compiti', trasp=True))], nfr, 'CI', blend=False, rgba=True)
    compose(B + 'CI.mkv', nfr, au, base='bg', fg=lst)

def build_P(n):
    vn = vname(f'A{n}_PILLOLA'); vf = voce(vn)
    ss = sents(TESTI[vn]); rows = [cifre(strip_ord(s)) for s in ss[1:]]
    ords = ['Primo:', 'Secondo:', 'Terzo:', 'Quarto:', 'Quinto:']
    tt = [voce_tempi(vn, o) + 1.6 for o in ords[:len(rows)]]
    def st():
        out = [(0, scheda_fit('Ripasso', f'Pillola · {AB[n]}', rows, 0))]
        for i, t in enumerate(tt): out.append((t - 0.1, scheda_fit('Ripasso', f'Pillola · {AB[n]}', rows, i + 1)))
        return out
    finish(f'P{n}', [(vf, 1.6)], st(), extra=[(SUONI + 'repaso.wav', 0.0, -7)])

def build_COVER():
    vn = vname('A0_COPERTINA'); vf = voce(vn)
    nfr_total = None
    finish('COVER', [(vf, 0.7)], [(0, S.cover_fg(False))], tail=1.0)

def build_GL():
    v1 = voce('G_GLOSSARIO_1'); v2 = voce('G_GLOSSARIO_2'); o2 = dur(v1) + 0.9
    s1 = sents(TESTI['G_GLOSSARIO_1']); s2 = sents(TESTI['G_GLOSSARIO_2'])
    r1 = [cifre(x) for x in s1[1:]]; r2 = [cifre(x) for x in s2]
    k1 = [x.split(':')[0] + ':' for x in r1]
    k2 = [re.match(r'[^:]+[,:]', x).group(0) for x in r2]
    st = [(0, scheda_fit('Glossario', 'Le parole della lezione', r1, 0, size=38))]
    for i, k in enumerate(k1): st.append((0.5 + voce_tempi('G_GLOSSARIO_1', k) - 0.1, scheda_fit('Glossario', 'Le parole della lezione', r1, i + 1, size=38)))
    st.append((o2 - 0.5, scheda_fit('Glossario', 'Le parole della lezione', r2, 0, size=38)))
    for i, k in enumerate(k2): st.append((0.5 + o2 + voce_tempi('G_GLOSSARIO_2', k) - 0.1, scheda_fit('Glossario', 'Le parole della lezione', r2, i + 1, size=38)))
    finish('GL', [(v1, 0.5), (v2, 0.5 + o2)], st, extra=[(SUONI + 'repaso.wav', 0.0, -8)])

def build_RF():
    vn = vname('R_RIPASSO_FINALE'); vf = voce(vn)
    ss = sents(TESTI[vn]); rows = [cifre(strip_ord(s)) for s in ss[1:]]
    ords = ['Primo argomento', 'Secondo:', 'Terzo:', 'Quarto:', 'Quinto:', 'Sesto:']
    tt = [0.5 + voce_tempi(vn, o) for o in ords]
    A, Bb = rows[:3], rows[3:]
    st = [(0, scheda_fit('Ripasso finale', 'Argomento per argomento', A, 0, size=42))]
    for i in range(3): st.append((tt[i] - 0.1, scheda_fit('Ripasso finale', 'Argomento per argomento', A, i + 1, size=42)))
    st.append((tt[3] - 0.5, scheda_fit('Ripasso finale', 'Argomento per argomento', Bb, 0, size=42)))
    for i in range(3): st.append((tt[3 + i] - 0.1, scheda_fit('Ripasso finale', 'Argomento per argomento', Bb, i + 1, size=42)))
    finish('RF', [(vf, 0.5)], st, extra=[(SUONI + 'repaso.wav', 0.0, -8)])

# ----- mappa -----
TRIG = {
 'M_MAPPA_1': [('Al centro', ['centro']), ("Che cos'è:", ['cose_p']), ('un movimento', ['cose']), ('I precursori', ['prec_p']), ('Vincent', ['vg']), ('Edvard', ['mu']), ('Paul', ['ga'])],
 'M_MAPPA_2': [('Lo stile', ['stile_p']), ('deformazioni', ['st1']), ('colori forti', ['st2']), ('Gli artisti rappresentano', ['art_p']), ('il proprio', ['ar1']), ('il dramma', ['ar2'])],
 'M_MAPPA_3': [('I movimenti', ['mov_p']), ('Die Brücke', ['bru']), ('millenovecentocinque', ['b_dat']), ('Un ponte', ['b_pon']), ("l'arte verso", ['b_new']), ('Gli artisti: Kirchner', ['b_art']), ('Il manifesto', ['man_p']), ("rifiuto dell'arte elegante", ['man'])],
 'M_MAPPA_4': [('Secondo movimento', ['cav']), ('Ricercano', ['c_des']), ('Gli artisti: Kandinskij', ['c_art']), ('Terzo movimento', ['nuo']), ('Rappresentano', ['n_des']), ('Gli artisti: Grosz', ['n_art'])],
}
def build_MAP():
    import viste as V
    vs = []; st = []; off = 0.5; vis = set(); cache = {}
    VW = {'M_MAPPA_1': 'A', 'M_MAPPA_2': 'A', 'M_MAPPA_3': 'B', 'M_MAPPA_4': 'C'}
    def dis(v, g, view):
        k = (view, frozenset(v), g)
        if k not in cache: cache[k] = V.disegna_v(view, visibili=set(v), giallo=g).convert('RGB')
        return cache[k]
    st.append((0, dis([], None, 'A')))
    for base in ['M_MAPPA_1', 'M_MAPPA_2', 'M_MAPPA_3', 'M_MAPPA_4']:
        vn = vname(base); vf = voce(vn); vs.append((vf, off)); pos = 0
        view = VW[base]
        if base == 'M_MAPPA_4': vis = {'mov_p'}
        tr = TRIG[base]
        for sub, ids in tr:
            i = TESTI[vn].find(sub, pos)
            if i < 0: raise KeyError((vn, sub))
            pos = i
            t = off + voce_tempi(vn, sub, i) - 0.1
            if base == 'M_MAPPA_3' and sub == 'I movimenti': vis = set()
            vis |= set(ids)
            st.append((t, dis(vis, ids[-1], view)))
        off += dur(vf) + 0.35
        last = (view, set(vis))
    tfull = off
    st.append((tfull - 0.3, V.intera()))
    total = tfull - 0.35 + 4.2
    nfr = fr(total)
    au = mix([(f, o, 0) for f, o in vs] + [(SUONI + 'repaso.wav', tfull - 0.3, -9)], nfr / FPS, B + 'a_MAP.wav')
    lst = stills_list([(fr(t), im) for t, im in st], nfr, 'MAP')
    compose(B + 'MAP.mkv', nfr, au, fg=lst)

# ----- compiti -----
def build_COMP():
    vf = voce('COMPITI'); t = TESTI['COMPITI']
    ss = sents(t)
    # 4 compiti: dopo 'Prima domanda.' ecc.
    marks = ['Prima domanda', 'Seconda domanda', 'Terza domanda', 'Quarta domanda', 'Svolgi i compiti']
    pos = [t.index(m) for m in marks] + [len(t)]
    corpi = []
    for i in range(4):
        corpo = t[pos[i]:pos[i+1]].strip()
        corpo = corpo.split('. ', 1)[1] if '. ' in corpo[:20] else corpo
        corpi.append((marks[i], corpo.strip()))
    final = t[pos[4]:].strip()
    from PIL import ImageDraw
    def sl(i):
        im = lib.scheda('Compiti', 'Da svolgere nel quaderno dei compiti', trasp=True)
        d = ImageDraw.Draw(im)
        if i is None: return im
        if i == 4:
            f = font('brico', 60); y = 480
            d.rounded_rectangle((100, y - 30, 1830, y + 4 * 74 + 30), 20, outline=GIALLO, width=6)
            for l in wrap(d, final, f, 1600): d.text((150, y), l, font=f, fill=BIANCO); y += 74
            return im
        lab, corpo = corpi[i]
        # le altre come etichette in basso
        for sz in (44, 40, 36, 33):
            f = font('fig', sz); lines = wrap(d, corpo, f, 1600)
            if len(lines) * int(sz * 1.4) <= 520: break
        y = 440; hh = len(lines) * int(sz * 1.4) + 120
        d.rounded_rectangle((100, y - 24, 1830, y - 24 + hh), 20, outline=GIALLO, width=6)
        d.ellipse((130, y + 10, 154, y + 34), fill=GIALLO)
        text_sp(d, (176, y + 8), lab.upper(), font('figb', 28), GIALLO, sp=4)
        yy = y + 60
        for l in lines: d.text((150, yy), l, font=f, fill=BIANCO); yy += int(sz * 1.4)
        return im
    st = [(0, sl(None))]
    for i, m in enumerate(marks):
        st.append((0.6 + voce_tempi('COMPITI', m) - 0.1, sl(i)))
    finish('COMP', [(vf, 0.6)], st, tail=1.5)

# ----- sigle -----
def build_sigla(nome, f):
    out = B + nome + '.mkv'
    run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-vf', f'scale=1920:1080:flags=lanczos,fps=30,format=yuv420p', '-af', 'aformat=sample_rates=48000:channel_layouts=stereo',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', out])
def build_SIGLA(): build_sigla('SIGLA', SIGLE + 'Sigla_Storia_arte_15s.mp4')
def build_SIGLAF(): build_sigla('SIGLAF', SIGLE + 'Sigla_finale_5s_con_avviso_diritti.mp4')

if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a[0] in 'TQP' and a[1:].isdigit(): globals()['build_' + a[0] + ('n' if a[0] == 'Q' else '')](int(a[1:]))
        else: globals()['build_' + a]()
        print('ok', a, flush=True)
