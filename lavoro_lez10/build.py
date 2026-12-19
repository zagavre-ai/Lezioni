import sys, glob, time
from anim import *; from prof import *; from maps import MAPS, nsteps
import contenuti as C
AP = {1: [("Una caratteristica esclusiva", "Il linguaggio verbale è solo umano"), ("Gli animali usano strumenti", "ramoscelli, pietre, bastoni"), ("Creatività anche nei mammiferi", "castori: dighe · macachi: lavano le patate"),
  ("Il cervello di Homo sapiens", "non più grande: più connessioni neuronali, programmato per parlare"), ("La laringe più bassa", "modula i suoni in modo finissimo"), ("Due aree a sinistra", "Broca: produzione · Wernicke: comprensione"), ("Da 5000 a 7000 lingue", "molte, parlate da comunità ridotte, rischiano l'estinzione")],
 2: [("Fonemi", "suoni minimi, senza significato"), ("Morfemi", "gatt- + -i = gatti"), ("Parole e frasi", "morfemi + regole sintattiche"), ("Denotazione e connotazione", "dizionario ↔ sfumature soggettive"), ("Il contesto", "serve a interpretare i messaggi"), ("Due competenze", "linguistica: frasi corrette · comunicativa: uso adatto")],
 3: [("Plurilinguismo", "tre o più lingue · poliglotta"), ("Bilinguismo", "due lingue fin dalla prima infanzia"), ("Scelta culturale", "genitori di nazionalità diversa"), ("Circostanze esterne", "seconde generazioni di immigrati"), ("I vantaggi", "cognitivi · sociali · minoranze linguistiche")],
 4: [("Primi mesi", "emissioni vocali e suoni vegetativi, poi vocalizzazioni"), ("5-6 mesi: lallazione", "ba ba · ga ga"), ("12-18 mesi: olofrasi", "una parola = un'intera frase"), ("18-24 mesi: linguaggio telegrafico", "parole senza connettivi né ausiliari"), ("Entro i 3 anni", "più vocaboli · iperregolarizzazione: «aprito»"), ("Skinner", "imitazione, stimoli e rinforzi"), ("Chomsky", "programma innato: Language Acquisition Device")],
 5: [("Le afasie", "disturbi centrali · lesioni cerebrali"), ("Area di Broca", "sintassi e produzione fluida"), ("Area di Wernicke", "comprensione dei significati"), ("La balbuzie", "inceppamento nella produzione"), ("Agnosie e asemie", "riconoscere suoni o segni"), ("Deprivazione linguistica", "isolamento · carenze di cure · bambini selvaggi"), ("La vita di relazione", "indispensabile per il linguaggio")]}
GL = [("Fonema", "suono minimo, privo di significato"), ("Morfema", "unità minima dotata di significato"), ("Significato denotativo", "oggettivo, quello del dizionario"), ("Significato connotativo", "sfumature soggettive, affettive, culturali"),
  ("Competenza linguistica", "produrre e comprendere frasi corrette"), ("Competenza comunicativa", "usare il linguaggio in modo appropriato alla situazione"), ("Plurilinguismo", "tre o più lingue parlate correttamente"), ("Bilinguismo", "due lingue apprese fin dalla prima infanzia"),
  ("Lallazione", "ripetizione di sillabe: ba ba, ga ga"), ("Olofrase", "una parola = un'intera frase"), ("Linguaggio telegrafico", "parole senza connettivi né verbi ausiliari"), ("Afasia", "disturbo centrale, da lesioni cerebrali"),
  ("Balbuzie", "inceppamento nella produzione"), ("Agnosia uditiva e asemia", "incapacità di riconoscere suoni o segni"), ("Deprivazione linguistica", "condizione non organica: isolamento o carenze di cure")]
