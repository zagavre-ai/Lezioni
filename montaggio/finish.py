import sys, shutil
from subs import *
import openpyxl
OUT = f'{W}/consegna'; os.makedirs(OUT, exist_ok=True)
def run():
    build_all()
    starts = []; t = 0
    for c in CL: starts.append(t); t += c['n']
    S0 = {c['name']: starts[i] / FPS for i, c in enumerate(CL)}
    cues = make(starts, CL, None)
    def kore(v, t0, text_cues=None):
        ss, st, d = vstarts(v)
        for i, s in enumerate(ss):
            a = t0 + st[i]; b = t0 + (st[i + 1] if i + 1 < len(ss) else d)
            cues.extend(blocks(s, a, b))
    kore('INTRO1', S0['C01_cover'] + 0.6); kore('INDICE1', S0['C02_indice'] + 0.8)
    for T in TOP:
        n = T['n']; kore(AN[n], S0[f'ap{n}'] + 0.8)
        dr = dur(vpath(f'R{n}')); r0 = 5.2; s0 = r0 + dr + 0.5
        kore(f'R{n}', S0[f'C{n}3_pillola'] + r0); kore(f'S{n}', S0[f'C{n}3_pillola'] + s0)
    kore('GL1', S0['C90_glossario'] + 0.8); kore('RF1', S0['C91_ripasso'] + 0.8); kore('VER1', S0['C92_verifica'] + 2.3); kore('FIN1', S0['C93_fine'] + 2.4)
    cues.sort()
    with open(f'{OUT}/Cucina_Lez4_Parte1.vtt', 'w') as f:
        f.write('WEBVTT\n\n')
        for a, b, tx in cues: f.write(f'{vt(a)} --> {vt(b)}\n{tx}\n\n')
    tl = json.load(open(f'{W}/timeline_Parte1.json')); json.dump(tl, open(f'{OUT}/timeline_Parte1.json', 'w'))
    V = f'{W}/Cucina_Lez4_Parte1_1080p.mp4'
    sh(['python3', f'{REPO}/kit/tools/scheda_da_timeline.py', V, f'{OUT}/timeline_Parte1.json', f'{W}/quiz_argomenti.json', 'Gastronomia internazionale 1', f'{OUT}/scheda_pubblicazione_Parte1.json', 'Laboratorio dei servizi enogastronomici – Settore cucina'])
    # verifica di sbarramento
    s = openpyxl.load_workbook(f'{MAT}/Lezione.4.-.Gastronomia.internazionale.1.xlsx').active; items = []
    for r in list(s.iter_rows(values_only=True))[1:]:
        if r[0]: items.append({'p': r[0].strip(), 'a': (r[1] or '').strip(), 'w': [str(x).strip() for x in r[2:] if x]})
    json.dump({'titolo': 'Verifica finale', 'soglia': 0.8, 'inizio_s': S0['C92_verifica'], 'items': items}, open(f'{OUT}/verifica_Parte1.json', 'w'), ensure_ascii=False, indent=1)
    # tabella tagli prof
    rows = ['| Pezzo | Inizio video | Fine video | Ultime parole | Frase finita |', '|---|---|---|---|---|']
    S = trasc()
    for i, c in enumerate(CL):
        if 'iv' in c:
            sg = S[c['b']]; w = fix(sg['testo']).split()[-8:]; a = starts[i] / FPS; b = a + c['n'] / FPS
            rows.append(f"| {c['name']} | {int(a//60)}:{a%60:04.1f} | {int(b//60)}:{b%60:04.1f} | …{' '.join(w)} | sì |")
    open(f'{OUT}/tabella_tagli.md', 'w').write('\n'.join(rows))
    print(len(cues), 'cue'); 
if __name__ == '__main__': run()
