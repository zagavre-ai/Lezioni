import json, sys, re, textwrap
sys.path.insert(0, '/tmp/w/prod')
from engine import *
from lez import *
import vox, spec_voci, seg_info
TL = json.load(open(f'{W}/out/timeline_Parte1.json')); ST = {n: (t, d) for n, t, d in TL}
SD = {p['name']: p for p in json.load(open(f'{PR}/slides.json'))}
strip = lambda h: re.sub(r'<[^>]+>', '', h).replace('&gt;', '>').strip()
cues = []   # (start, end, text)
def add_voice(n, vn, L0, texts=None, extra_end=None):
    t0 = ST[n][0]; sents = texts or vox.split_sents(vox.TXT[vn]); st, D, ph = vox.sentence_starts(vn, sents)
    for i, s in enumerate(sents):
        a = t0 + L0 + st[i]; b = t0 + L0 + (st[i + 1] if i + 1 < len(st) else D) - 0.05
        cues.append((a, b, s))
for n, (t0, d) in ST.items():
    if n in SD:
        p = SD[n]
        for s in p['slides']:
            for i, c in enumerate(s['cards']):
                a = t0 + HP + c['t']; b = t0 + HP + (s['cards'][i + 1]['t'] if i + 1 < len(s['cards']) else s['t1']) - 0.1
                cues.append((a, b, strip(c['html'])))
    elif n == 'COP': add_voice(n, 'A0_BENVENUTO', 1.0)
    elif n in seg_info.INS:
        vn = seg_info.INS[n][0]; add_voice(n, vn, 0.6)
        D = vox.dur(vn); cues.append((t0 + 0.6 + D + 0.5, t0 + 0.6 + D + 0.5 + vox.dur('RITORNO'), 'Ora torniamo dalla professoressa.'))
    elif re.fullmatch(r'M\d', n): add_voice(n, n + '_MAPPA', 0.7)
    elif re.fullmatch(r'PIL\d', n):
        k = int(n[3]); add_voice(n, f'P{k}_PILLOLA', 3.9, [v for s, v in spec_voci.PIL[k]])
    elif re.fullmatch(r'Q\d', n): add_voice(n, 'QUIZ_INTRO', 4.0)
    elif n == 'VERIFICA': add_voice(n, 'VERIFICA_INTRO', 4.0)
    elif n == 'GLOSS': add_voice(n, 'GLOSSARIO', 1.0)
    elif n == 'RIPASSO': add_voice(n, 'RIPASSO_FINALE', 1.2)
    elif n == 'MAPPAFIN': add_voice(n, 'MAPPA_FINALE', 0.8)
    elif n == 'COMPITI': add_voice(n, 'COMPITI', 0.5)
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h:02d}:{m:02d}:{s:06.3f}'
out = ['WEBVTT', '']; k = 0
for a, b, txt in sorted(cues):
    words = txt.split(); 
    # blocchi di al massimo 2 righe da 42 caratteri
    import math
    nch = max(math.ceil(len(txt) / 84), math.ceil((b - a) / 4.5), 1); per = math.ceil(len(words) / nch)
    chunks = [' '.join(words[i:i + per]) for i in range(0, len(words), per)]
    tot = sum(len(c) for c in chunks); x = a
    for c in chunks:
        dd = (b - a) * len(c) / tot; e = min(b, x + dd)
        if e - x < 0.2: x = e; continue
        k += 1; out += [str(k), f'{ts(x)} --> {ts(e)}', '\n'.join(textwrap.wrap(c, 42)), '']; x = e
open(f'{W}/out/Scienza_e_cultura_dell_alimentazione_Lez7_Parte1_1080p.vtt', 'w').write('\n'.join(out)); print(k, 'cue')