RFI = [(f"{i+1} · {a}", b) for i, (a, b) in enumerate(zip(C.ARG, ["specificità umana: laringe e cervello", "fonemi, morfemi, parole, frasi; denotazione e connotazione", "bilinguismo e plurilinguismo: vantaggi", "tappe dello sviluppo; Skinner e Chomsky", "afasie, balbuzie, agnosie, deprivazione"]))]
OFF = 0.7
seq = []; TL = []; PH = {}
def stamp(names): return '|'.join(f'{n}:{os.path.getsize(f"{VOX}/{n}.wav") if os.path.exists(f"{VOX}/{n}.wav") else 0}' for n in names)
def P(name, builder, voices=()):
    f = f'{PZ}/{len(seq):03d}_{name}.mp4'; mk = f + '.ok'; st = stamp(voices) + '|' + os.environ.get('V', '')
    if not (os.path.exists(mk) and open(mk).read() == st and os.path.exists(f)):
        t = time.time(); builder(f); open(mk, 'w').write(st); print('pezzo', name, round(time.time() - t, 1), 's', flush=True)
    seq.append((name, f)); return f
def vc(n): return voce(n, C.VOCI[n])
def bridge():
    P('ponte', lambda f: ponte(f))
def sigla_piece(src, f):
    sh(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', 'scale=1920:1080,fps=30,format=yuv420p', '-map', '0:v'] + VENCV[:-1] + [f, '-map', '0:a', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', f[:-4] + '.wav'])
