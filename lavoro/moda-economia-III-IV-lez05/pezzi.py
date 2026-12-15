# -*- coding: utf-8 -*-
from lib import *
from PIL import Image, ImageDraw, ImageFilter
TL = []   # timeline [nome, inizio, durata] riempita dal montaggio finale
# ---------- sfondo blu animato (una volta) ----------
def blue_bg():
    p = W + '/blue.mp4'
    if not os.path.exists(p):
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'gradients=s=1920x1080:c0=0B1530:c1=1E4DA8:c2=0B1530:c3=2060AF:nb_colors=4:speed=0.012:rate=30:d=100',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', p])
    return p
# ---------- guadagni ----------
def jgain(f, target=-20):
    j = f'{W}/jg_{os.path.basename(f)}.json'
    if os.path.exists(j): return json.load(open(j))['g']
    i, _ = lufs(f); g = target - i; json.dump({'g': g}, open(j, 'w')); return g
def vgain(n):
    if not vreal(n): return 0.0
    j = f'{W}/vg_{n}.json'
    if os.path.exists(j): return json.load(open(j))['g']
    i, _ = lufs(vwav(n)); g = -16 - i; json.dump({'g': g}, open(j, 'w')); return g
def A_v(n, at): return (vwav(n), at, vgain(n), None)
def A_j(name, at, db=None, d=None): 
    f = f'{SND}/{name}.wav'; return (f, at, jgain(f) if db is None else db, d)
def audio_graph(items, first, total):
    ins = []; fl = []
    for k, (p, at, db, d) in enumerate(items):
        ins += ['-i', p]; i = first + k; L = d or dur(p); ms = int(at * 1000)
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo" + (f",atrim=0:{d}" if d else "") +
                  f",afade=t=in:d=0.03,afade=t=out:st={max(0, L-0.05):.3f}:d=0.05,volume={db:.2f}dB,adelay={ms}|{ms}[x{k}]")
    n = len(items)
    fl.append("".join(f"[x{k}]" for k in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,apad,atrim=0:{total:.3f},alimiter=limit=0.89[aa]")
    return ins, ";".join(fl)
def fade_v(lbl, total, color, out='vo', fin=True):
    return f"[{lbl}]" + (f"fade=t=in:d={FADE}:color={color}," if fin else "") + f"fade=t=out:st={total-FADE:.3f}:d={FADE}:color={color},format=yuv420p[{out}]"
def states_to_list(states, name):
    lst = f'{W}/l_{name}.txt'; stills_list(states, lst); return lst
def fit(states, total):
    tf = fr(total); cur = sum(n for _, n in states)
    states[-1] = (states[-1][0], states[-1][1] + tf - cur); return states
# ---------- pannello e immagini ----------
def panel(x, y, w, h, name):
    p = f'{W}/{name}.png'
    if os.path.exists(p): return p
    im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); sh_ = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh_).rounded_rectangle((x + 4, y + 10, x + w + 4, y + h + 10), 28, fill=(60, 70, 100, 80)); sh_ = sh_.filter(ImageFilter.GaussianBlur(12))
    im = Image.alpha_composite(im, sh_); ImageDraw.Draw(im).rounded_rectangle((x, y, x + w, y + h), 28, fill=(255, 255, 255, 255))
    im.save(p); return p
def img_path(nome):
    """acquerello della master (img/NOME.png) oppure segnaposto"""
    for d in (f'{W}/../img', f'{W}/img'):
        if os.path.exists(f'{d}/{nome}.png'): return f'{d}/{nome}.png', True
    p = f'{W}/ph_{nome}.png'
    if not os.path.exists(p):
        im = Image.new('RGB', (1024, 1024), (252, 248, 242)); d = ImageDraw.Draw(im)
        for i, c in enumerate([(250, 190, 160), (150, 190, 240), (170, 225, 190)]): d.ellipse((120 + i * 160, 200 + i * 90, 620 + i * 160, 700 + i * 90), fill=c)
        im = im.filter(ImageFilter.GaussianBlur(25)); im.save(p)
    return p, False
