import sys;sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from scene_piano import *
which=sys.argv[1:]
jobs=[]
for P,L in (('P1',P1),('P2',P2)):
    for n in L:
        jobs.append((P,n))
with Br() as br:
    for P,n in jobs:
        if which and n not in which: continue
        if n in ('SIGLA','FINALE') or n in PROF_SLIDES or n=='D0': continue
        if n=='COVER': r=build_cover(br)
        elif n[0]=='T' and n[1:].isdigit(): r=build_titolo(br,int(n[1:]),P)
        elif n.startswith('AP'): r=build_ap(br,n,pag(P,n))
        elif n.startswith('MAPFIN'): r=build_mapfin(br,P)
        elif n.startswith('MAP'): r=build_map(br,int(n[3:]),P)
        elif n.startswith('RIPFIN'): r=build_ripfin(br,P)
        elif n.startswith('RIP'): r=build_rip(br,int(n[3:]),P)
        elif n[0]=='Q' and n[1:].isdigit(): r=build_quiz(br,int(n[1:]),P)
        elif n=='SPIEGONE': r=build_spiegone(br,P)
        elif n=='GLOSS': r=build_gloss(br,P)
        elif n=='VERIFICA': r=build_verifica(br,P)
        elif n=='CIN': r=build_cin(br,P)
        elif n=='COMPITI': r=build_compiti(br,P)
        else: raise SystemExit('?'+n)
        print(json.dumps(r),flush=True)
