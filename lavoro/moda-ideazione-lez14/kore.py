# schede con voce Kore (o segnaposto): titolo, copertina, approfondimento, mappa, pillola, quiz, glossario, riepilogo, verifica, compiti
import sys, os, json, re, math
sys.path.insert(0, '/tmp/w/prod')
from lib import *
from voci_testi import V, P as PIL, G
from prof_build import fig_path

def imgpath(n):
    r = P + f'img/{n}.png'
    if os.path.exists(r): return 'file://' + r
    from prof_build import placeholder_fig
    return 'file://' + placeholder_fig(n)

CTX = {}
def finish(id, data, durata, audio, extra_audio=()):
    """rende la scheda, mixa le voci e scrive il pezzo mkv. audio = [(wav, inizio, gain)]"""
    if CTX.get('jh'): extra_audio = list(extra_audio) + [(SUONI + 'trans.wav', 0.0, 0.5)]
    if CTX.get('jt'): extra_audio = list(extra_audio) + [(SUONI + 'trans.wav', durata - 2.2, 0.5)]
    vid = SEG + id + '_v.mp4'; render_video(data, durata, vid)
    aw = SEG + id + '_a.wav'; mix_audio(list(audio) + list(extra_audio), durata, aw)
    out = SEG + id + '.mkv'; mux(vid, aw, out)
    return dict(id=id, file=out, durata=durata)

TIT = {1: 'Il contesto storico e la nascita della moda', 2: 'L’abbigliamento maschile', 3: 'L’abbigliamento femminile', 4: 'L’abbigliamento maschile nei dipinti', 5: 'I dettagli femminili nell’arte', 6: 'Dalla storia alla moda di oggi'}

def straight(s): return s  # i marcatori usano il testo della voce

def titolo(n, page):
    d = dict(type='dark', mode='titolo', k='', kick=f'ARGOMENTO {n}', title=TIT[n], page=page)
    return finish(f'T{n}', d, 3.6, [(SUONI + 'titolo.wav', 0.2, 0.9)])

def quiz(n, page, sub=None):
    d = dict(type='dark', mode='quiz', k='', kick='METTITI ALLA PROVA', title='Quiz · 5 domande', sub=sub or 'Per continuare serve almeno l’80% di risposte giuste.', page=page)
    return finish(f'Q{n}', d, 4.3, [(SUONI + 'quiz.wav', 0.5, 0.9)])

def verifica(page, nd):
    d = dict(type='dark', mode='quiz', k='', kick='VERIFICA DI SBARRAMENTO', title=f'Verifica · {nd} domande', sub='Per proseguire serve almeno l’80% di risposte giuste.', page=page)
    return finish('VE', d, 6.2, [(SUONI + 'quiz.wav', 0.5, 0.9), (SUONI + 'trans.wav', 3.95, 0.45)])

def compiti_intro(page):
    d = dict(type='dark', mode='titolo', k='', kick='ALLA FINE DELLA LEZIONE', title='Compiti', page=page)
    return finish('CI', d, 3.6, [(SUONI + 'titolo.wav', 0.2, 0.9)])

def cover(page, lead=1.0, tail=1.2):
    v = 'BENVENUTO'; D = voce_dur(v)
    items = [dict(html=f'<b>{i + 1}</b> · ' + t, t0=round(lead + 0.4 + i * (D - 1.2) / 6.0, 2), d=0.3) for i, t in enumerate(TIT.values())]
    d = dict(type='cover', title='Il ’500 italiano', items=items, hl=False, fig=imgpath('IMG_COPERTINA'), page=page)
    dur = lead + D + 1.0 + tail
    return finish('C0', d, dur, [(voce_wav(v), lead, 1.0)])

def argomenti(page, lead=1.0, tail=1.2):
    v = 'ARGOMENTI'; D = voce_dur(v); tx = V[v]
    marks = ['Primo:', 'Secondo:', 'Terzo:', 'Quarto:', 'Quinto:', 'Sesto:']
    items = []
    for i, (m, t) in enumerate(zip(marks, TIT.values())):
        t0 = lead + t_marker(v, m); items.append(dict(html=f'<b>{i + 1}</b> · ' + t, t0=round(t0, 2), d=D / 7))
    d = dict(type='cover', title='Il ’500 italiano', items=items, hl=True, fig=imgpath('IMG_COPERTINA'), page=page)
    return finish('AR', d, lead + D + tail, [(voce_wav(v), lead, 1.0)])

