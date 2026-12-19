# -*- coding: utf-8 -*-
# Montaggio dell'intera videolezione: genera i pezzi con voce, li unisce a gruppi con dissolvenze e jingle.
import os, sys, json, shutil, subprocess
sys.path.insert(0, '/home/user/w/b')
import contenuti as c, scene, slides, blu, join as J
from scene import OUT, sh, dur_of, sent_times, norm_voice, mux, render_states, vox
SIG = '/home/user/w/model/scambio/mazzotti/sigle/Sigla_Psicologia_15s.mp4'
FIN = '/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
MARKS = {'AP1a': [1, 3, 5], 'AP1b': [1, 2, 3, 4, 6], 'AP2': [1, 2, 3, 4, 6], 'AP3': [1, 2, 3, 4, 5], 'AP4': [1, 2, 3, 4], 'AP5': [0, 1, 2, 3, 4]}
KIND = {n: (k, a) for a, L in c.APPROF.items() for (n, t, k) in L}
TIT = {n: t for a, L in c.APPROF.items() for (n, t, k) in L}
PAGE = json.load(open('/home/user/w/b/pagine.json'))
def cached(out, key):
    kf = out + '.key'
    if os.path.exists(out) and os.path.exists(kf) and open(kf).read() == key: return True
    return False
def setkey(out, key): open(out + '.key', 'w').write(key)
def voice_slice(name, i0, i1, out):
    st, d = sent_times(name); a = st[i0][0]; b = st[i1][1] + 0.05
    sh(['ffmpeg','-v','error','-y','-i',norm_voice(name),'-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-c:a','pcm_s16le',out]); return out, a, b - a
def scenes(R):
    P = {}
    # approfondimenti
    for n, (kind, arg) in KIND.items():
        st, d = sent_times(n); dur = round(0.8 + d + 1.2, 2); out = f'{OUT}/sc/{n}.mkv'; key = f'{dur}'
        if not cached(out, key):
            htm, ni = scene.approf_html(kind, arg, TIT[n], PAGE[n])
            states = [(0.0, 0)] + [(0.8 + st[m][0], k + 1) for k, m in enumerate(MARKS[n])] + [(dur - 1.0, 99)]
            states[-1] = (dur - 1.0, ni + 1) if False else states[-1]
            render_states(R, htm, n, states, dur, out + '.v.mp4'); mux(out + '.v.mp4', [(0.8, norm_voice(n), 0)], dur, out); os.remove(out + '.v.mp4'); setkey(out, key)
        P[n] = (out, dur)
    # schemi di ripasso (voce spezzata per righe + 2,2 s per ripetere)
    for i in range(1, 6):
        n = f'S{i}'; st, d = sent_times(n); gap = 2.2
        ss = [(a, b + 0.05) for a, b in st]; vd = sum(b - a for a, b in ss) + gap * len(ss); dur = round(0.8 + vd + 3.0, 2)
        out = f'{OUT}/sc/{n}.mkv'; key = f'{dur}'
        if not cached(out, key):
            fl = []; nv = norm_voice(n)
            for k, (a, b) in enumerate(ss): fl.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,apad=pad_dur={gap}[s{k}]")
            sh(['ffmpeg','-v','error','-y','-i',nv,'-filter_complex',';'.join(fl) + ';' + ''.join(f'[s{k}]' for k in range(len(ss))) + f'concat=n={len(ss)}:v=0:a=1[o]','-map','[o]',f'{OUT}/sc/{n}_v.wav'])
            states = [(0.0, 0)]; t = 0.8
            for k, (a, b) in enumerate(ss): states.append((t, k + 1)); t += (b - a) + gap
            states.append((t, 99))
            render_states(R, scene.schema_html(i - 1, PAGE[n]), n, states, dur, out + '.v.mp4'); mux(out + '.v.mp4', [(0.8, f'{OUT}/sc/{n}_v.wav', 0)], dur, out); os.remove(out + '.v.mp4'); setkey(out, key)
        P[n] = (out, dur)
    # glossario
    st, d = sent_times('GLOSS'); dur = round(0.8 + d + 1.5, 2); out = f'{OUT}/sc/GL.mkv'
    if not cached(out, f'{dur}'):
        states = [(0.0, 0)] + [(0.8 + st[k + 1][0], k + 1) for k in range(10)] + [(dur - 1.2, 99)]
        render_states(R, scene.gloss_html(PAGE['GLOSS']), 'GL', states, dur, out + '.v.mp4'); mux(out + '.v.mp4', [(0.8, norm_voice('GLOSS'), 0)], dur, out); os.remove(out + '.v.mp4'); setkey(out, f'{dur}')
    P['GL'] = (out, dur)
    # mappa del prof (ramo per ramo, poi ferma 4 s)
    st, d = sent_times('MAPPA'); dur = round(0.8 + d + 0.5 + 4.0, 2); out = f'{OUT}/sc/MAP.mkv'
    if not cached(out, f'{dur}'):
        states = [(0.0, 0)] + [(0.8 + st[k + 1][0], k + 1) for k in range(7)] + [(0.8 + d + 0.5, 99)]
        render_states(R, scene.map_html(PAGE['MAPPA']), 'MAP', states, dur, out + '.v.mp4'); mux(out + '.v.mp4', [(0.8, norm_voice('MAPPA'), 0)], dur, out); os.remove(out + '.v.mp4'); setkey(out, f'{dur}')
    P['MAP'] = (out, dur)
    # compiti (voce unica COMPITI divisa in due schede)
    st, d = sent_times('COMPITI')
    for k, (i0, i1, marks) in enumerate([(0, 3, [(1, 1), (3, 2)]), (4, 8, [(5, 1), (7, 2), (8, 3)])]):
        n = f'CP{k+1}'; wav, a0, L = voice_slice('COMPITI', i0, i1, f'{OUT}/sc/{n}.wav'); dur = round(0.8 + L + 1.0, 2); out = f'{OUT}/sc/{n}.mkv'
        if not cached(out, f'{dur}'):
            states = [(0.0, 0)] + [(0.8 + st[m][0] - a0, s) for m, s in marks]
            render_states(R, scene.compiti_html(k, PAGE[f'COMP{k+1}']), n, states, dur, out + '.v.mp4'); mux(out + '.v.mp4', [(0.8, wav, 0)], dur, out); os.remove(out + '.v.mp4'); setkey(out, f'{dur}')
        P[n] = (out, dur)
    # copertina con voce di benvenuto (senza riquadro)
    d = dur_of(vox('BENV')); dur = round(0.7 + d + 0.9, 2); out = f'{OUT}/sc/COV_V.mkv'
    if not cached(out, f'{dur}'):
        render_states(R, scene.cover_html(False), 'COV_V', [(0.0, 0)], dur, out + '.v.mp4'); mux(out + '.v.mp4', [(0.7, norm_voice('BENV'), 0)], dur, out); os.remove(out + '.v.mp4'); setkey(out, f'{dur}')
    P['COV_V'] = (out, dur)
    return P
