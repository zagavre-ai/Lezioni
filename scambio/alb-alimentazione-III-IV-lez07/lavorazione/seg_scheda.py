import json, sys, hashlib, re
sys.path.insert(0, '/tmp/w/prod')
from engine import *
from lez import *
import vox, spec_voci
MAT = MATERIA.upper()
SU = f'{KIT}/suoni'
def hk(*a): return hashlib.md5(json.dumps(a, ensure_ascii=False, default=str).encode()).hexdigest()[:12]

def scheda(name, spec, total, audio, wins, bg='blue', key=None):
    raw = f'{SEG}/raw_{name}.mkv'; kf = raw + '.key'
    key = key or hk(spec, total, [(a[0], a[1]) for a in audio])
    if os.path.exists(raw) and os.path.exists(kf) and open(kf).read() == key: return raw
    pg = Page(f'{HTML}/scheda.html'); spec['foot'] = spec.get('foot', MAT)
    pg.ev(f'load({json.dumps(spec)})')
    lst, n = render_frames(pg, lambda t: f'draw({t})', total, wins, f'{W}/ov_{name}')
    pg.close()
    compose(lst, total, raw, bg, audio)
    open(kf, 'w').write(key)
    return raw

def S(a, d=0.55): return (a, a + d)

def titolo(k):
    n, kick, full = TOPICS[k - 1]
    sp = {'mode': 'none', 'kicker': f'ARGOMENTO {k}', 'title': full, 'sub': MATERIA, 'size': 100 if len(full) < 46 else 88, 'subtop': 640, 't0': 0.9}
    tot = 0.9 + 2.72 + 0.9
    return scheda(f'T{k}', sp, tot, [(f'{SU}/titolo.wav', 0.9, 1.0)], [S(0.9, 1.6)])

def quiz(k):
    n, kick, full = TOPICS[k - 1]
    vf, ph = vox.path('QUIZ_INTRO'); vd = vox.dur('QUIZ_INTRO')
    sp = {'mode': 'none', 'kicker': 'METTITI ALLA PROVA', 'title': f'Quiz · {full}', 'sub': '', 'size': 84, 't0': 0.9,
          'badge': "5 domande · serve almeno l’80% per continuare", 'badgetop': 560}
    tot = 4.0 + vd + 1.0
    return scheda(f'Q{k}', sp, tot, [(f'{SU}/quiz.wav', 0.455, 1.0), (vf, 4.0, 1.0)], [S(0.9, 1.8)])

def pillola(k):
    n, kick, full = TOPICS[k - 1]
    from spec_voci import PIL
    lines = PIL[k]; nm = f'P{k}_PILLOLA'
    st, D, ph = vox.sentence_starts(nm, [v for s, v in lines])
    vf, _ = vox.path(nm); L0 = 3.9
    sp = {'mode': 'lines', 'kicker': 'RIPASSO RAPIDO', 'title': full, 'size': 66, 't0': 0.5, 'top': 330,
          'lines': [{'t': L0 + s0, 'html': bold(s)} for (s, v), s0 in zip(lines, st)]}
    sp['lines'][-1]['end'] = L0 + D + 1.5
    tot = L0 + D + 1.8
    wins = [S(0.5, 1.2)] + [S(l['t'] - 0.1, 0.8) for l in sp['lines']]
    return scheda(f'PIL{k}', sp, tot, [(f'{SU}/repaso.wav', 0.4, 1.0), (vf, L0, 1.0)], wins, key=hk(sp, tot, ph)), ph

