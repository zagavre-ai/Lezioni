# Sottotitoli sul video FINALE, solo sulla voce del prof: trascrive i pezzi finali (wav) e mette i termini corretti.
import sys, json, re
from lib import *
FIX = [(r'\bver+n?i[ck]he?\b', 'Wernicke'), (r'\bbroc[aàe]\b', 'Broca'), (r'\bskinn?er\b', 'Skinner'), (r'\bburhaus-?kinner\b', 'Skinner'), (r'\bchomski\b', 'Chomsky'), (r'\bnoam\b', 'Noam'),
       (r'\bhomo sapiens\b', 'Homo sapiens'), (r'\bsapiens\b', 'sapiens'), (r'\bneander ?taliani\b', 'neandertaliani'), (r'\bchimpanz\w+', 'scimpanzé'), (r'\bsettezila\b', 'settemila'), (r'\bsette zila\b', 'settemila'),
       (r'\bvalbuzie\b', 'balbuzie'), (r'\bbalbuzia\b', 'balbuzia'), (r'\bl\'?allazione\b', 'la lallazione'), (r'\bl\'?ad\b', 'LAD'), (r'\bafasia\b', 'afasia'), (r'\bfasia\b', 'afasia')]
def fix(w):
    for a, b in FIX: w = re.sub(a, b, w, flags=re.I)
    return w
def ts(s): h, r = divmod(s, 3600); m, r = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, m, r)
def main(items, out):
    """items = [(wav del pezzo del prof, offset globale s)]"""
    W_ = []
    for f, off in items:
        for t, w in parole_asr(f): W_.append((t + off, fix(w)))
    cues = []; cur = []
    def flush():
        nonlocal cur
        if cur:
            cues.append((cur[0][0], cur[-1][0] + 0.5, ' '.join(w for _, w in cur))); cur = []
    for t, w in W_:
        if cur:
            txt = ' '.join(x for _, x in cur) + ' ' + w
            if t - cur[-1][0] > 0.9 or len(txt) > 70 or t - cur[0][0] > 5.5: flush()
        cur.append((t, w))
    flush()
    with open(out, 'w') as f:
        f.write('WEBVTT\n\n')
        for i, (a, b, tx) in enumerate(cues):
            if i + 1 < len(cues): b = min(b, cues[i + 1][0] - 0.02)
            tx = tx[0].upper() + tx[1:]
            if len(tx) > 42:
                m = tx.rfind(' ', 0, len(tx) // 2 + 8); tx = tx[:m] + '\n' + tx[m + 1:]
            f.write(f'{ts(a)} --> {ts(b)}\n{tx}\n\n')
    print('cue', len(cues))