# ---------- approfondimenti ----------
APPROF = {
 'T1': dict(v='T1_APPROF', title='Sai da dove viene la parola moda?', imgs=[('IMG_T1_sarto', None)], items=[
   ('Deriva dal latino modus', '<b>Moda</b> viene dal latino <b>modus</b>: misura e regola.'),
   ('Le prime tracce', 'Le prime tracce di uno stile collettivo risalgono al <b>1482</b>; «essere alla moda» si impone a metà del ’500.'),
   ('Il gusto è plasmato', 'Le corti italiane plasmano il gusto: <b>Isabella d’Este</b> a Mantova, <b>Lucrezia Borgia</b> a Ferrara.'),
   ('Poi Caterina', '<b>Caterina de’ Medici</b> porta l’eleganza italiana in Francia: cuffie ad arco, guardinfante, merletto e maglia leggera.'),
   ('E nel millecinquecentoventotto', 'Nel <b>1528</b> Baldassare Castiglione propone il cortigiano elegante, sobrio e naturale.')]),
 'T2': dict(v='T2_APPROF', title='Come si vestiva un uomo nel Cinquecento?', imgs=[('IMG_T2_uomo', 'Per uscire, la sopravveste'), ('IMG_T2_sopravvesti', None)], items=[
   ('Il caposaldo', 'Il <b>giuppone o farsetto</b>: giacca corta in vita, imbottita, a petto d’anitra.'),
   ('Sotto, la camicia', 'Sotto, la camicia di lino bianco finissimo con le <b>lattughe</b> al collo e ai polsi.'),
   ('Le gambe sono coperte', 'Le <b>braghesse</b> con profondi tagli verticali che rivelano la fodera interna.'),
   ('Per uscire, la sopravveste', 'Le <b>sopravvesti</b> cambiano con professione e rango: robone, lucco, tabarro e cappa.')]),
 'T3': dict(v='T3_APPROF', title='Come si otteneva la silhouette a campana?', imgs=[('IMG_T3_silhouette', 'E ai piedi'), ('IMG_T3_pianelle', None)], items=[
   ('Il guardaroba femminile', 'Vestiti <b>per di sotto</b> (camicia e sottana) e <b>per di sopra</b> (soprana, zimarra).'),
   ('Per modellare il corpo', 'Strutture di sostegno ispirate alla <b>moda spagnola</b>.'),
   ('il busto, in ferro', 'Il <b>busto</b> appiattisce il petto e allunga la vita.'),
   ('e la faldiglia', 'La <b>faldiglia o verducato</b>, a cerchi, allarga la gonna a campana.'),
   ('Sotto le gonne compaiono', 'I <b>calzoni</b>: un capo controverso, osteggiato dai contemporanei.'),
   ('E ai piedi', 'Le <b>pianelle o calcagnini</b>: zeppe fino a 50 o 60 cm.')]),
 'T4': dict(v='T4_APPROF', title='Un ritratto che racconta la moda spagnola', imgs=[('FILE:' + P + 'assets/s08_2.jpg', None)], items=[
   ('È il ritratto', 'Nobiluomo bergamasco di <b>24 anni</b>, ritratto tra il <b>1559 e il 1562</b>.'),
   ('Il giovane indossa', 'Completo <b>rosa con ricami argentei</b>; farsetto a petto d’anitra con colletto rialzato.'),
   ('la camicia di lino con colletto', 'Camicia di lino con <b>colletto montante</b> e polsini con lattughe.'),
   ('le braghesse accortellate', '<b>Braghesse accortellate alla sivigliana</b>, a metà coscia, con tagli verticali.'),
   ('Sotto, calze', '<b>Calze di maglia rosa</b> fino al ginocchio, con legacci in rosa e argento.'),
   ('E in vita', 'In vita, una <b>cintura nera</b> in cordone di seta con pon-pon d’argento.')]),
 'T5': dict(v='T5_APPROF', title='Le maniche: l’elemento più mutevole', imgs=[('IMG_T5_maniche', None)], items=[
   ('Nel primo Cinquecento troviamo', '<b>Maniche a sbuffo</b>, ad attaccatura bassa: gonfie sul braccio, aderenti sull’avambraccio.'),
   ('Poi le maniche larghe', '<b>Maniche larghe</b>, ad ala, portate rovesciate: mostrano i tessuti sottostanti.'),
   ('nella prima metà del secolo', '<b>Baragoni</b> nella prima metà: occupano tutta la parte alta del braccio.'),
   ('a metà secolo', 'A metà secolo: <b>doppio rigonfiamento</b>.'),
   ('nella seconda metà diventano', 'Nella seconda metà: <b>grossi rulli imbottiti</b>.'),
   ('alla fine del secolo', 'A fine secolo: <b>rulli schiacciati</b>, quasi verticali.')]),
 'T6': dict(v='T6_APPROF', title='Perché studiare gli abiti del Cinquecento?', imgs=[('IMG_T6_oggi', 'Questa rielaborazione geometrica'), ('FILE:' + P + 'assets/s27_2.jpg', None)], items=[
   ('Perché i loro volumi', 'I volumi del ’500 ispirano i <b>designer di oggi</b>.'),
   ('Le ampie maniche a prosciutto', '<b>Maniche a prosciutto</b> e tagli a sbuffo del <b>1533</b> tornano nell’alta moda del <b>2002 e 2004</b>.'),
   ('Nella prima proposta', '<b>Prima proposta</b>: top blu a collo alto, gonna a palloncino blu a trecce, calze gialle.'),
   ('Nella seconda,', '<b>Seconda proposta</b>: top nero con volant rossi, gonna a palloncino grigia plissettata con fodera rossa.')]),
}
def imgsrc(x):
    return 'file://' + x[5:] if x.startswith('FILE:') else imgpath(x)

