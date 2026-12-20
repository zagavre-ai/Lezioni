from common import *
import pages,pieces,asr,json
trs=asr.Tr()
pages.build_prof_pages(trs)
json.dump(pages.JOBS,open(W+'/pg/jobs.json','w'))
for a,sc in pages.SCREENS.items():
    for s in sc: print(a,s['pagina'],[round(t,1) for _,t in s['cards']],s['title'][:30])
