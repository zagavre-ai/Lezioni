import json, sys, copy, subprocess
sys.path.insert(0, '/tmp/w/prod')
from engine import *
from lez import *
import vox
from seg_scheda import hk, S
MAT = MATERIA.upper()
IMG = f'{W}/img'
INS = {'I1': ('I1_APPROF', None, 'I grassi: più di una fonte di energia'), 'I2A': ('I2A_APPROF', 'IMG_DRUPA', 'Dall’oliva all’olio'), 'I2B': ('I2B_APPROF', 'IMG_OLIO_BOTTIGLIE', 'La qualità dell’olio'),
       'I3': ('I3_APPROF', 'IMG_SEMI', 'Gli oli di semi e la rettificazione'), 'I4': ('I4_APPROF', 'IMG_FRITTURA', 'Il punto di fumo'),
       'I5A': ('I5A_APPROF', None, 'Dall’olio liquido al grasso solido'), 'I5B': ('I5B_APPROF', 'IMG_BURRO', 'Come nasce il burro')}

def imgpath(n):
    for e in ('png', 'jpg', 'jpeg', 'webp'):
        f = f'{IMG}/{n}.{e}'
        if os.path.exists(f): return f
    return None

SVG5A = '''<svg id="s5" viewBox="0 0 800 760" width="800" height="760" style="background:#fff">
<g stroke="#0B1530" stroke-width="7" stroke-linecap="round" fill="none">
<polyline points="60,420 150,360 240,420 330,360 420,420 510,360 600,420 690,360"/>
<line id="dbl" x1="338" y1="378" x2="412" y2="420"/></g>
<g font-family="FigB" font-size="30" fill="#0B1530" text-anchor="middle">
<text x="60" y="465">C</text><text x="150" y="345">C</text><text x="240" y="465">C</text><text x="330" y="345">C</text><text x="420" y="465">C</text><text x="510" y="345">C</text><text x="600" y="465">C</text><text x="690" y="345">C</text></g>
<g id="h1" opacity="0"><circle r="26" fill="#FFE600" stroke="#0B1530" stroke-width="5"/><text y="10" text-anchor="middle" font-family="FigB" font-size="28">H</text></g>
<g id="h2" opacity="0"><circle r="26" fill="#FFE600" stroke="#0B1530" stroke-width="5"/><text y="10" text-anchor="middle" font-family="FigB" font-size="28">H</text></g>
<text id="lb" x="400" y="140" text-anchor="middle" font-family="FigB" font-size="38" fill="#2060AF"></text>
<text x="400" y="640" text-anchor="middle" font-family="FigB" font-size="34" fill="#0B1530" id="lb2"></text></svg>'''
FIGJS = '''window.figdraw=function(t){const T=S.figT;const e=x=>Math.max(0,Math.min(1,x));
 const p=e((t-T)/1.6);const h1=document.getElementById('h1'),h2=document.getElementById('h2');
 document.getElementById('lb').textContent=t<T?'Acido grasso insaturo: ha un doppio legame':(p<1?'Si aggiunge idrogeno (H)':'Acido grasso saturo: legame semplice');
 const x1=330+(1-p)*0,y1=250-(1-p)*100+p*40;
 h1.setAttribute('transform','translate('+(300+0*p)+','+(150+p*170)+')');h2.setAttribute('transform','translate('+(450)+','+(150+p*170)+')');
 h1.setAttribute('opacity',t<T?0:1);h2.setAttribute('opacity',t<T?0:1);
 document.getElementById('dbl').setAttribute('opacity',1-p);
 document.getElementById('lb2').textContent=p>=1?'Il grasso diventa solido':''}'''