# ---------- pezzo generico: sfondo + (immagine) + livello di stati ----------
def render_states(prefix, items):
    """items = [(html, key)] -> png; ritorna lista png"""
    jobs = []; pngs = []
    os.makedirs(W + '/st', exist_ok=True)
    for h, key in items:
        png = f'{W}/st/{prefix}_{key}.png'; jobs.append(dict(html=wr(f'{prefix}_{key}', h), png=png, transp=h.find("class=''")<0 and True)); pngs.append(png)
    return jobs, pngs
def seq_states(events, total, mk):
    """events = [(t, args...)] ordinati; mk(args)-> (html,key). Ritorna stati [(png,frames)] e lavori"""
    jobs = []; states = []; os.makedirs(W + '/st', exist_ok=True)
    for k, ev in enumerate(events):
        t = ev[0]; tn = events[k + 1][0] if k + 1 < len(events) else total
        n = fr(tn) - fr(t)
        if n <= 0: continue
        h, key, transp = mk(*ev[1:])
        png = f'{W}/st/{key}.png'; jobs.append(dict(html=wr(key, h), png=png, transp=transp)); states.append((png, n))
    shots(jobs); return states
def ramp(t, i, ev_extra=()):
    """3 eventi di comparsa (alpha .33 .7 1)"""
    return [(t, i, .33) + tuple(ev_extra), (t + .07, i, .7) + tuple(ev_extra), (t + .14, i, 1.0) + tuple(ev_extra)]

def run_piece(outp, cmd_inputs, fc, total, audio_items=None, a_first=0):
    """cmd_inputs: lista argomenti ffmpeg di ingressi video; fc filtro (deve produrre [vo]); audio_items -> [aa]"""
    ins_a, fa = ([], None)
    if audio_items: ins_a, fa = audio_graph(audio_items, a_first, total)
    full = fc + (";" + fa if fa else "")
    cmd = ['ffmpeg', '-v', 'error', '-y'] + cmd_inputs + ins_a + ['-filter_complex', full, '-map', '[vo]'] + (['-map', '[aa]'] if fa else []) + ['-t', f'{total:.3f}'] + ENC + [outp]
    sh(cmd); return outp
def blue_piece(name, total, states, audio, off=0, fade_in=True, img=None):
    outp = f'{W}/p_{name}.mkv'
    if os.path.exists(outp): return outp
    lst = states_to_list(fit(states, total), name)
    ci = ['-ss', str(off), '-t', f'{total:.3f}', '-i', blue_bg(), '-f', 'concat', '-safe', '0', '-i', lst]
    if img:
        pn, ip, (x, y, w, h) = img
        ci += ['-i', pn, '-loop', '1', '-framerate', '30', '-t', f'{total:.3f}', '-i', ip]
        fc = (f"[3:v]scale={w}:{h}:force_original_aspect_ratio=decrease,zoompan=z='min(1.15,1+0.0005*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps=30,format=rgba[im];"
              f"[0:v][2:v]overlay=0:0:format=auto[b1];[b1][im]overlay={x}:{y}:format=auto[b2];[b2][1:v]overlay=0:0:format=auto,fps=30[ov];")
        ai = 4
    else:
        fc = "[0:v][1:v]overlay=0:0:format=auto,fps=30[ov];"; ai = 2
    fc += fade_v('ov', total, '0x0B1530', fin=fade_in)
    return run_piece(outp, ci, fc, total, audio, ai)
# ---- scheda titolo
def p_titolo(k):
    argt = [a[1] for a in ARGOMENTI if a[0] == k][0]; total = 5.0
    st = seq_states([(0, argt)], total, lambda a: (hh.scheda_titolo(a), f'titolo_{k}', True))
    return blue_piece(f'titolo{k}', total, st, [A_j('titolo', 0.5)], off=3 * k)
# ---- quiz
def p_quiz(k):
    argt = [a[1] for a in ARGOMENTI if a[0] == k][0]; total = 5.0
    st = seq_states([(0, argt)], total, lambda a: (hh.scheda_semplice("QUIZ", a, "Cinque domande · per continuare serve almeno l'80%"), f'quiz_{k}', True))
    return blue_piece(f'quiz{k}', total, st, [A_j('quiz', 0.5)], off=3 * k + 1)
