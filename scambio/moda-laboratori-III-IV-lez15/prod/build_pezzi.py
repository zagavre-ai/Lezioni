# Costruisce i pezzi non-prof (schede, approfondimenti, mappe, ripassi, quiz, glossario, verifica, compiti)
import sys, json, os, re, random, subprocess, glob
sys.path.insert(0, '/home/user/w/prod')
import contenuti as C, voci as V, piano, test_mappa as TM
from engine import *
SU = '/home/user/Lezioni/kit/suoni'; OUT = '/home/user/w/out/np'; os.makedirs(OUT, exist_ok=True)
PROD = '/home/user/w/prod'; IMG = '/home/user/w/img'
pag = json.load(open('/home/user/w/out/pagine.json'))
ORD = ['SIG', 'C', 'D0'] + piano.ORDINE[1:-2] + ['SF'] + piano.ORDINE[-2:]
TRANS = 2.02; TAIL = 2.2
LAB = 'LABORATORI TECNOLOGICI ED ESERCITAZIONI'

def frasi(k): return re.split(r'(?<=[.!?:])\s+', C.VOCI[k].strip())
def vox(k, parts=None):
    parts = parts or frasi(k); tm, d = V.parti(k, parts); return V.path(k, ' '.join(parts)), tm, d
_l = {}
def lufs(p):
    if p in _l: return _l[p]
    r = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); _l[p] = float(m[-1]) if m else -23.0; return _l[p]
def vg(p): return round(-16 - lufs(p), 2)
def img(n):
    p = f'{IMG}/{n}.png'; return 'file://' + p if os.path.exists(p) else None
def suono(n): return f'{SU}/{n}.wav'
def head_trans(i): return ORD[i - 1][0] == 'D' or ORD[i - 1] == 'SIG'
def bed(d, out):
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"aevalsrc='0.02*sin(2*PI*220*t)+0.016*sin(2*PI*277.2*t)+0.014*sin(2*PI*330*t)':d={d:.2f}:s=48000", '-af', 'tremolo=f=0.3:d=0.3,afade=t=in:d=0.5,afade=t=out:st=%.2f:d=0.5' % max(0, d - 0.5), '-ac', '2', out]); return out

def chiudi(pid, params, html, dur, audio, extra=None):
    mp = f'{OUT}/{pid}_v.mp4'; wv = f'{OUT}/{pid}.wav'
    with Browser() as br: render_scene(br, f'{PROD}/{html}', params, dur, mp, f'{OUT}/tmp_{pid}')
    mix(audio, wv, dur); mux(mp, wv, f'{OUT}/{pid}.mp4')
    json.dump(dict(dur=dur, P=params, **(extra or {})), open(f'{OUT}/{pid}.json', 'w'), ensure_ascii=False)
    print(pid, round(dur, 1), flush=True)

def shift(tm, h): return [[a + h, b + h] for a, b in tm]

