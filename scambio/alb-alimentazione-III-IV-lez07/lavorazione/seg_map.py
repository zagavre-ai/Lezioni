import json, sys
sys.path.insert(0, '/tmp/w/prod')
from engine import *
from lez import *
import vox, maps, copy
from seg_scheda import hk, S
MAT = MATERIA.upper()

def mappa(k, slides=None, pages=None):
    m = copy.deepcopy(maps.MAPS[k]); nm = f'M{k}_MAPPA'
    cues = [n['cue'] for n in m['nodes']] + [m['fine']]
    cuet, D, ph = vox.cue_times(nm, cues)
    vf, _ = vox.path(nm); L0 = 0.7
    ts = [L0 + c - 0.25 for c in cuet]; ts[0] = min(ts[0], 0.9)
    ts = [max(0.3, t) for t in ts]
    for i, n in enumerate(m['nodes']):
        n['t'] = ts[i]; n['t_end'] = ts[i + 1] if i + 1 < len(m['nodes']) else L0 + cuet[-1]
    tot = L0 + D + 2.35
    m.update({'kicker': 'MAPPA · ' + TOPICS[k - 1][2].upper() if False else 'MAPPA CONCETTUALE', 'materia': MAT, 'page': (pages or {}).get(f'M{k}', 0)})
    raw = f'{SEG}/raw_M{k}.mkv'; kf = raw + '.key'; key = hk(m, tot, ph)
    if os.path.exists(raw) and os.path.exists(kf) and open(kf).read() == key: return raw, ph
    pg = Page(f'{HTML}/map.html'); pg.ev(f'load({json.dumps(m)})')
    wins = []
    for n in m['nodes']: wins.append((n['t'] - 0.7, n['t'] + 0.6)); wins.append((n['t_end'] - 0.05, n['t_end'] + 0.05))
    lst, n_ = render_frames(pg, lambda t: f'draw({t})', tot, wins, f'{W}/ov_M{k}')
    pg.close()
    compose(lst, tot, raw, 'white', [(vf, L0, 1.0)])
    open(kf, 'w').write(key); return raw, ph

if __name__ == '__main__':
    import lez, json as j
    sl = j.load(open(f'{PR}/slides.json')); pages = {k.split(':')[0] if False else k: v for k, v in lez.page_order(sl).items()}
    for k in map(int, sys.argv[1:]): print(mappa(k, sl, pages))
