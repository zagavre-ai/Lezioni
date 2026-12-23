import sys,time
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import scenes as S
def go(f,*a):
    t=time.time()
    try: f(*a);print(f.__name__,a,round(time.time()-t),'s',flush=True)
    except Exception as e: print('ERR',f.__name__,a,repr(e),flush=True)
for n in range(1,6):
    go(S.title,n);go(S.quiz,n);go(S.pillola,n);go(S.mappa,n)
for a in ['A1_COTONI','A1B_WATTEAU','A2_ROCOCO','A3_NEOCLASSICO','A3B_BAUTA','A4_SANSCULOTTES','A5_CONSOLATO']: go(S.appro,a)
for f in (S.cover,S.glossario,S.riepilogo,S.mappa_finale,S.verifica_intro,S.compiti_intro,S.compiti): go(f)
