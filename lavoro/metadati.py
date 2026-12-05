import sys, json, re, numpy as np
P, WD, IN, OUT, NFR = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
FPS = 30
meta = json.load(open(f'{WD}/meta.json'))
def cum_before(t):                     # ritardo accumulato dai pezzi finiti prima di t (tempo vecchio)
    return sum(o['delta_s'] for o in meta if o['ps_old']+o['dur_old'] <= t+1e-6)
def new_start(t):                      # inizio di una voce della timeline
    return t + sum(o['delta_s'] for o in meta if o['ps_old'] < t-1e-6)
tl = json.load(open(f'{IN}/timeline_Parte{P}.json')); out = []
for n, s, d in tl:
    dd = d + sum(o['delta_s'] for o in meta if o['pezzo'] == n and abs(o['ps_old']-s) < 0.01)
    out.append([n, round(new_start(s), 3), round(dd, 3)])
json.dump(out, open(f'{OUT}/timeline_Parte{P}.json', 'w'), ensure_ascii=False)
sc = json.load(open(f'{IN}/scheda_pubblicazione_Parte{P}.json'))
for a in sc['argomenti']: a['inizio_s'] = round(new_start(a['inizio_s']), 3); a['quiz_s'] = round(new_start(a['quiz_s']), 3)
sc['durata_s'] = round(NFR/FPS, 2)
sc['t_verifica'] = round(new_start(sc['t_verifica']), 3)
if 't_compiti' in sc: sc['t_compiti'] = round(new_start(sc['t_compiti']), 3)
json.dump(sc, open(f'{OUT}/scheda_pubblicazione_Parte{P}.json', 'w'), ensure_ascii=False, indent=1)
# sottotitoli
def inv(o):
    tn = np.arange(0, o['dur_old']+o['delta_s'], 1/FPS); g = np.array(o['g'])
    def old(t):
        if t < o['L']: return t
        if t < o['L']+o['Vn']: return o['L'] + float(np.interp((t-o['L'])/0.04, np.arange(len(g)), g, right=o['Vo']))
        return t - (o['Vn']-o['Vo'])
    to = np.array([old(t) for t in tn]); return tn, np.maximum.accumulate(to)
INV = {o['nome']: inv(o) for o in meta}
def F(t):
    for o in meta:
        if o['ps_old'] <= t < o['ps_old']+o['dur_old']:
            tn, to = INV[o['nome']]; return o['ps_old'] + o['cum_prima'] + float(np.interp(t-o['ps_old'], to, tn))
    return t + cum_before(t)
def tc(s): h, r = divmod(s, 3600); m, r = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, m, r)
def ps(x): h, m, s = x.split(':'); return int(h)*3600+int(m)*60+float(s)
tx = open(f'{IN}/Letteratura_Lez9_Parte{P}.vtt', encoding='utf-8').read()
def sub(m): return f'{tc(F(ps(m.group(1))))} --> {tc(F(ps(m.group(2))))}'
open(f'{OUT}/Letteratura_Lez9_Parte{P}.vtt', 'w', encoding='utf-8').write(re.sub(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)', sub, tx))
print('ok', P)
