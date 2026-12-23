import sys,json
sys.path.insert(0,'/work/build')
from prof2 import *
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg=2; plan={}
    for a in ARG:
        n=a['n']; k=len(paginate(br,cards_topic(n)))
        pg+=1   # scheda titolo
        plan[n]=pg; pg+=k
        pg+=1   # approfondimento
        if a['mappa']: pg+=1
        pg+=1   # pillola
        pg+=1   # quiz
        plan[f'dopo{n}']=pg
    plan['glossario']=pg; plan['ripasso']=pg+1; plan['mappafinale']=pg+2; plan['verifica']=pg+3; plan['compiti']=pg+4
    json.dump(plan,open('/work/out/pagine.json','w'),indent=1); print(plan)
    br.close()
