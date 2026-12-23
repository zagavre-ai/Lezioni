# uso: python3 run_all_kore.py g1|g2  (g1: titoli, quiz, pillole, mappe; g2: approfondimenti, cover, glossario, ripassi, verifica, compiti, spiegone)
import sys,time,os
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import scenes as S
g=sys.argv[1];W=S.W
def go(f,*a):
    t=time.time();f(*a);print(f.__name__,a,round(time.time()-t),'s',flush=True)
if g=='g1':
    for n in range(1,6): go(S.title,n);go(S.quiz,n);go(S.pillola,n);go(S.mappa,n)
else:
    for a in ['A1_COTONI','A1B_WATTEAU','A2_ROCOCO','A3_NEOCLASSICO','A3B_BAUTA','A4_SANSCULOTTES','A5_CONSOLATO']: go(S.appro,a)
    for f in (S.cover,S.glossario,S.riepilogo,S.mappa_finale,S.verifica_intro,S.compiti_intro,S.compiti): go(f)
    while not all(os.path.exists(W+'pz/M%d.mkv.ok'%n) for n in (1,2,3)) or any(os.path.getmtime(W+'pz/M%d.mkv'%n)<float(os.environ.get('SINCE','0')) for n in (1,2,3)): time.sleep(10)
    go(S.spiegone)
