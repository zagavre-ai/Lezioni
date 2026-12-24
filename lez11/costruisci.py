# -*- coding: utf-8 -*-
# Piano della lezione e costruzione dei clip. uso: python3 costruisci.py piano | prof | kore | tutto
import json, os, sys, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voci, motore, scene_kore as K, scene_prof as SP
from dati import *
from concurrent.futures import ProcessPoolExecutor
W = voci.W; CL = f'{W}/clip'; PG = f'{W}/pagine'; os.makedirs(CL, exist_ok=True); os.makedirs(PG, exist_ok=True)
GAIN_PROF = -1.3
KIT = '/home/user/Lezioni/kit'
def piano():
    """lista ordinata di clip: (id, tipo, parametri)"""
    L = [('SIGLA', 'file', dict(f=f'{KIT}/sigle/Sigla_Scienza_alimentazione_15s.mp4')), ('COPERTINA', 'copertina', {}), ('INTRO', 'prof', dict(arg=0)), ('ARGOMENTI', 'argomenti', {})]
    seq = {
     1: ['P:A1_P1', 'A:A1_APPROF', 'M:M1', 'R:P1', 'Q'],
     2: ['P:A2_P1', 'A:A2_APPROF1', 'RIT', 'P:A2_P2', 'A:A2_APPROF2', 'M:M2', 'R:P2', 'Q'],
     3: ['P:A3_P1', 'A:A3_APPROF', 'M:M3', 'R:P3', 'Q'],
     4: ['P:A4_P1', 'A:A4_APPROF1', 'RIT', 'P:A4_P3', 'A:A4_APPROF2', 'M:M4', 'R:P4', 'Q'],
     5: ['P:A5_P1', 'A:A5_APPROF1', 'RIT', 'P:A5_P2', 'A:A5_APPROF2', 'RIT', 'P:A5_P3', 'A:A5_APPROF3', 'RIT', 'P:A5_P4', 'M:M5', 'R:P5', 'Q'],
    }
    nrit = 0
    for a in range(1, 6):
        L.append((f'T{a}', 'titolo', dict(n=a)))
        for x in seq[a]:
            if x.startswith('P:'): L.append((x[2:], 'prof', dict(arg=a)))
            elif x.startswith('A:'): L.append((x[2:], 'approf', dict(k=x[2:])))
            elif x.startswith('M:'): L.append(('MAPPA_' + x[2:], 'mappa', dict(mk=x[2:])))
            elif x.startswith('R:'): L.append(('PILLOLA_' + x[2:], 'pillola', dict(pk=x[2:], arg=a)))
            elif x == 'Q': L.append((f'QUIZ{a}', 'quiz', dict(arg=a)))
            elif x == 'RIT': nrit += 1; L.append((f'RITORNO{nrit}', 'ritorno', {}))
    L += [('GLOSSARIO', 'glossario', {}), ('RIPASSO_FIN', 'ripasso', {}), ('MAPPA_FIN', 'mappafin', {}), ('VERIFICA', 'verifica', {}),
          ('SIGLA_FIN', 'file', dict(f=f'{KIT}/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')), ('COMPITI', 'compiti', {})]
    # numeri di pagina
    pag = 1
    for i, (cid, tipo, p) in enumerate(L):
        p['pag0'] = pag
        if tipo == 'prof': n = len(SP.impagina(cid, pag)['slides'])
        elif tipo in ('file',): n = 0
        elif tipo == 'quiz': n = len(QUIZ[p['arg']])
        elif tipo == 'verifica': n = 6
        elif tipo == 'compiti': n = 6
        else: n = 1
        p['npag'] = n; pag += n
    return L
def mix_audio(audio, dur, out):
    """mix delle voci/suoni + un letto continuo molto basso (mai pause mute) """
    ins = ['-stream_loop', '-1', '-i', f'{W}/suoni/bed.wav']; flt = ['[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=20dB[a0]']
    for k, (t, w, db) in enumerate(audio, 1):
        ins += ['-i', w]; ms = int(round(t * 1000))
        if 'tic.wav' in w: db += 14
        flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[a{k}]')
    n = len(audio) + 1
    fc = ';'.join(flt) + ';' + ''.join(f'[a{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0:dropout_transition=0,atrim=0:{dur:.3f},apad=whole_dur={dur:.3f}[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[a]', '-c:a', 'pcm_s16le', out], check=True)