# ---- pillola
def p_pillola(k):
    argt = [a[1] for a in ARGOMENTI if a[0] == k][0]; n = f'P{k}_PILLOLA'
    righe = PILLOLE[k]; vrighe = list(righe)
    for a, b in PILLOLE_VOCE_SOSTITUZIONI.get(k, []): vrighe = [r.replace(a, b) for r in vrighe]
    vrighe = [r.replace("CVP,", "CVP, cioè ciclo di vita del prodotto,") for r in vrighe]
    V0 = 2.6; vd = vdur(n); total = V0 + vd + 1.5
    tl = [V0 + t for t in vlines(n, vrighe)]
    ev = [(0.0, -1, 1.0)]
    for i, t in enumerate(tl):
        t0 = max(t, 0.5) - 0.05; ev += [(t0, i, .33), (t0 + .07, i, .7), (t0 + .14, i, 1.0)]
    st = seq_states(ev, total, lambda att, al: (hh.scheda_lista("RIPASSO", argt, righe, att, att + 1, alpha=al, size=46), f'pill{k}_{att}_{int(al*100)}', True))
    return blue_piece(f'pill{k}', total, st, [A_j('repaso', 0.5), A_v(n, V0)], off=3 * k + 2)
# ---- approfondimento
APCHIPS = {
1: ("Prodotto: i tre livelli", [("Il primo è il prodotto essenziale", "Prodotto essenziale: l'utilità, il beneficio di base"), ("Il secondo è il prodotto effettivo", "Prodotto effettivo: il beneficio più design, confezione, marca e qualità"), ("Il terzo è il prodotto aumentato", "Prodotto aumentato: in più garanzia, assistenza post vendita e consegna"), ("E quando compriamo", "Grocery: poco costosi e frequenti. Non grocery: più costosi, si confrontano le marche")]),
2: ("L'armadio dell'azienda", [("Un item", "Item: versione precisa di un prodotto, con taglia, colore e codice"), ("Più prodotti che soddisfano", "Linea di prodotti: stesso bisogno o stesso livello di prezzo"), ("Tutte le linee insieme", "Product mix: gamma, assortimento, portafoglio prodotti"), ("L'ampiezza conta", "Ampiezza, lunghezza e profondità: tre modi di guardare l'assortimento")]),
3: ("Un capo, due anime", [("Il capo d'abbigliamento ha", "Natura ibrida: funzione pratica e fattori sociali e personali"), ("Per orientarsi", "Tre classificazioni: utilizzatore, stile, occasioni d'uso"), ("Lo stile può essere", "Stile formale o classico, oppure informale o casual"), ("E il gruppo Armani", "Giorgio Armani, Emporio Armani e Armani Exchange: tre linee per tre pubblici")]),
4: ("Lanciare una collezione", [("Nella previsione", "Previsione: che cosa vale per il consumatore"), ("Nella progettazione", "Progettazione: vincoli economici contro creatività"), ("Nella comunicazione", "Comunicazione: il giudizio arriva dopo l'acquisto e l'uso"), ("Il percorso va", "Dall'ideazione all'industrializzazione: sette passaggi, dal posizionamento alla prototipazione")]),
5: ("Quanto vive un prodotto?", [("Si parte dall'introduzione", "Introduzione: vendite modeste, profitti esigui"), ("Poi lo sviluppo", "Sviluppo, maturità, declino"), ("Ma c'è una via d'uscita", "Rivitalizzazione: restyling o riposizionamento"), ("Nella moda il ciclo", "Normale: circa 2 stagioni. Breve. Lungo")]),
6: ("Che cosa rende riconoscibile una marca?", [("Il marchio è la sua veste", "Marchio: concept, nome, payoff, logotipo, font, simbolo, colori"), ("E i colori parlano", "Rosso: passione ed energia. Bianco: purezza. Nero: formalità. Verde: natura"), ("Pensa a Nike", "Nike: coraggio e vittoria, Just do it, swoosh (1971)"), ("E Hermès", "Hermès, 1945: scatole arancioni per la scarsità di cartone beige")]),
7: ("Perché alcuni marchi valgono di più?", [("Entra in gioco la brand equity", "Brand equity: preferenza, fedeltà e consenso del consumatore"), ("Il valore di un brand si costruisce", "Differenziazione, rilevanza, conoscenza, stima"), ("E chi mette la firma", "Marca del produttore e marca commerciale (private label)")]),
8: ("Due marchi, un solo prodotto", [("Quando due marchi", "Co-branding: due o più marchi per un unico prodotto"), ("Perché farlo", "Brand equity reciproca, meno rischi, nuovi segmenti"), ("Gli esempi", "DSquared2 e K-Way, Armani e Samsung, Pinko e Citroën"), ("E la forza di un simbolo", "Lacoste: il coccodrillo ideato nel 1927")]),
}
def p_approf(k):
    outp = f'{W}/p_approf{k}.mkv'
    if os.path.exists(outp): return outp
    n = f'A{k}_APPROF'; tit, ch = APCHIPS[k]; V0 = 1.0; vd = vdur(n); total = V0 + vd + 1.2
    full = VOCI[n]; chips = [c for _, c in ch]
    tl = []
    for anc, _ in ch:
        i = full.find(anc); assert i >= 0, (k, anc)
        tl.append(V0 + vtime(n, i / len(full)))
    ev = [(0.0, -1, 1.0)]
    for i, t in enumerate(tl):
        t0 = max(t, 0.6) - 0.05; ev += [(t0, i, .33), (t0 + .07, i, .7), (t0 + .14, i, 1.0)]
    st = seq_states(ev, total, lambda att, al: (hh.approf_layer(tit, chips, att + 1, att, al), f'ap{k}_{att}_{int(al*100)}', True))
    lst = states_to_list(fit(st, total), f'approf{k}')
    ip, real = img_path(IMGS[k])
    pn = panel(40, 130, 920, 900, 'pan_ap')
    nf = fr(total)
    ci = ['-f', 'lavfi', '-i', f'color=white:s=1920x1080:r=30:d={total:.3f}', '-i', pn, '-loop', '1', '-framerate', '30', '-t', f'{total:.3f}', '-i', ip, '-f', 'concat', '-safe', '0', '-i', lst]
    fc = (f"[2:v]scale=1600:1600:force_original_aspect_ratio=decrease,zoompan=z='min(1.18,1+0.0006*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=860x860:fps=30,format=rgba[im];"
          f"[0:v][1:v]overlay=0:0:format=auto[b1];[b1][im]overlay=60:150:format=auto[b2];[b2][3:v]overlay=0:0:format=auto[b3];"
          f"[b3]drawtext=text='':x=0:y=0[b4];" )
    fc = fc.replace("[b3]drawtext=text='':x=0:y=0[b4];", "[b3]null[b4];")
    fc += fade_v('b4', total, 'white')
    return run_piece(outp, ci, fc, total, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], 4)