def approf(n, page, lead=1.2, tail=1.2):
    A = APPROF[n]; v = A['v']; D = voce_dur(v); tx = V[v]
    items = []
    for i, (m, h) in enumerate(A['items']):
        t0 = lead + t_marker(v, m); items.append(dict(t0=round(t0, 2), d=1.0, html=h))
    for i in range(len(items) - 1): items[i]['d'] = items[i + 1]['t0'] - items[i]['t0']
    items[-1]['d'] = lead + D - items[-1]['t0']
    imgs = []
    for i, (nm, mk) in enumerate(A['imgs']):
        imgs.append(dict(src=imgsrc(nm), t0=0.3 if i == 0 else round(lead + t_marker(v, A['imgs'][i - 1][1]) - 0.3, 2)))
        if mk: imgs[-1]['t1'] = round(lead + t_marker(v, mk) - 0.3, 2)
    for i in range(len(imgs) - 1): imgs[i]['t1'] = imgs[i + 1]['t0'] + 0.3
    d = dict(type='approf', k='APPROFONDIMENTO', title=A['title'], imgs=imgs, items=items, page=page)
    return finish(f'A{n[1]}', d, lead + D + tail, [(voce_wav(v), lead, 1.0)])

def sapevi(page, lead=1.2, tail=1.2):
    v = 'T5_SAPEVI'; D = voce_dur(v)
    items = [dict(t0=lead + 0.1, d=D, html='Le maniche veneziane del tardo ’500 hanno <b>elaborati tagli con disegni floreali</b>: molto apprezzati.'),
             dict(t0=round(lead + t_marker(v, 'Erano molto apprezzati'), 2), d=5, html='Ma erano <b>vietati dalle leggi suntuarie</b>: consentivano solo <b>tagli rettilinei, verticali o orizzontali</b>.')]
    items[0]['d'] = items[1]['t0'] - items[0]['t0']
    d = dict(type='approf', k='LO SAPEVI?', title='Le leggi suntuarie e le maniche', imgs=[dict(src='file://' + P + 'assets/s18_2.jpg', t0=0.3)], items=items, page=page)
    return finish('SAP', d, lead + D + tail, [(voce_wav(v), lead, 1.0)])

# ---------- pillole ----------
def pillola(n, page, lead=3.8, tail=1.2):
    v = f'T{n}_PILLOLA'; D = voce_dur(v); tx = V[v]; L = PIL[f'T{n}']
    lines = []
    for sc, vo in L:
        lines.append(dict(t0=round(lead + t_marker(v, vo[:28]), 2), d=2.0, html=sc))
    for i in range(len(lines) - 1): lines[i]['d'] = lines[i + 1]['t0'] - lines[i]['t0']
    lines[-1]['d'] = lead + D - lines[-1]['t0']
    d = dict(type='dark', mode='lista', k='RIPASSO RAPIDO', title=TIT[n], lines=lines, fs=44, page=page)
    return finish(f'R{n}', d, lead + D + tail, [(SUONI + 'repaso.wav', 0.2, 0.9), (voce_wav(v), lead, 1.0)])