def scena(cid, tipo, p):
    n = f'S_{cid}'; pag = p['pag0']
    if tipo == 'titolo': return K.titolo(n, p['n'], ARG_TITOLI[p['n']], pag)
    if tipo == 'ritorno': return K.ritorno(n, pag)
    if tipo == 'copertina': return K.copertina(n, pag)
    if tipo == 'argomenti': return K.argomenti(n, pag)
    if tipo == 'approf': return K.approf(n, p['k'], pag)
    if tipo == 'mappa': return K.mappa(n, p['mk'], pag)
    if tipo == 'pillola': return K.pillola(n, p['pk'], ARG_TITOLI[p['arg']], pag)
    if tipo == 'quiz': return K.quiz(n, p['arg'], pag)
    if tipo == 'glossario': return K.glossario(n, pag)
    if tipo == 'ripasso': return K.ripasso_fin(n, pag)
    if tipo == 'mappafin': return K.mappa_fin(n, pag)
    if tipo == 'verifica': return K.verifica(n, pag)[0]
    if tipo == 'compiti': return K.compiti(n, pag)
ARG_TITOLI = {1: 'I micronutrienti', 2: 'Le vitamine', 3: 'I sali minerali', 4: 'L’acqua', 5: 'Biomolecole, fitocomposti e fattori antinutrizionali'}
def fai_clip(spec):
    cid, tipo, p = spec; out = f'{CL}/{cid}.mp4'
    if os.path.exists(out + '.ok'): return cid
    if tipo == 'file':
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p['f'], '-vf', 'scale=1920:1080:flags=lanczos,fps=30,format=yuv420p,fade=t=in:st=0:d=0.35:color=0x0B1530', '-af', 'aresample=48000,aformat=channel_layouts=stereo', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out], check=True)
    elif tipo == 'prof':
        SP.scena_prof(cid, p['arg'], p['pag0'], GAIN_PROF); shutil.copy(f'{SP.OUT}/{cid}_clip.mp4', out)
    else:
        sc = K.finalizza(scena(cid, tipo, p)); dur = sc['dur']
        muto = f'{CL}/{cid}_muto.mp4'; aud = f'{CL}/{cid}.wav'
        pt = None
        motore.rendi(sc['html'], dur, muto, eventi=sc.get('eventi'), continuo=sc.get('continuo', False))
        mix_audio(sc['audio'], dur, aud)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', muto, '-i', aud, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out], check=True)
        # pagine per la dispensa
        ts = sc.get('pagine_t') or [sc.get('finale_t') or (dur - 1.2)]
        if tipo in ('titolo', 'ritorno'): ts = [dur - 0.9]
        if tipo in ('copertina', 'argomenti'): ts = [dur - 1.0]
        if tipo in ('approf', 'pillola', 'glossario', 'ripasso'): ts = [dur - 1.2]
        os.makedirs(f'{PG}/{cid}', exist_ok=True)
        motore.png(sc['html'], ts, [f'{PG}/{cid}/p{i+1}.png' for i in range(len(ts))])
        os.remove(muto)
    open(out + '.ok', 'w').close(); return cid
if __name__ == '__main__':
    L = piano(); cmd = sys.argv[1] if len(sys.argv) > 1 else 'piano'
    if cmd == 'piano':
        for cid, tipo, p in L: print(f"{cid:16s} {tipo:10s} pag {p['pag0']}-{p['pag0']+max(p['npag'],1)-1}")
        print('pagine totali', L[-1][2]['pag0'] + L[-1][2]['npag'] - 1)
    else:
        sel = [x for x in L if (cmd == 'tutto') or (cmd == 'prof' and x[1] == 'prof') or (cmd == 'kore' and x[1] not in ('prof',)) or x[0] in sys.argv[2:] and cmd == 'uno']
        with ProcessPoolExecutor(3) as ex:
            for r in ex.map(fai_clip, sel): print('fatto', r, flush=True)