def ordine(P, B):
    """gruppi di pezzi nell'ordine della lezione: [(nome_gruppo, [(nome, file, durata)])]"""
    g = [('G0', [('SIG', SIG, 15.0), ('COV_V',) + P['COV_V'], ('COV_P',) + B['prof0']])]
    for i in range(1, 6):
        L = [(f'T{i}',) + B[f'T{i}'], (f'P{i}',) + B[f'prof{i}']]
        L += [(n,) + P[n] for (n, t, k) in c.APPROF[i - 1]]
        L += [(f'R{i}',) + B[f'R{i}'], (f'S{i}',) + P[f'S{i}'], (f'Q{i}',) + B[f'Q{i}']]
        g.append((f'G{i}', L))
    g.append(('G6', [('GL',) + P['GL'], ('RF',) + B['RF'], ('MAP',) + P['MAP'], ('VER',) + B['VER'], ('FIN', FIN, 5.0), ('CI',) + B['CI'], ('CP1',) + P['CP1'], ('CP2',) + P['CP2']]))
    return g
def monta(G, final_out):
    gf = []; inner = {}
    for name, L in G:
        o = f'{OUT}/g_{name}.mkv'; st, tot = J.join([f for _, f, _ in L], o); inner[name] = ([n for n, _, _ in L], st, tot); gf.append(o)
    st_g, tot = J.join(gf, final_out, final=True)
    tl = []
    for (name, L), s0 in zip(G, st_g):
        names, st, t = inner[name]
        for n, s in zip(names, st): tl.append([n, round(s0 + s, 3), None])
    tl.sort(key=lambda x: x[1])
    for i, x in enumerate(tl): x[2] = round((tl[i + 1][1] if i + 1 < len(tl) else tot) - x[1], 3)
    return tl, tot
if __name__ == '__main__':
    R = slides.Renderer(); P = scenes(R); R.close()
    B = {k: v for k, v in blu.build().items()}
    for bi in range(0, 6):
        f = f'{OUT}/prof{bi}.mkv'; B[f'prof{bi}'] = (f, dur_of(f))
    G = ordine(P, B)
    tl, tot = monta(G, '/home/user/w/out/lezione.mp4')
    json.dump(tl, open('/home/user/w/out/timeline_Parte1.json', 'w'), ensure_ascii=False, indent=1)
    print('durata', round(tot, 1)); print(tl)
