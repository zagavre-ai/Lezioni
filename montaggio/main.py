import sys
from lib import *
from voci import *
from scenes import *
from prof import build_prof
import dati1, dati2, dati3
TOP = [dati1.T1, dati2.T2, dati2.T3, dati2.T4, dati2.T5, dati3.T6, dati3.T7, dati3.T8]
TESTI = {x['nome']: x['testo'] for x in json.load(open(f'{W}/scambio/alb-cucina-III-IV-lez04/testi_voci.json'))}
PH = f'{W}/vox_ph'; os.makedirs(PH, exist_ok=True)
MISSING = set()
AN = {1: 'AN1', 2: 'AN2', 3: 'AN3', 4: 'AP4', 5: 'AP5', 6: 'AN4', 7: 'AP7', 8: 'AP8'}
IM = {1: 'IMG_AN1', 2: 'IMG_AN2', 3: 'IMG_AN3', 4: 'IMG_AP4', 5: 'IMG_AP5', 6: 'IMG_AN4', 7: 'IMG_AP7', 8: 'IMG_AP8'}

def vpath(n):
    p = f'{VOX}/{n}.wav'
    if os.path.exists(p): return p
    MISSING.add(n); q = f'{PH}/{n}.wav'
    if not os.path.exists(q):
        d = max(2.0, len(TESTI[n]) / 14.5)
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo', '-t', f'{d:.2f}', q])
    return q

def vstarts(n):
    p = vpath(n); ss = sentences(TESTI[n])
    if n in MISSING:
        d = dur(p); tot = sum(len(s) for s in ss); acc = 0; r = []
        for s in ss: r.append(d * acc / tot); acc += len(s)
        return ss, r, d
    st, d = starts(p, ss); return ss, st, d

def vox(n): return fade_audio(load(vpath(n)), 25, 40)
def img(n):
    p = f'{IMG}/{n}.png'; return p if os.path.exists(p) else None

CL = []      # clip: dict(name, video, n, audio=[(arr,off)], trans_off, color, tl=[(label, off)])
def add(c): CL.append(c); return c

def blue_clip(name, html, total, audio, trans_off=-0.3, tl=None, fade=0.3):
    out = f'{W}/clips/{name}.mp4'; N = nf(total)
    if not os.path.exists(out): anim(html, total, out, fade=fade)
    return add(dict(name=name, video=out, n=N, audio=audio, trans_off=trans_off, tl=tl or []))