# ---------- mappe ----------
def body(lines, voice_markers):
    return [dict(t=t, m=m, sub=s) for (t, m, s) in lines]
def L(t, m, s=False): return (t, m, s)
MAPS = {}
def col3(x): return [60, 680, 1300][x]
MAPS['M1'] = dict(v='M1_MAPPA', k='MAPPA · IL ’500 ITALIANO', title=('Che cosa cambia nel ’500 italiano tra contesto storico, nascita della moda ed estetica del costume?', 'Che cosa cambia'),
  tt=dict(x=360, y=96, w=1200, h=150), br=[
  dict(h=('Contesto storico', 'Primo ramo'), c=1, hx=60, bx=60, lines=[L('Passaggio dal Rinascimento al Manierismo', 'Il passaggio dal'), L('Deformazione delle proporzioni', 'La deformazione'), L('Scontro franco-spagnolo in Italia', 'Lo scontro'), L('Influenza della Controriforma', 'L’influenza della')]),
  dict(h=('Rinascita della moda', 'Secondo ramo'), c=3, hx=680, bx=680, lines=[L('Nasce il termine «moda» da modus (misura)', 'Nasce il termine'), L('Diffusione della figura del sarto specializzato', 'La diffusione'), L('Idee del Cortegiano (1528)', 'Le idee del Cortegiano'), L('Caterina de’ Medici esporta la moda italiana in Francia', 'Caterina de')]),
  dict(h=('Estetica del costume', 'Terzo ramo'), c=4, hx=1300, bx=1300, lines=[L('Influenza spagnola', 'L’influenza spagnola'), L('Tessuti pesanti e scuri', 'Tessuti pesanti'), L('Predominio del nero', 'Predominio'), L('Ricami metallici', 'Ricami'), L('Motivo della melagrana', 'Il motivo'), L('Corpo irrigidito con stecche e imbottiture', 'Corpo irrigidito'), L('Tagli ornamentali di origine tedesca', 'Tagli ornamentali')])])
MAPS['M2'] = dict(v='M2_MAPPA', k='MAPPA · ABBIGLIAMENTO MASCHILE', title=('Com’è fatto l’abbigliamento maschile del ’500?', 'Com'),
  tt=dict(x=460, y=96, w=1000, h=100), br=[
  dict(h=('Elementi strutturali', 'Primo ramo'), c=1, hx=60, bx=60, lines=[L('Farsetto e camicia', 'Farsetto e camicia', True), L('Giacca corta', 'giacca corta'), L('Spalle imbottite a «petto d’anitra»', 'spalle imbottite'), L('Camicia con arricciature a lattuga', 'camicia con'), L('Braghesse e calze', 'Braghesse e calze', True), L('Calzoni corti', 'calzoni corti'), L('Tagli verticali', 'tagli verticali'), L('Fodere visibili', 'fodere visibili'), L('Braghetta imbottita', 'braghetta imbottita'), L('Calze aderenti', 'calze aderenti')]),
  dict(h=('Sopravvesti', 'Secondo ramo'), c=3, hx=680, bx=680, lines=[L('Robone foderato di pelliccia', 'Robone'), L('Lucco fiorentino', 'Lucco'), L('Tabarro con cappuccio', 'Tabarro'), L('Cappa da equitazione', 'Cappa')]),
  dict(h=('Aspetto maschile', 'Terzo ramo'), c=2, hx=1300, bx=1300, lines=[L('Berretta di velluto', 'Berretta'), L('Piume e gioielli', 'Piume'), L('Barbe corte', 'Barbe'), L('Baffetti alla spagnola', 'Baffetti')])])