IMGS = {k: f"IMG_A{k}_" + {1: "livelli", 2: "assortimento", 3: "stili", 4: "collezione", 5: "ciclo", 6: "marchio", 7: "equity", 8: "cobranding"}[k] for k in range(1, 9)}
# ---- mappa
def p_mappa(k):
    outp = f'{W}/p_mappa{k}.mkv'
    if os.path.exists(outp): return outp
    n = f'M{k}_MAPPA'; m = MAPPE[k]; V0 = 1.0; vd = vdur(n); total = V0 + vd + 0.1 + 3.9
    pezzi = mappa_nodi(k); tl = [V0 + t for t in vlines(n, pezzi)]
    nn = len(pezzi); ev = [(0.0, 0, -1)]
    for i, t in enumerate(tl):
        ev.append((max(t, 0.5) - 0.1 if i else max(t, 0.5) - 0.1, i + 1, i))
    ev.append((V0 + vd + 0.1, nn, -1))
    path = wr(f'map{k}', hh.map_html(m)); jobs = []; states = []
    for j, e in enumerate(ev):
        t, nv, ac = e; tn = ev[j + 1][0] if j + 1 < len(ev) else total
        nf = fr(tn) - fr(t)
        if nf <= 0: continue
        png = f'{W}/st/map{k}_{nv}_{ac}.png'; jobs.append(dict(html=path, png=png, js=f'setState({nv},{ac})')); states.append((png, nf))
    shots(jobs)
    lst = states_to_list(fit(states, total), f'mappa{k}')
    ci = ['-f', 'concat', '-safe', '0', '-i', lst]
    fc = "[0:v]fps=30[b];" + fade_v('b', total, 'white')
    return run_piece(outp, ci, fc, total, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], 1)

