import sys; sys.path.insert(0, '/home/user/w/prod')
import pezzi as P
from contenuto import ARGOMENTI
import slides as SLD
if __name__ == '__main__':
    pag = 2
    for k, t, a, b in ARGOMENTI:
        n = sum(1 for s in SLD.S if s['arg'] == k)
        for f in (lambda: P.p_titolo(k), lambda: P.build_prof(k, pag) if hasattr(P, 'build_prof') else P.lib.build_prof(k, pag), lambda: P.p_approf(k), lambda: P.p_mappa(k), lambda: P.p_pillola(k), lambda: P.p_quiz(k)):
            print(f(), flush=True)
        pag += n + 3
    for f in (P.p_sigla, P.p_copertina, P.p_glossario, P.p_ripasso, P.p_mappa_finale, P.p_verifica, P.p_compiti_intro, P.p_compiti, P.p_sigla_fin): print(f(), flush=True)