def build():
    # 1 sigla
    P('sigla', lambda f: sigla_piece(f'{W}/sigla.mp4', f)); bridge()
    # 2 copertina + benvenuto Kore (senza riquadro del prof)
    w0, d0, s0 = vc('A0_BENVENUTO'); cv = f'{IMG}/cover0.png'; cover(cv, C.TITOLO, C.ARG, False)
    P('copertina', lambda f: pezzo_bianco(f, [(cv, d0 + OFF + 1.0)], [(w0, OFF, 0)], d0 + OFF + 1.0), ['A0_BENVENUTO']); bridge()
    # 3 introduzione del prof sopra la copertina (riquadro solo ora)
    cv2 = f'{IMG}/cover1.png'; cover(cv2, C.TITOLO, C.ARG, True)
    def intro(f):
        ivs = tagli_scena(*scene.INTRO); tot = sum(y - x for x, y in ivs); bg = f + '.bg.mp4'; stati_a_video([(cv2, tot)], bg); render_prof(ivs, bg, tot, f)
    P('intro_prof', intro); bridge()
    # 4 elenco argomenti
    w1, d1, s1 = vc('A1_ARGOMENTI')
    def arg(f):
        st = []
        for i in range(len(s1)):
            p = f'{IMG}/arg_{i}.png'; elenco_argomenti(p, C.ARG, None if i == 0 else i - 1)
            e = s1[i + 1] if i + 1 < len(s1) else d1 + 0.5
            st.append((p, e - s1[i] + (OFF if i == 0 else 0) + (1.0 if i == len(s1) - 1 else 0)))
        pezzo_bianco(f, st, [(w1, OFF, 0)], sum(d for _, d in st))
    P('argomenti', arg, ['A1_ARGOMENTI'])
    nq = len(C.ARG)
    for a in range(1, nq + 1):
        bridge(); TL.append((f'T{a}', len(seq)))
        # titolo con jingle
        def tit(f, a=a):
            p = f'{IMG}/tit_{a}.png'; scheda_titolo(p, a, nq, C.ARG[a - 1]); pezzo_blu(f, [(p, 3.8)], [(SND + '/titolo.wav', 0.3, 0)], 3.8)
        P(f'titolo{a}', tit); bridge()
        TL.append((f'D{a}', len(seq)))
        P(f'prof{a}', lambda f, a=a: pezzo_prof(a, f, '')); bridge()
        # approfondimento
        n = f'AP{a}'; w, d, st = vc(n); steps = AP[a]
        def ap(f, n=n, w=w, d=d, st=st, steps=steps, a=a):
            L = []
            for k in range(len(steps)):
                p = f'{IMG}/ap{a}_{k}.png'; scheda_approf(p, C.ARG[a - 1], steps, k, a)
                t0 = 0 if k == 0 else st[k] + OFF; t1 = (st[k + 1] + OFF) if k + 1 < len(steps) else d + OFF + 1.0
                L.append((p, t1 - t0))
            pezzo_blu(f, L, [(w, OFF, 0)], sum(x for _, x in L))
        TL.append((f'A{a}', len(seq))); P(f'approf{a}', ap, [n]); bridge()
        # mappa (se c'è)
        mk = {1: 'M1', 2: 'M2', 4: 'M4', 5: 'M5'}.get(a)
        if mk:
            w, d, st = vc(mk); t_, root = MAPS[mk]; ns = nsteps(root)
            def mp(f, mk=mk, w=w, d=d, st=st, t_=t_, root=root, ns=ns):
                L = []; p = f'{IMG}/{mk}_-1.png'; mappa(p, t_, root, -1)
                L.append((p, OFF + st[0]))
                for k in range(ns):
                    p = f'{IMG}/{mk}_{k}.png'; mappa(p, t_, root, k)
                    e = (st[k + 1] if k + 1 < len(st) and k + 1 < ns else d + 0.4); L.append((p, e - st[k]))
                pf = f'{IMG}/{mk}_fin.png'; mappa(pf, t_, root, 99); L.append((pf, 4.0))
                tot = sum(x for _, x in L)
                pezzo_bianco(f, L, [(w, OFF, 0), (SND + '/repaso.wav', tot - 4.0, -9)], tot)
            TL.append((f'M{a}', len(seq))); P(f'mappa{a}', mp, [mk]); bridge()
        # pillola
        n = f'R{a}'; w, d, st = vc(n); righe = C.VOCI[n]
        def pil(f, n=n, w=w, d=d, st=st, righe=righe, a=a):
            L = []; p = f'{IMG}/pil{a}_h.png'; scheda_pillola(p, C.ARG[a - 1], righe, -1); L.append((p, 1.3 + st[0]))
            for k in range(len(righe)):
                p = f'{IMG}/pil{a}_{k}.png'; scheda_pillola(p, C.ARG[a - 1], righe, k)
                e = st[k + 1] if k + 1 < len(st) else d + 0.9; L.append((p, e - st[k]))
            pezzo_blu(f, L, [(SND + '/repaso.wav', 0, -4), (w, 1.3, 0)], sum(x for _, x in L))
        TL.append((f'R{a}', len(seq))); P(f'pillola{a}', pil, [n]); bridge()
        # quiz
        def qz(f, a=a):
            p = f'{IMG}/quiz_{a}.png'; scheda_quiz(p, a, C.ARG[a - 1]); pezzo_blu(f, [(p, 4.2)], [(SND + '/quiz.wav', 0.5, 0)], 4.2)
        TL.append((f'Q{a}', len(seq))); P(f'quiz{a}', qz)
    # fine
    bridge(); w, d, st = vc('GLOSS')
    def gl(f):
        L = []
        for k in range(len(GL)):
            p = f'{IMG}/gl_{k}.png'; scheda_approf(p, 'Parole da ricordare', GL, k, 0, 'GLOSSARIO · ')
            t0 = 0 if k == 0 else st[k] + OFF; t1 = (st[k + 1] + OFF) if k + 1 < len(GL) else d + OFF + 1.0; L.append((p, t1 - t0))
        pezzo_blu(f, L, [(w, OFF, 0)], sum(x for _, x in L))
    TL.append(('GL', len(seq))); P('glossario', gl, ['GLOSS']); bridge()
    w, d, st = vc('RF')
    def rf(f):
        L = []; p = f'{IMG}/rf_h.png'; scheda_elenco(p, 'RIPASSO FINALE', 'Riepilogo', RFI, -1); L.append((p, OFF + st[1]))
        for k in range(len(RFI)):
            p = f'{IMG}/rf_{k}.png'; scheda_elenco(p, 'RIPASSO FINALE', 'Riepilogo', RFI, k)
            e = st[k + 2] if k + 2 < len(st) else d + 1.0; L.append((p, e - st[k + 1]))
        pezzo_blu(f, L, [(w, OFF, 0)], sum(x for _, x in L))
    TL.append(('RF', len(seq))); P('ripasso_finale', rf, ['RF']); bridge()
    w, d, st = vc('MF'); t_, root = MAPS['MF']; ns = nsteps(root)
    def mf(f):
        L = []; p = f'{IMG}/MF_-1.png'; mappa(p, t_, root, -1); L.append((p, OFF + st[0]))
        for k in range(ns):
            p = f'{IMG}/MF_{k}.png'; mappa(p, t_, root, k); e = (st[k + 1] if k + 1 < len(st) and k + 1 < ns else d + 0.4); L.append((p, e - st[k]))
        pf = f'{IMG}/MF_fin.png'; mappa(pf, t_, root, 99); L.append((pf, 4.0)); tot = sum(x for _, x in L)
        pezzo_bianco(f, L, [(w, OFF, 0), (SND + '/repaso.wav', tot - 4.0, -9)], tot)
    TL.append(('MF', len(seq))); P('mappa_finale', mf, ['MF']); bridge()
    # verifica di sbarramento
    w, d, st = vc('VERIFICA')
    def vi(f):
        p = f'{IMG}/ver_i.png'; scheda_semplice(p, 'VERIFICA DI SBARRAMENTO', 'Verifica finale', '', 'Per proseguire serve almeno l\'80% di risposte esatte.'); tot = d + OFF + 1.0
        pezzo_blu(f, [(p, tot)], [(w, OFF, 0)], tot)
    P('verifica_intro', vi, ['VERIFICA']); bridge()
    def vq(f):
        p = f'{IMG}/ver_q.png'; scheda_quiz(p, 0, 'Verifica finale', 10); pezzo_blu(f, [(p, 4.2)], [(SND + '/quiz.wav', 0.5, 0)], 4.2)
    TL.append(('V', len(seq))); P('verifica', vq); bridge()
    # sigla finale con avviso dei diritti
    P('sigla_finale', lambda f: sigla_piece(KIT + '/sigle/Sigla_finale_5s_con_avviso_diritti.mp4', f)); bridge()
    def ci(f):
        p = f'{IMG}/comp_i.png'; scheda_semplice(p, 'DA FARE A CASA', 'Compiti'); pezzo_blu(f, [(p, 3.6)], [(SND + '/titolo.wav', 0.3, 0)], 3.6)
    TL.append(('COMPITI', len(seq))); P('compiti_intro', ci); bridge()
    w, d, st = vc('COMPITI'); CP = C.COMPITI[:4]
    def cp(f):
        L = []
        for k in range(5):
            p = f'{IMG}/comp_{k}.png'; scheda_compiti(p, CP, k if k < 4 else 99)
            t0 = 0 if k == 0 else st[k] + OFF; t1 = (st[k + 1] + OFF) if k + 1 < 5 else d + OFF + 1.5; L.append((p, t1 - t0))
        pezzo_blu(f, L, [(w, OFF, 0)], sum(x for _, x in L))
    P('compiti', cp, ['COMPITI'])
def assembla(outdir):
    os.makedirs(outdir, exist_ok=True); t = 0; tl = []; names = dict((i, n) for n, i in TL)
    lst = ''; lw = ''
    for i, (n, f) in enumerate(seq):
        d = dur(f); tl.append([n, round(t, 3), round(d, 3)]); t += d
        lst += f"file '{f}'\n"; lw += f"file '{f[:-4]}.wav'\n"
    open(f'{outdir}/lista_v.txt', 'w').write(lst); open(f'{outdir}/lista_a.txt', 'w').write(lw)
    return tl
if __name__ == '__main__':
    build()
    print('pezzi', len(seq), 'segnaposto:', sorted(SEGNAPOSTO))