def build_all():
    page = [1]
    # 0 sigla
    sg = f'{W}/clips/C00_sigla.mp4'
    if not os.path.exists(sg): sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/sigla.mp4', '-an', '-vf', f'fps={FPS},format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-r', str(FPS), sg])
    add(dict(name='sigla', video=sg, n=nf(15.0), audio=[(load(f'{W}/sigla.mp4'), 0.0)], trans_off=None, tl=[('S0', 0.0)]))
    # 1 copertina con la voce di benvenuto
    d = dur(vpath('INTRO1')); tot = 0.6 + d + 1.6
    blue_clip('C01_cover', cover(img('IMG_COPERTINA')), tot, [(vox('INTRO1'), 0.6)], trans_off=-0.3, fade=0.3)
    # 2 introduzione della prof sopra la copertina (max 3 minuti)
    intro = [dict(t='Gastronomia internazionale 1', kw=['Cucine del mondo','Piatti simbolo','Tradizioni'], cards=[
        (1, 'Andiamo quindi', "Andiamo ad esaminare le diverse <b>culture</b> e i <b>piatti</b> che ne sono il simbolo."),
        (3, None, "Nella prossima lezione ci focalizzeremo solo sul <b>made in Italy</b>."),
        (4, None, "In questa lezione parliamo della <b>cucina internazionale</b>.")]),
        dict(t='Le cucine del mondo', kw=['Cucine territoriali','Macroterritoriali','Nazioni'], cards=[
        (5, None, "Nel mondo intero troviamo <b>cucine territoriali</b> o <b>macroterritoriali</b>, punto di riferimento di gruppi, città, paesi e nazioni.")])]
    p0 = build_prof('P0', 0, 6, 1.8, gapmid(6, 7), intro, 'GASTRONOMIA INTERNAZIONALE 1', page[0]); page[0] += len(intro)
    p0['trans_off'] = -0.3; p0['tl'] = []; add(p0)
    # 3 indice con la voce
    ss, st, d = vstarts('INDICE1')
    n_it = 8; times_all = st
    items = [f'<span class="y">{t["n"]}</span> · {t["titolo"]}' for t in TOP]
    # le frasi: 0 intro, 1..8 argomenti, 9 quiz
    tms = [0.8 + st[1 + i] for i in range(8)]
    tot = 0.8 + d + 1.6
    blue_clip('C02_indice', b_lines('Gli argomenti della lezione', 'Gastronomia internazionale 1', items, tms, tot, cols=1, fs=46, top=330, rowh=82), tot, [(vox('INDICE1'), 0.8)])
    ORDER = [int(x) for x in os.environ.get('TORD', '0,1,2,3,4,5,6,7').split(',')]
    for k in ORDER:
        T = TOP[k]
        n = T['n']; nm = f'T{n}'
        # titolo
        tot = 5.53
        blue_clip(f'C{n}0_titolo', b_title(n, T['titolo'], tot), tot, [(snd('titolo'), 1.8)], tl=[(f'T{n}', 0.0)])
        # prof
        prev = gapmid(T['a'] - 1, T['a']); nxt = gapmid(T['b'], T['b'] + 1) if T['b'] + 1 < len(trasc()) else None
        npages = len(T['slides'])
        c = build_prof(f'P{n}', T['a'], T['b'], prev, nxt, T['slides'], T['titolo'].upper(), page[0]); page[0] += npages
        c['trans_off'] = -0.3; c['tl'] = []; add(c)
        # approfondimento
        v = AN[n]; ss, st, d = vstarts(v)
        lead = 0.8; tot = lead + d + 1.4
        lines = [s for s in ss[1:]]; tms = [lead + x for x in st[1:]]
        blue = None
        out = f'{W}/clips/C{n}2_ap.mp4'
        html = w_ap('APPROFONDIMENTO', ss[0].rstrip('.'), lines, tms, tot, page[0], img(IM[n])); page[0] += 1
        if not os.path.exists(out): anim(html, tot, out)
        add(dict(name=f'ap{n}', video=out, n=nf(tot), audio=[(vox(v), lead)], trans_off=-0.3, tl=[]))
        # pillola
        R = f'R{n}'; S = f'S{n}'
        ssr, str_, dr = vstarts(R); sss, sts, ds = vstarts(S)
        r0 = 5.2; s0 = r0 + dr + 0.5; tot = s0 + ds + 1.8 + 0.3
        items = sss[1:]; tms = [s0 + x for x in sts[1:]]
        blue_clip(f'C{n}3_pillola', b_lines('Ripasso', T['titolo'], items, tms, tot, fs=40, top=300, rowh=145),
                  tot, [(snd('repaso'), 1.8), (vox(R), r0), (vox(S), s0)])
        # quiz
        tot = 4.8
        c = blue_clip(f'C{n}4_quiz', b_quiz(T['titolo'], tot), tot, [(snd('quiz'), 0.5)], trans_off=-1.6, tl=[(f'Q{n}', 0.0)])
    # glossario
    ss, st, d = vstarts('GL1')
    terms = ss[2:-1]; tms = [0.8 + x for x in st[2:-1]]
    items = []
    for s in terms:
        a, _, b = s.partition(':'); items.append(f'<span class="y">{a}</span>: {b.strip()}')
    tot = 0.8 + d + 1.5
    blue_clip('C90_glossario', b_lines('Glossario', 'Le parole della lezione', items, tms, tot, cols=2, fs=30, top=270, rowh=84, colw=860), tot, [(vox('GL1'), 0.8)], tl=[('GL', 0.0)])
    # ripasso finale
    ss, st, d = vstarts('RF1')
    heads = []; items = []; tms = []
    k = 2
    for g in range(8):
        grp = ss[k:k + 4]; k += 4
        items.append(f'<b class="y">{TOP[g]["n"]} · {TOP[g]["titolo"]}</b><br>' + ' · '.join(x.rstrip('.') for x in grp[1:]))
        tms.append(0.8 + st[2 + g * 4])
    tot = 0.8 + d + 1.5
    blue_clip('C91_ripasso', b_lines('Ripasso finale', 'Argomento per argomento', items, tms, tot, cols=2, fs=30, top=270, rowh=190, colw=860), tot, [(vox('RF1'), 0.8)], tl=[('RF', 0.0)])
    # verifica
    d = dur(vpath('VER1')); tot = 1.8 + 0.5 + d + 1.6
    blue_clip('C92_verifica', b_simple('Verifica di sbarramento', 'Verifica finale', "Dieci domande · per continuare serve almeno l'80%", tot), tot, [(snd('titolo'), 1.8), (vox('VER1'), 2.3)], tl=[('VER', 0.0)])
    # fine
    d = dur(vpath('FIN1')); tot = 1.8 + 0.6 + d + 1.2
    g = snd('finale') * 0.55
    blue_clip('C93_fine', b_simple('Fine della lezione', 'Buono studio!', None, tot), tot, [(g, 1.8), (vox('FIN1'), 2.4)])
    # sigla finale
    fs_ = f'{W}/clips/C99_sigla_fine.mp4'; fin = f'{REPO}/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
    if not os.path.exists(fs_): sh(['ffmpeg', '-v', 'error', '-y', '-i', fin, '-an', '-vf', f'fps={FPS},format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-r', str(FPS), fs_])
    add(dict(name='sigla_fine', video=fs_, n=nf(5.0), audio=[(load(fin), 0.0)], trans_off=-0.3, tl=[('SF', 0.0)]))

if __name__ == '__main__':
    build_all()
    print('clip', len(CL), 'mancanti', sorted(MISSING))
    json.dump({'missing': sorted(MISSING)}, open(f'{W}/missing.json', 'w'))