def insert(name, pages=None):
    vn, im, ttl = INS[name]
    txt = vox.TXT[vn]; sents = vox.split_sents(txt)
    st, D, ph = vox.sentence_starts(vn, sents)
    vf, _ = vox.path(vn); rf, _ = vox.path('RITORNO'); rd = vox.dur('RITORNO')
    L0 = 0.6
    cards = []
    page = 0
    for i, s in enumerate(sents):
        if i and i % 3 == 0: page += 1
        cards.append({'t': L0 + st[i], 'html': s if i else '<b>' + s + '</b>', 'page': page})
    ret_t = L0 + D + 0.5
    tot = ret_t + rd + 0.9
    sp = {'mode': 'ins', 'kicker': 'APPROFONDIMENTO', 'title': ttl, 'cards': cards, 'materia': MAT, 'page': (pages or {}).get(name, 0),
          't0': 0.3, 't1': tot, 'ban': 'Ora torniamo dalla professoressa', 'banT': ret_t - 0.1, 'phLabel': 'illustrazione'}
    if name == 'I1': sp['noFig'] = True; sp['wide'] = True
    if name == 'I5A':
        cu, _, _ = vox.cue_times(vn, ['Si mette idrogeno molecolare'])
        sp['svg'] = SVG5A; sp['figdraw'] = True; sp['figT'] = L0 + cu[0]
    if im and imgpath(im): sp['img'] = imgpath(im)
    # nascondi l'ultima pagina di card all'arrivo del banner: usa t1 virtuale
    raw = f'{SEG}/raw_{name}.mkv'; kf = raw + '.key'; key = hk(sp, tot, ph, bool(sp.get('img')))
    if os.path.exists(raw) and os.path.exists(kf) and open(kf).read() == key: return raw, ph
    pg = Page(f'{HTML}/info.html')
    if sp.get('figdraw'): pg.ev('window.S2=1')
    pg.ev(f'load({json.dumps(sp)})')
    if sp.get('figdraw'): pg.ev(FIGJS)
    wins = [(0.3, 1.0)] + [(c['t'] - 0.1, c['t'] + 0.6) for c in cards] + [(ret_t - 0.2, ret_t + 0.6)]
    if sp.get('figdraw'): wins.append((sp['figT'] - 0.1, sp['figT'] + 1.8))
    lst, n_ = render_frames(pg, lambda t: f'draw({t})', tot, wins, f'{W}/ov_{name}')
    pg.close()
    compose(lst, tot, raw, 'white', [(vf, L0, 1.0), (rf, ret_t, 1.0)])
    open(kf, 'w').write(key); return raw, ph

def cover(pages=None):
    vn = 'A0_BENVENUTO'
    cues = ['Vedremo che cosa sono i lipidi', 'come si ottiene', 'che cosa sono gli oli di semi', 'come si frigge', 'quali sono il burro']
    ct, D, ph = vox.cue_times(vn, cues); vf, _ = vox.path(vn); L0 = 1.0
    tops = ['I lipidi', 'L’olio d’oliva', 'Gli oli di semi', 'La frittura', 'Burro, margarina e altri grassi']
    cards = [{'t': L0 + c - 0.1, 'html': f'{i+1}. {t}'} for i, (c, t) in enumerate(zip(ct, tops))]
    tot = L0 + D + 1.4
    sp = {'mode': 'cover', 'kicker': MAT, 'title': TITOLO, 'cards': cards, 'materia': MAT, 'page': 0, 't0': 0.3, 't1': tot + 1}
    if imgpath('IMG_COPERTINA'): sp['img'] = imgpath('IMG_COPERTINA')
    sp['phLabel'] = 'illustrazione'
    raw = f'{SEG}/raw_COP.mkv'; kf = raw + '.key'; key = hk(sp, tot, ph)
    if os.path.exists(raw) and os.path.exists(kf) and open(kf).read() == key: return raw, ph
    pg = Page(f'{HTML}/info.html'); pg.ev(f'load({json.dumps(sp)})')
    pg.ev("document.getElementById('tt').style.cssText+=';font-size:104px;top:210px;width:1000px;line-height:1.05'")
    wins = [(0.3, 1.2)] + [(c['t'] - 0.1, c['t'] + 0.6) for c in cards]
    lst, n_ = render_frames(pg, lambda t: f'draw({t})', tot, wins, f'{W}/ov_COP'); pg.close()
    compose(lst, tot, raw, 'white', [(vf, L0, 1.0)]); open(kf, 'w').write(key); return raw, ph

