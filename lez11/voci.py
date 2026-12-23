# -*- coding: utf-8 -*-
# Voci Kore: se esiste vox/NOME.wav (dalla master) si usa quella (normalizzata -16 LUFS); altrimenti un segnaposto di durata stimata.
import os, json, subprocess, re
W = '/tmp/claude-0/s/509569554591/scratchpad/w'
VOX = f'{W}/vox'; SEG = f'{W}/vox_seg'; NORM = f'{W}/vox_norm'
for d in (VOX, SEG, NORM): os.makedirs(d, exist_ok=True)
TESTI = {v['nome']: v['testo'] for v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'testi_voci.json')))}
def e_reale(n): return os.path.exists(f'{VOX}/{n}.wav')
def wav(n):
    """percorso del wav pronto al montaggio (normalizzato)"""
    out = f'{NORM}/{n}.wav'
    if os.path.exists(out): return out
    if e_reale(n):
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{VOX}/{n}.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000','-ac','1',out],check=True)
    else:
        d = max(1.0, len(TESTI[n].split()) / 2.7)
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'sine=f=220:d={d:.2f}','-af','volume=0.05,aresample=48000',out],check=True)
    return out
def dur(n):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav(n)],capture_output=True,text=True).stdout)
def norm(s): return re.sub(r"[^\w]", "", s.lower())
def tempi(n, ancore):
    """[(inizio, fine)] per ogni ancora (sottostringa del testo, in ordine): ASR se c'e', altrimenti proporzionale alla posizione nel testo"""
    D = dur(n); testo = TESTI[n]; j = f'{SEG}/{n}.json'
    pos_c = []; p = 0
    for a in ancore:
        k = testo.find(a, p)
        if k < 0: k = testo.find(a)
        assert k >= 0, (n, a)
        pos_c.append(k); p = k + 1
    if e_reale(n) and os.path.exists(j):
        seg = json.load(open(j)); P = []
        for s_ in seg:
            cur = None
            for t, w in s_['parole']:
                if w.startswith(' ') or cur is None:
                    if cur: P.append(cur)
                    cur = [t, w.strip()]
                else: cur[1] += w
            if cur: P.append(cur)
        P = [(t, norm(w)) for t, w in P]; starts = []; pos = 0
        for a in ancore:
            ws = [norm(x) for x in a.split()][:3]; ws = [w for w in ws if w]; ok = None
            for i in range(pos, len(P) - len(ws) + 1):
                if all(P[i+k][1] == ws[k] for k in range(len(ws))): ok = i; break
            if ok is None:
                for i in range(pos, len(P)):
                    if P[i][1] == ws[0]: ok = i; break
            if ok is None: starts = None; break
            starts.append(P[ok][0]); pos = ok + 1
        if starts:
            return [(max(0, s0 - 0.05), (starts[k+1] - 0.05 if k + 1 < len(starts) else D)) for k, s0 in enumerate(starts)]
    L = len(testo); st = [D * c / L for c in pos_c]
    return [(st[k], st[k+1] if k + 1 < len(st) else D) for k in range(len(st))]