def reenc(src, name, fin=False):
    p = f'{W}/p_{name}.mkv'
    if not os.path.exists(p):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'fps=30,format=yuv420p', '-af', 'aresample=48000,aformat=channel_layouts=stereo'] + ENC + [p])
    return p
SIGLA = '/home/user/w/scambio/caputi/sigle/Sigla_Economia_marketing_moda_15s.mp4'
SIGLA_F = '/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def p_sigla(): return reenc(SIGLA, 'sigla')
def p_sigla_fin(): return reenc(SIGLA_F, 'siglafin')
def p_copertina():
    n = 'BENVENUTO'; V0 = 1.0; vd = vdur(n); total = V0 + vd + 2.0
    tit = [a[1] for a in ARGOMENTI]; ev = [(0.0, 0)]
    for i in range(8): ev.append((V0 + 0.8 + i * (vd - 1.5) / 8, i + 1))
    st = seq_states(ev, total, lambda nv: (hh.copertina(tit, nv), f'cop_{nv}', True))
    ip, real = img_path('IMG_COPERTINA'); pn = panel(1040, 110, 800, 860, 'pan_cop')
    return blue_piece('copertina', total, st, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], off=0, img=(pn, ip, (1070, 140, 740, 800)))
def sentences(text):
    return re.split(r'(?<=\.) (?=[A-ZÈ])', text)
def p_glossario():
    n = 'GLOSSARIO'; V0 = 1.0; vd = vdur(n); total = V0 + vd + 1.5
    full = VOCI[n]; ss = sentences(full)[1:]
    ent = [tuple(s.split(': ', 1)) for s in ss]
    pages = [ent[0:4], ent[4:7], ent[7:10], ent[10:13]]
    ev = [(0.0, 0, -1, 1.0)]; pos = 0
    for pi, pg in enumerate(pages):
        for ei, (t, d) in enumerate(pg):
            i = full.find(t + ':', 0); tt = V0 + vtime(n, i / len(full)); t0 = max(tt, 0.5) - 0.05
            ev += [(t0 + dd, pi, ei, a_) for dd, a_ in ((0, .33), (.07, .7), (.14, 1.0))]
    ev.sort(key=lambda e: e[0])
    st = seq_states(ev, total, lambda pi, ei, al: (hh.scheda_glossario(pages[pi], ei, ei + 1, al), f'glo_{pi}_{ei}_{int(al*100)}', True))
    return blue_piece('glossario', total, st, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], off=20)
def p_ripasso():
    n = 'RIPASSO_FINALE'; V0 = 1.0; vd = vdur(n); total = V0 + vd + 1.5
    full = VOCI[n]; ss = sentences(full)[1:]
    pages = [ss[0:4], ss[4:8]]
    ev = [(0.0, 0, -1, 1.0)]
    for pi, pg in enumerate(pages):
        for ei, s in enumerate(pg):
            i = full.find(s); t0 = max(V0 + vtime(n, i / len(full)), 0.5) - 0.05
            ev += [(t0 + dd, pi, ei, a_) for dd, a_ in ((0, .33), (.07, .7), (.14, 1.0))]
    ev.sort(key=lambda e: e[0])
    def mk(pi, ei, al):
        rows = []
        for s in pages[pi]:
            t, d = s.split(': ', 1); rows.append(f"<b style='font-family:FigB;color:#FFE600'>{hh.esc(t)}:</b> {hh.esc(d)}")
        return hh.scheda_lista("RIPASSO FINALE", "Tutta la lezione in breve", rows, ei, ei + 1, alpha=al, size=42, top=240), f'rip_{pi}_{ei}_{int(al*100)}', True
    st = seq_states(ev, total, mk)
    return blue_piece('ripasso', total, st, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], off=40)