def build(pid):
    i = ORD.index(pid); h = 2.2 if head_trans(i) else 0.3; nxt = ORD[i + 1] if i + 1 < len(ORD) else None
    au = []; P = {'pagina': pag.get(pid, 1)}
    if head_trans(i): au.append((suono('trans'), 0.0, 0))
    def fin(dur):  # trans in fondo
        au.append((suono('trans'), dur - TRANS - 0.1, 0))
    if pid == 'C':
        w, tm, d = vox('BENVENUTO'); dur = h + d + TAIL
        P.update(titolo=C.TITOLO, sotto=C.MATERIA + '\n' + '\n'.join(f'{k+1}. {a[0]}' for k, a in enumerate(C.ARG)), img=img('IMG_COPERTINA'))
        au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'cover.html', dur, au)
    elif pid == 'A':
        w, tm, d = vox('ARGOMENTI'); dur = h + d + TAIL; tm = shift(tm, h)
        items = [dict(html=f'<b>{k+1}</b> · {a[0]}', t0=tm[2 * k + 1][0], t1=tm[2 * k + 2][1]) for k, a in enumerate(C.ARG)]
        P.update(label=LAB, titolo='In questa lezione', tag='ARGOMENTI', pagine=[dict(t0=0.3, t1=dur + 1, items=items, y0=300, gap=26)])
        au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'dark.html', dur, au)
    elif pid[0] == 'T':
        n = int(pid[1]); dur = 0.5 + 2.72 + 0.1 + TRANS + 0.2
        P.update(num=f'ARGOMENTO {n}', titolo=C.ARG[n - 1][0])
        au += [(suono('titolo'), 0.5, 0), (suono('trans'), 0.5 + 2.72 + 0.1, 0)]; chiudi(pid, P, 'titolo.html', dur, au)
    elif pid[0] == 'I':
        n = int(pid[1]); k = 'APPROF%d' % n; w, tm, d = vox(k); tm = shift(tm, h); end = h + d
        au += [(w, h, vg(w))]
        if nxt and nxt[0] == 'D':
            w2, _, d2 = vox('TORNA'); au.append((w2, end + 0.4, vg(w2))); end += 0.4 + d2
        dur = end + TAIL; fin(dur)
        CAP = {1: ['', 'Consumo netto: lunghezza netta del piazzamento (A)', '+ margini di sicurezza (B)', '3 cm all’inizio · 3 cm alla fine', 'Difettosità: 3-5% (C)', 'B + A + B + C', 'Tessuto da ordinare'],
               2: ['', 'Stesura a zig-zag: andata e ritorno ininterrotti', 'Veloce ed economica', 'Il tessuto cambia verso a ogni strato', 'Stesura tagliata in testata: un taglio a ogni strato', 'Il carrello torna a vuoto al punto di partenza', 'Rispetta il verso del tessuto'],
               3: ['', 'Foglio di polietilene sul materasso', 'Si aspira l’aria: sottovuoto', 'Taglio stabile e preciso', 'Piazzamento digitale dal videoterminale', 'Lama alternativa: fino a circa 6-7 cm di spessore', 'Testa di taglio', 'Taglia e controlla la lavorazione'],
               4: ['', 'Numerazione dei pezzi', 'Etichetta: modello, colore, strato, taglia, cliente', 'Pezzo più ampio come base', 'Legatura manuale con scarti o cimose', 'Reggettatrice: nastro saldato a caldo', 'Sacchi di nylon trasparente']}[n]
        anim = {1: 'consumo', 2: 'stesura', 3: 'taglio', 4: 'pacco'}[n]
        P.update(label='APPROFONDIMENTO · ' + C.ARG[n - 1][0].upper(), domanda=frasi(k)[0], anim=anim, parti=[[a, b] for a, b in tm], cap=CAP, img=img('IMG_A%d_%s' % (n, ['commessa', 'materasso', 'taglio', 'pacco'][n - 1])))
        chiudi(pid, P, 'approf.html', dur, au)
    elif pid[0] == 'M' and pid != 'MF':
        n = int(pid[1]); k = 'MAPPA%d' % n; parts = [x[4] for x in C.MAPPE[n - 1]['nodi']]
        w, tm, d = vox(k, parts); tm = shift(tm, h); dur = h + d + 4.0
        P = TM.params_mappa(n - 1, pag[pid], [tuple(x) for x in tm]); au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'mappa.html', dur, au)
    elif pid == 'MF':
        parts = frasi('MAPPA_FIN'); w, tm, d = vox('MAPPA_FIN', parts); tm = shift(tm, h); dur = h + d + 4.0
        nodi = [dict(id='C', tipo='c', righe=['Stesura e taglio'], padre=None, x=700, y=250, w=520, cols=1, bot=False, free=False, t0=tm[0][0], t1=tm[0][1])]
        pos = [(60, 'H1'), (540, 'H2'), (1020, 'H3'), (1480, 'H4')]
        tt = [tm[1], tm[1], tm[2], tm[3]]
        for j, (x, idn) in enumerate(pos):
            t0, t1 = tt[j]
            if j == 1: t0 = (tm[1][0] + tm[1][1]) / 2 + 0.3
            nodi.append(dict(id=idn, tipo='s', righe=[C.ARG[j][0]], padre='C' if j == 0 else pos[j - 1][1], x=x, y=620, w=380, cols=1, bot=False, free=False, t0=t0, t1=t1))
        P = dict(label='MAPPA · LA LEZIONE', domanda='Come si passa dalla commessa di taglio al pacco finale per la confezione?', nodi=nodi, pagina=pag[pid])
        au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'mappa.html', dur, au)
    elif pid[0] == 'R' and pid != 'RF':
        n = int(pid[1]); k = 'RIPASSO%d' % n; w, tm, d = vox(k, C.PILLOLE[n - 1]); t0 = h + 0.2 + 3.32 + 0.3; tm = shift(tm, t0); dur = t0 + d + 1.0 + TAIL
        items = [dict(html=('<b>%s</b>' % (r.split(':')[0] + ':') + r[len(r.split(':')[0]) + 1:]) if ':' in r and len(r.split(':')[0]) < 30 else r, t0=tm[j][0], t1=tm[j][1]) for j, r in enumerate(C.PILLOLE[n - 1])]
        P.update(label=LAB, titolo='Per ripassare', tag='RIPASSO · ' + C.ARG[n - 1][0].upper(), pagine=[dict(t0=0.3, t1=dur + 1, items=items, y0=260, gap=20)])
        au += [(suono('repaso'), h + 0.2, 0), (w, t0, vg(w))]; fin(dur); chiudi(pid, P, 'dark.html', dur, au)
    elif pid[0] == 'Q' or pid == 'V':
        ver = pid == 'V'
        if ver:
            import openpyxl
            ws = openpyxl.load_workbook(glob.glob('/home/user/w/mat/Lezione 15/*.xlsx')[0]).active
            rows = [r for r in list(ws.iter_rows(values_only=True))[1:] if r[0]]; rnd = random.Random(15); QQ = []; fix = []
            for r in rows:
                tx = [str(x).strip() for x in r if x]
                for j, x in enumerate(tx):
                    if 'prodottii' in x: fix.append((x, x.replace('prodottii', 'prodotti'))); tx[j] = x.replace('prodottii', 'prodotti')
                opz = tx[1:]; rnd.shuffle(opz); QQ.append((tx[0], opz, opz.index(tx[1])))
            w, tm, d = vox('VERIFICA_INTRO'); intro_end = 0.5 + 3.32 + 0.3; t_int = max(intro_end, 0.5 + 3.32 + 0.3 + d + 0.6)
            gap = 15.0; th = gap; vote = 0
        else:
            n = int(pid[1]); QQ = []
            for qi, q in enumerate(C.QUIZ[n - 1]):
                opz = list(q[1:]); r = (qi + n) % 3; ok = opz[0]; opz = opz[1:]; opz.insert(r, ok); QQ.append((q[0], opz, r))
            t_int = 0.5 + 3.32 + 0.4; gap = 16.5; fix = []
        dom = []; t = t_int
        for qi, (tx, opz, ok) in enumerate(QQ):
            t0 = t; t2 = t0 + gap
            t1 = t2 + 100 if ver else t0 + gap - 4.0
            dom.append(dict(testo=tx, opz=opz, ok=ok, t0=t0, t1=t1, t2=t2, pagina=pag[pid] + qi)); t = t2
        dur = t + TAIL; dom[-1]['t2'] = dur + 1
        P.update(titolo=('Verifica finale' if ver else 'Quiz · ' + C.QUIZ_TIT[int(pid[1]) - 1]), tag=('VERIFICA' if ver else 'QUIZ'), sotto=('Per superarla serve almeno l’80% di risposte corrette' if ver else 'Cinque domande: per continuare serve almeno l’80%'), domande=dom, t_intro=t_int)
        au += [(suono('quiz'), 0.5, 0), (bed(dur - t_int, f'{OUT}/bed_{pid}.wav'), t_int, -2)]
        if ver: au.append((w, 0.5 + 3.32 + 0.3, vg(w)))
        fin(dur)
        chiudi(pid, P, 'quiz.html', dur, au, dict(scatto=0.5, domande=[dict(t0=q['t0'], t2=q['t2'], ok=q['ok'], testo=q['testo'], opz=q['opz']) for q in dom], correzioni=fix))
    elif pid == 'G':
        parts = frasi('GLOSSARIO'); w, tm, d = vox('GLOSSARIO'); tm = shift(tm, h); dur = h + d + TAIL
        defs = [(parts[1 + 2 * k], parts[2 + 2 * k], tm[1 + 2 * k][0], tm[2 + 2 * k][1]) for k in range(9)]
        pg = []
        for p in range(3):
            its = [dict(html=f'<b>{a}</b> {b}', t0=t0, t1=t1) for a, b, t0, t1 in defs[3 * p:3 * p + 3]]
            s = 0.3 if p == 0 else its[0]['t0'] - 0.5
            e = dur + 1 if p == 2 else defs[3 * p + 3][2] - 0.5
            pg.append(dict(t0=s, t1=e, items=its, y0=250, gap=34))
        P.update(label=LAB, titolo='Glossario', tag='GLOSSARIO', pagine=pg); au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'dark.html', dur, au)
    elif pid == 'RF':
        parts = frasi('RIPASSO_FIN'); w, tm, d = vox('RIPASSO_FIN'); tm = shift(tm, h); dur = h + d + TAIL
        items = [dict(html=f'<b>{["Primo", "Secondo", "Terzo", "Quarto"][k]} · {C.ARG[k][0]}</b><br>{parts[2 * k + 2][0].upper() + parts[2 * k + 2][1:]}', t0=tm[2 * k + 1][0], t1=tm[2 * k + 2][1]) for k in range(4)]
        P.update(label=LAB, titolo='Ripasso finale', tag='RIPASSO', pagine=[dict(t0=0.3, t1=dur + 1, items=items, y0=230, gap=26)]); au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'dark.html', dur, au)
    elif pid == 'CPI':
        dur = 4.0; P.update(num='DA SVOLGERE', titolo='Compiti'); au = [(suono('titolo'), 0.1, 0), (suono('trans'), dur - TRANS - 0.0, 0)]; chiudi(pid, P, 'titolo.html', dur, au)
    elif pid == 'CP':
        parts = frasi('COMPITI'); w, tm, d = vox('COMPITI'); tm = shift(tm, h); dur = h + d + 1.5 + TAIL
        items = []
        for k in range(4):
            a = 1 + 3 * k; items.append(dict(html='<b>%s compito</b><br>%s' % (['Primo', 'Secondo', 'Terzo', 'Quarto'][k], C.COMPITI[k]), t0=tm[a][0], t1=tm[a + 2][1]))
        cl = dict(html='<b>Svolgi i compiti qui sotto e premi Consegna:</b><br>arrivano al docente nel tuo quaderno dei compiti.', t0=tm[13][0], t1=dur + 1)
        pg = [dict(t0=0.3, t1=items[2]['t0'] - 0.4, items=items[:2], y0=250, gap=30), dict(t0=items[2]['t0'] - 0.4, t1=cl['t0'] - 0.4, items=items[2:], y0=250, gap=30), dict(t0=cl['t0'] - 0.4, t1=dur + 1, items=[cl], y0=380, gap=30)]
        P.update(label=LAB, titolo='Compiti', tag='COMPITI', pagine=pg); au += [(w, h, vg(w))]; fin(dur); chiudi(pid, P, 'dark.html', dur, au)

if __name__ == '__main__':
    ids = sys.argv[1:] or [p for p in ORD if p[0] != 'D' and p not in ('SIG', 'SF')]
    for p in ids: build(p)