def mappafin(pages=None):
    vn = 'MAPPA_FINALE'; sents = vox.split_sents(vox.TXT[vn]); st, D, ph = vox.sentence_starts(vn, sents); vf, _ = vox.path(vn); L0 = 0.8
    os.makedirs(f'{W}/thumbs', exist_ok=True); cards = []
    for k in range(1, 6):
        th = f'{W}/thumbs/M{k}.png'
        if not os.path.exists(th): sh(['ffmpeg', '-v', 'error', '-y', '-sseof', '-2.0', '-i', f'{SEG}/raw_M{k}.mkv', '-frames:v', '1', th])
        cards.append({'t': L0 + st[k], 'html': sents[k].rstrip('.'), 'img': th})
    tot = L0 + D + 2.4
    sp = {'mode': 'thumbs', 'kicker': 'LE MAPPE DELLA LEZIONE', 'title': '', 'cards': cards, 'materia': MAT, 'page': (pages or {}).get('MAPPAFIN', 0), 't0': 0.3, 't1': tot + 1}
    raw = f'{SEG}/raw_MAPPAFIN.mkv'; kf = raw + '.key'; key = hk(sp, tot, ph)
    if os.path.exists(raw) and os.path.exists(kf) and open(kf).read() == key: return raw, ph
    pg = Page(f'{HTML}/info.html'); pg.ev(f'load({json.dumps(sp)})')
    wins = [(0.3, 1.0)] + [(c['t'] - 0.1, c['t'] + 0.6) for c in cards]
    lst, n_ = render_frames(pg, lambda t: f'draw({t})', tot, wins, f'{W}/ov_MAPPAFIN'); pg.close()
    compose(lst, tot, raw, 'white', [(vf, L0, 1.0)]); open(kf, 'w').write(key); return raw, ph

def compiti(pages=None):
    vn = 'COMPITI'; cues = ['Compito uno', 'Compito due', 'Compito tre', 'Compito quattro', 'Compito cinque', 'Svolgi i compiti qui sotto']
    ct, D, ph = vox.cue_times(vn, cues); vf, _ = vox.path(vn); L0 = 0.5
    comp = json.load(open('/tmp/w/out/compiti.json'))['esercizi']
    cards = []
    for i, e in enumerate(comp):
        cards.append({'t': L0 + ct[i] - 0.1, 'html': f'<b>Compito {i+1}.</b> ' + e['testo'], 'page': 0 if i < 3 else 1})
    cards.append({'t': L0 + ct[5] - 0.1, 'html': '<b>Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.</b>', 'page': 1})
    tot = L0 + D + 1.8
    sp = {'mode': 'cmp', 'kicker': 'COMPITI', 'title': 'Compiti', 'cards': cards, 'materia': MAT, 'page': (pages or {}).get('COMPITI', 0), 't0': 0.2, 't1': tot + 1, 'wide': True, 'noFig': True}
    raw = f'{SEG}/raw_COMPITI.mkv'; kf = raw + '.key'; key = hk(sp, tot, ph)
    if os.path.exists(raw) and os.path.exists(kf) and open(kf).read() == key: return raw, ph
    pg = Page(f'{HTML}/info.html'); pg.ev(f'load({json.dumps(sp)})')
    pg.ev("document.getElementById('cards').style.top='210px'")
    wins = [(0.2, 1.0)] + [(c['t'] - 0.1, c['t'] + 0.6) for c in cards] + [(cards[3]['t'] - 0.3, cards[3]['t'] + 0.4)]
    lst, n_ = render_frames(pg, lambda t: f'draw({t})', tot, wins, f'{W}/ov_COMPITI'); pg.close()
    compose(lst, tot, raw, 'white', [(vf, L0, 1.0)]); open(kf, 'w').write(key); return raw, ph

if __name__ == '__main__':
    import lez
    sl = json.load(open(f'{PR}/slides.json')); pages = lez.page_order(sl)
    for a in sys.argv[1:]:
        if a == 'COP': print(cover(pages))
        elif a == 'MAPPAFIN': print(mappafin(pages))
        elif a == 'COMPITI': print(compiti(pages))
        else: print(insert(a, pages))