MAPS['M4'] = dict(v='M4_MAPPA', k='MAPPA · DETTAGLI SARTORIALI', title=('Quali dettagli sartoriali del costume si vedono nell’arte?', 'Quali dettagli'),
  tt=dict(x=460, y=96, w=1000, h=150), br=[
  dict(h=('Spalle, colli e maniche', 'Primo ramo'), c=2, hx=60, bx=60, lines=[L('Baragoni', 'Baragoni:', True), L('Imbottiture sulle spalle', 'imbottiture sulle spalle'), L('Evoluzione da ampie a doppie', 'evoluzione da'), L('Gorgiere', 'Gorgiere:', True), L('Colletti pieghettati circolari', 'colletti pieghettati'), L('Maniche', 'Maniche:', True), L('A sbuffo', 'a sbuffo'), L('Ad ala rovesciata', 'ad ala'), L('Tagli decorativi floreali', 'tagli decorativi')]),
  dict(h=('Dettagli maschili dipinti', 'Secondo ramo'), c=3, hx=680, bx=680, lines=[L('Completi ricamati', 'Completi'), L('Braghesse alla sivigliana', 'Braghesse alla'), L('Farsetto corto abbottonato', 'Farsetto corto'), L('Braghe a prosciutto', 'Braghe a')]),
  dict(h=('Dettagli femminili dipinti', 'Terzo ramo'), c=3, hx=1300, bx=1300, lines=[L('Abiti in seta con melagrane', 'Abiti in seta'), L('Scollature quadrate', 'Scollature'), L('Reti d’oro e perle', 'Reti'), L('Maniche staccabili', 'Maniche staccabili'), L('Soprane in raso rosso', 'Soprane'), L('Zibellino con catena', 'Zibellino'), L('Orecchini porta-profumi', 'Orecchini')])])

def map3(mid, page, lead=1.2, tail=2.0, hold=3.2):
    M = MAPS[mid]; v = M['v']; D = voce_dur(v)
    nodes = []; edges = []
    tt = M['tt']; t_title = lead + t_marker(v, M['title'][1])
    nodes.append(dict(x=tt['x'], y=tt['y'], w=tt['w'], h=tt['h'], c=0, cls='t', html=M['title'][0], t0=round(t_title, 2), d=3.0))
    for b in M['br']:
        th = lead + t_marker(v, b['h'][1])
        HY = tt['y'] + tt['h'] + 80; BY = HY + 90 + 48
        nodes.append(dict(x=b['hx'], y=HY, w=560, h=90, c=b['c'], cls='h', html=b['h'][0].upper() if False else b['h'][0], t0=round(th, 2), d=2.0))
        hi = len(nodes) - 1
        cx = b['hx'] + 280
        edges.append(dict(d=f'M{tt["x"] + tt["w"] // 2},{tt["y"] + tt["h"]} L{tt["x"] + tt["w"] // 2},{tt["y"] + tt["h"] + 40} L{cx},{tt["y"] + tt["h"] + 40} L{cx},{HY - 2}', t0=round(th, 2)))
        lines = []; last = th
        for (t, m, s) in b['lines']:
            tl = lead + t_marker(v, m); lines.append(dict(t=t, sub=s, t0=round(tl, 2))); last = tl
        t_b = lines[0]['t0']
        nodes.append(dict(x=b['bx'], y=BY, w=560, c=b['c'], lines=lines, t0=round(t_b, 2), d=round(last - t_b + 2.0, 2)))
        edges.append(dict(d=f'M{cx},{HY + 90} L{cx},{BY - 2}', t0=round(t_b, 2)))
    for i in range(len(nodes) - 1):  # la durata dell'evidenziazione arriva al nodo successivo
        pass
    fine = lead + D
    dur = fine + hold + tail
    d = dict(type='map', k=M['k'], nodes=nodes, edges=edges, page=page)
    return finish(M['v'][:2], d, dur, [(voce_wav(v), lead, 1.0)], extra_audio=[(SUONI + 'trans.wav', fine + 1.5, 0.45)])

