import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_kore as K, motore
P = '/tmp/claude-0/s/509569554591/scratchpad/w/prova'; os.makedirs(P, exist_ok=True)
S = {}
S['titolo'] = (K.titolo('t_prova', 2, 'Le vitamine', 5), [3.5])
S['ritorno'] = (K.ritorno('r_prova', 6), [3.0])
S['cop'] = (K.copertina('c_prova', 1), [None])
S['arg'] = (K.argomenti('a_prova', 2), [None])
for k in ('A2_APPROF1', 'A4_APPROF1', 'A5_APPROF3'): S[k] = (K.approf('ap_' + k, k, 7), [None])
for m in ('M1', 'M2', 'M3', 'M4', 'M5'): S[m] = (K.mappa('m_' + m, m, 9), [None])
S['pill'] = (K.pillola('p_prova', 'P2', 'Le vitamine', 10), [None])
S['quiz'] = (K.quiz('q_prova', 2, 11), [None])
S['glos'] = (K.glossario('g_prova', 12), [None])
S['rip'] = (K.ripasso_fin('rp_prova', 13), [None])
S['mfin'] = (K.mappa_fin('mf_prova', 14), [None])
v, Q = K.verifica('v_prova', 15); S['ver'] = (v, [None])
S['comp'] = (K.compiti('co_prova', 16), [None])
sel = sys.argv[1:] or list(S)
for k in sel:
    sc, _ = S[k]; d = sc['dur']
    ts = {'titolo': [3.5], 'ritorno': [d-0.8]}.get(k) or ([d - 1.2] if 'finale_t' in sc or k.startswith('M') else [d * 0.55, d - 1.2])
    if k == 'quiz': ts = [4.4 + 3.0, 4.4 + 9.0]
    if k == 'ver': ts = [d - 25, d - 12]
    if k == 'comp': ts = [8.0, d - 3]
    motore.png(sc['html'], ts, [f'{P}/{k}_{i}.png' for i in range(len(ts))])
    print(k, round(d, 1), flush=True)