def p_mappa_finale():
    outp = f'{W}/p_mappafin.mkv'
    if os.path.exists(outp): return outp
    n = 'MAPPA_FINALE'; V0 = 1.0; vd = vdur(n); total = V0 + vd + 0.1 + 3.9
    tit = [a[1] for a in ARGOMENTI]; full = VOCI[n]
    ancs = ["il concetto di prodotto", "il product mix", "il prodotto moda", "lo sviluppo della collezione", "il ciclo di vita", "la marca", "la brand equity", "il co-branding"]
    ev = [(0.0, 0, -1)]
    for i, a in enumerate(ancs):
        j = full.find(a); ev.append((max(V0 + vtime(n, j / len(full)), 0.6) - 0.1, i + 2, i))
    ev.append((V0 + vd + 0.1, 9, -1))
    jobs = []; states = []
    for k, (t, nv, ac) in enumerate(ev):
        tn = ev[k + 1][0] if k + 1 < len(ev) else total; nf = fr(tn) - fr(t)
        if nf <= 0: continue
        png = f'{W}/st/mf_{nv}_{ac}.png'; jobs.append(dict(html=wr(f'mf_{nv}_{ac}', hh.mappa_finale(tit, nv, ac)), png=png)); states.append((png, nf))
    shots(jobs); lst = states_to_list(fit(states, total), 'mappafin')
    fc = "[0:v]fps=30[b];" + fade_v('b', total, 'white')
    return run_piece(outp, ['-f', 'concat', '-safe', '0', '-i', lst], fc, total, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], 1)
def p_verifica():
    n = 'VERIFICA_INTRO'; V0 = 3.2; vd = vdur(n); total = V0 + vd + 1.0
    st = seq_states([(0, 0)], total, lambda a: (hh.scheda_semplice("VERIFICA FINALE", "Metti alla prova tutta la lezione", "Cinque domande · per superarla serve almeno l'80%"), 'verifica', True))
    return blue_piece('verifica', total, st, [A_j('quiz', 0.5), A_v(n, V0)], off=60)
def p_compiti_intro():
    total = 3.5
    st = seq_states([(0, 0)], total, lambda a: (hh.scheda_semplice("PER CASA", "Compiti"), 'compiti_intro', True))
    return blue_piece('compiti_intro', total, st, [A_j('finale', 0.0, d=3.5)], off=75)
def p_compiti():
    outp = f'{W}/p_compiti.mkv'
    if os.path.exists(outp): return outp
    n = 'COMPITI'; V0 = 1.0; vd = vdur(n); total = V0 + vd + 1.5
    full = VOCI[n]; testi = [e['testo'] for e in COMPITI_JSON['esercizi']]
    ancs = ["Uno. ", "Due. ", "Tre. ", "Quattro. ", "Cinque. ", "Sei. "]
    pages = [testi[0:3], testi[3:6]]
    tt = []
    for a in ancs:
        j = full.find(a); tt.append(V0 + vtime(n, j / len(full)))
    jf = full.find("Svolgi i compiti"); tfin = V0 + vtime(n, jf / len(full))
    ev = [(0.0, 0, -1, 1.0)]
    for i, t in enumerate(tt):
        pi, ei = divmod(i, 3); t0 = max(t, 0.5) - 0.05
        ev += [(t0 + dd, pi, ei, a_) for dd, a_ in ((0, .33), (.07, .7), (.14, 1.0))]
    ev.append((tfin - 0.05, 2, 0, 1.0)); ev.sort(key=lambda e: e[0])
    jobs = []; states = []
    for k, (t, pi, ei, al) in enumerate(ev):
        tn = ev[k + 1][0] if k + 1 < len(ev) else total; nf = fr(tn) - fr(t)
        if nf <= 0: continue
        key = f'cmp_{pi}_{ei}_{int(al*100)}'
        h = hh.compiti_html([], 0, 0, final="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti") if pi == 2 else hh.compiti_html(pages[pi], ei, ei + 1, al)
        jobs.append(dict(html=wr(key, h), png=f'{W}/st/{key}.png')); states.append((f'{W}/st/{key}.png', nf))
    shots(jobs); lst = states_to_list(fit(states, total), 'compiti')
    fc = "[0:v]fps=30[b];" + fade_v('b', total, 'white')
    return run_piece(outp, ['-f', 'concat', '-safe', '0', '-i', lst], fc, total, [A_j('trans', 0, db=-14, d=1.0), A_v(n, V0)], 1)
