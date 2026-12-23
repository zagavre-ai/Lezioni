import sys,time
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import scenes as S
for f in (S.cover,S.glossario,S.riepilogo,S.mappa_finale,S.verifica_intro):
    t=time.time();f();print(f.__name__,round(time.time()-t),flush=True)