def ripasso():
    nm = 'RIPASSO_FINALE'; txt = vox.TXT[nm]
    parts = re.split(r'(?=\b(?:Primo|Secondo|Terzo|Quarto|Quinto):)', txt)
    intro, items = parts[0], parts[1:]
    st, D, ph = vox.sentence_starts(nm, [intro] + items)
    vf, _ = vox.path(nm); L0 = 1.2
    sh_ = ["<b>I lipidi</b>: densità energetica più alta (9 kcal al grammo); si classificano per stato fisico, origine e purezza lipidica",
           "<b>L’olio d’oliva</b>: frangitura, gramolatura, separazione; la qualità dipende dall’acidità libera",
           "<b>Gli oli di semi</b>: vanno rettificati, in quattro fasi, per diventare commestibili",
           "<b>La frittura</b>: oltre il punto di fumo si forma l’acroleina; si usano oli stabili, come arachide o oliva",
           "<b>Grassi vegetali, margarina, burro e grassi animali</b>: l’idrogenazione forma grassi trans; il colesterolo è solo nei grassi animali"]
    sp = {'mode': 'lines', 'kicker': 'RIPASSO FINALE', 'title': 'Ripassiamo la lezione', 'size': 70, 't0': 0.4, 'top': 300,
          'lines': [{'t': L0 + st[i + 1], 'html': h} for i, h in enumerate(sh_)]}
    sp['lines'][-1]['end'] = L0 + D + 1.5
    tot = L0 + D + 1.8
    return scheda('RIPASSO', sp, tot, [(vf, L0, 1.0)], [S(0.4, 1.2)] + [S(l['t'] - 0.1, 0.8) for l in sp['lines']], key=hk(sp, tot, ph)), ph

GL = [("Lipidi", "i grassi: macronutrienti con la densità energetica più alta, 9 kcal (chilocalorie) al grammo"),
      ("Drupa", "il frutto formato da epicarpio (buccia), mesocarpio (polpa) ed endocarpio (nocciolo)"),
      ("Sansa", "il residuo solido della spremitura: bucce e frammenti di nocciolo"),
      ("Acidità libera", "la percentuale di acido oleico staccato dai trigliceridi"),
      ("Rettificazione", "la raffinazione che rende commestibili gli oli"),
      ("Punto di fumo", "la temperatura di decomposizione dell’olio"),
      ("Acroleina", "sostanza tossica e irritante, dalla disidratazione del glicerolo oltre il punto di fumo"),
      ("Idrogenazione", "il processo che trasforma gli oli liquidi in grassi solidi o semisolidi"),
      ("Zangolatura", "lo sbattimento della crema per separare il grasso dal latticello")]
def glossario():
    nm = 'GLOSSARIO'; txt = vox.TXT[nm]
    sents = vox.split_sents(txt)   # "Il glossario." + 9 termini
    st, D, ph = vox.sentence_starts(nm, sents)
    vf, _ = vox.path(nm); L0 = 1.0
    terms = [{'t': L0 + st[i + 1], 'term': GL[i][0], 'd': GL[i][1], 'y': 320 + (i % 3) * 240} for i in range(len(GL))]
    for i, tm in enumerate(terms):
        nxt = (i // 3 + 1) * 3
        if nxt < len(terms): tm['hideAt'] = terms[nxt]['t'] - 0.2
        if i % 3 == 2: tm['pageEnd'] = True
    terms[-1]['end'] = L0 + D + 1.5
    sp = {'mode': 'gloss', 'kicker': 'GLOSSARIO', 'title': 'Le parole della lezione', 'size': 70, 't0': 0.4, 'terms': terms}
    tot = L0 + D + 1.8
    wins = [S(0.4, 1.2)]
    for tm in terms:
        wins.append(S(tm['t'] - 0.1, 0.8))
        if tm.get('hideAt'): wins.append(S(tm['hideAt'], 0.5))
    return scheda('GLOSS', sp, tot, [(vf, L0, 1.0)], wins, key=hk(sp, tot, ph)), ph

def compiti_intro():
    sp = {'mode': 'none', 'kicker': 'ORA TOCCA A TE', 'title': 'Compiti', 'sub': 'Svolgi i compiti e consegnali al docente', 'size': 150, 'subtop': 480, 't0': 0.6}
    tot = 3.6
    return scheda('COMPITI_INTRO', sp, tot, [(f'{SU}/titolo.wav', 0.5, 1.0)], [S(0.6, 1.5)])

def verifica_scheda():
    vf, ph = vox.path('VERIFICA_INTRO'); vd = vox.dur('VERIFICA_INTRO')
    sp = {'mode': 'none', 'kicker': 'VERIFICA FINALE', 'title': 'Verifica di sbarramento', 'size': 100, 't0': 0.9,
          'badge': "serve almeno l’80% per proseguire", 'badgetop': 520}
    tot = 4.0 + vd + 1.0
    return scheda('VERIFICA', sp, tot, [(f'{SU}/quiz.wav', 0.455, 1.0), (vf, 4.0, 1.0)], [S(0.9, 1.8)])

if __name__ == '__main__':
    print(titolo(1))