# mappa M3 (struttura diversa: titolo in basso a sinistra, un ramo in alto a destra)
def map_m3(page, lead=1.2, tail=2.0, hold=3.2):
    v = 'M3_MAPPA'; D = voce_dur(v); tm = lambda m: round(lead + t_marker(v, m), 2)
    nodes = []; edges = []
    nodes.append(dict(x=60, y=330, w=900, h=130, c=0, cls='t', html='Com’è fatto l’abbigliamento femminile del ’500?', t0=tm('Com'), d=3))
    def branch(hx, hy, hw, c, head, hm, lines, by, bw, edge_from):
        th = tm(hm)
        nodes.append(dict(x=hx, y=hy, w=hw, h=90, c=c, cls='h', html=head, t0=th, d=2))
        edges.append(dict(d=edge_from, t0=th))
        ls = [dict(t=t, sub=s, t0=tm(m)) for (t, m, s) in lines]
        nodes.append(dict(x=hx, y=by, w=bw, c=c, lines=ls, t0=ls[0]['t0'], d=round(ls[-1]['t0'] - ls[0]['t0'] + 2, 2)))
        edges.append(dict(d=f'M{hx + hw // 2},{hy + 90} L{hx + hw // 2},{by - 2}', t0=ls[0]['t0']))
    branch(60, 540, 500, 1, 'Struttura dell’abito', 'Primo ramo', [L('Vesti di sotto', 'Vesti di sotto:', True), L('Camicia', 'Camicia e sottana'), L('Sottana', 'e sottana'), L('Vesti di sopra', 'Vesti di sopra:', True), L('Soprana', 'Soprana e zimarra'), L('Zimarra aperta davanti', 'e zimarra')][:0] or [L('Vesti di sotto', 'Vesti di sotto:', True), L('Camicia', 'camicia'), L('Sottana', 'sottana'), L('Vesti di sopra', 'Vesti di sopra:', True), L('Soprana', 'soprana'), L('Zimarra aperta davanti', 'zimarra aperta')], 660, 500, 'M510,460 L510,500 L310,500 L310,538')
    branch(620, 540, 500, 3, 'Sostegni rigidi', 'Secondo ramo', [L('Busto con stecche di balena o ferro', 'Busto con'), L('Petto appiattito', 'Petto'), L('Faldiglia / verducato', 'Faldiglia'), L('Gonna a campana sostenuta da cerchi', 'Gonna a campana')], 660, 500, 'M510,460 L510,500 L870,500 L870,538')
    branch(1180, 540, 500, 2, 'Accessori', 'Terzo ramo', [L('Pianelle e calcagnini', 'Pianelle'), L('Scarsella decorata', 'Scarsella'), L('Guanti profumati', 'Guanti'), L('Ventaglio', 'Ventaglio'), L('Fazzoletto', 'Fazzoletto'), L('Zibellino da mano', 'Zibellino')], 660, 500, 'M510,460 L510,500 L1430,500 L1430,538')
    # ramo in alto a destra
    th = tm('Quarto ramo')
    nodes.append(dict(x=1080, y=110, w=520, h=90, c=4, cls='h', html='Acconciature', t0=th, d=2))
    edges.append(dict(d='M700,330 L700,155 L1078,155', t0=th))
    ls = [dict(t=t, sub=False, t0=tm(m)) for (t, m) in [('Trecce con perle e nastri', 'Trecce'), ('Trinzali', 'Trinzali'), ('Capigliara a turbante', 'Capigliara'), ('Capelli schiariti al sole', 'Capelli')]]
    nodes.append(dict(x=1080, y=260, w=520, c=4, lines=ls, t0=ls[0]['t0'], d=round(ls[-1]['t0'] - ls[0]['t0'] + 2, 2)))
    edges.append(dict(d='M1340,200 L1340,258', t0=ls[0]['t0']))
    d = dict(type='map', k='MAPPA · ABBIGLIAMENTO FEMMINILE', nodes=nodes, edges=edges, page=page)
    return finish('M3', d, lead + D + hold + tail, [(voce_wav(v), lead, 1.0)], extra_audio=[(SUONI + 'trans.wav', lead + D + 1.5, 0.45)])

def mappa(n, page, **k):
    return map_m3(page, **k) if n == 3 else map3(f'M{n}', page, **k)

# mappa finale della lezione: i titoli delle sue quattro mappe
def mappa_finale(page, lead=1.2, tail=2.0, hold=3.2):
    v = 'MAPPA_FINALE'; D = voce_dur(v); tm = lambda m: round(lead + t_marker(v, m), 2)
    nodes = [dict(x=710, y=440, w=500, h=140, c=0, cls='t', html='Il ’500 italiano', t0=tm('Ecco la mappa'), d=3)]
    spec = [(60, 170, 1, 'Il ’500 italiano: contesto e moda', 'Il Cinquecento italiano: contesto e moda', 'M780,440 L780,235 L622,235'),
            (1300, 170, 3, 'Abbigliamento maschile', 'Poi l’abbigliamento maschile', 'M1000,440 L1000,235 L1298,235'),
            (60, 800, 2, 'Abbigliamento femminile', 'L’abbigliamento femminile', 'M780,580 L780,865 L622,865'),
            (1300, 800, 4, 'Dettagli sartoriali e costume nell’arte', 'E infine i dettagli', 'M1000,580 L1000,865 L1298,865')]
    edges = []
    for x, y, c, txt, m, e in spec:
        nodes.append(dict(x=x, y=y, w=560, h=130, c=c, cls='h', html=txt, t0=tm(m), d=3)); edges.append(dict(d=e, t0=tm(m)))
    d = dict(type='map', k='MAPPA DELLA LEZIONE', nodes=nodes, edges=edges, page=page)
    return finish('MF', d, lead + D + hold + tail, [(voce_wav(v), lead, 1.0)], extra_audio=[(SUONI + 'trans.wav', lead + D + 1.5, 0.45)])

