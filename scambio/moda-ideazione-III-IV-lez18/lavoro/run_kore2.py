import sys,time
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import scenes as S
for a in ['A1_COTONI','A1B_WATTEAU','A2_ROCOCO','A3_NEOCLASSICO','A3B_BAUTA','A4_SANSCULOTTES','A5_CONSOLATO']:
    t=time.time();S.appro(a);print(a,round(time.time()-t),flush=True)
t=time.time();S.spiegone();print('S',round(time.time()-t),flush=True)