# ---------- glossario, ripasso finale, compiti ----------
def glossario(page, lead=1.2, tail=1.2):
    v = 'GLOSSARIO'; D = voce_dur(v)
    items = []
    for t, df in G:
        t0 = lead + t_marker(v, t + ':'); items.append(dict(t0=round(t0, 2), d=2.0, term=t, def_=df, **{'def': df[0].upper() + df[1:]}))
    for i in range(len(items) - 1): items[i]['d'] = items[i + 1]['t0'] - items[i]['t0']
    items[-1]['d'] = lead + D - items[-1]['t0']
    d = dict(type='gloss', k='GLOSSARIO', title='Le parole della lezione', items=[dict(t0=x['t0'], d=x['d'], term=x['term'], **{'def': x['def']}) for x in items], page=page, tfs=56)
    return finish('GL', d, lead + D + tail, [(voce_wav(v), lead, 1.0)])

RF_MARK = ['Primo:', 'Secondo:', 'Terzo:', 'Quarto:', 'Quinto:', 'Sesto:']
RF_TXT = ['Il ’500 passa dal Rinascimento classico al Manierismo; nasce il termine <b>moda</b>, da <b>modus</b>: misura e regola.',
          'L’uomo indossa il <b>giuppone</b>, la camicia con le <b>lattughe</b> e le <b>braghesse</b>; per uscire robone, lucco, tabarro o cappa.',
          'La donna modella la silhouette con il <b>busto</b> e la <b>faldiglia</b>; completano l’eleganza pianelle, guanti profumati e zibellino da mano.',
          'Nel ritratto del nobiluomo bergamasco si riconosce l’<b>influenza spagnola</b>: farsetto a petto d’anitra, braghesse alla sivigliana, calze rosa.',
          'Nei ritratti femminili contano la <b>melagrana</b>, le <b>maniche</b>, i <b>baragoni</b>, le <b>gorgiere</b> e i copricapi.',
          'I volumi del ’500 tornano nei <b>bozzetti</b> di oggi.']
def ripasso_finale(page, lead=1.2, tail=1.2):
    v = 'RIPASSO_FINALE'; D = voce_dur(v)
    lines = [dict(n=i + 1, html=RF_TXT[i], t0=round(lead + t_marker(v, m), 2), d=5) for i, m in enumerate(RF_MARK)]
    for i in range(len(lines) - 1): lines[i]['d'] = lines[i + 1]['t0'] - lines[i]['t0']
    lines[-1]['d'] = lead + D - lines[-1]['t0']
    d = dict(type='dark', mode='lista', k='RIPASSO FINALE', title='Ripasso, argomento per argomento', lines=lines, fs=36, gap=16, ltop=230, page=page)
    return finish('RF', d, lead + D + tail, [(voce_wav(v), lead, 1.0)])

COMPITI = json.load(open('/tmp/w/prod/compiti_testi.json')) if os.path.exists('/tmp/w/prod/compiti_testi.json') else []
def compiti(page, lead=0.3, tail=1.5):
    v = 'COMPITI'; D = voce_dur(v)
    marks = ['Prima domanda.', 'Seconda domanda.', 'Terza domanda.', 'Quarta domanda.', 'Quinta domanda.']
    items = [dict(lab=f'COMPITO {i + 1}', html=COMPITI[i], t0=round(lead + t_marker(v, m), 2)) for i, m in enumerate(marks)]
    tf = round(lead + t_marker(v, 'Svolgi i compiti'), 2)
    d = dict(type='compiti', k='COMPITI', title='I compiti della lezione', items=items, fine='Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.', fineT=tf, page=page, tfs=56)
    return finish('CO', d, lead + D + tail, [(voce_wav(v), lead, 1.0)])
