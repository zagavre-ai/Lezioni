from common import *
import pages,pieces,asr,slides
trs=asr.Tr(); pages.build_prof_pages(trs)
pieces.prof_piece('A0','A0',[(W+'/pg/cover1.png',0)],frame:=round((slides.CLIPS['A0'][1]-slides.CLIPS['A0'][0])*30)/30)
for a in ('A1','A2','A3'):
    st=[]
    for s in pages.SCREENS[a]:
        for p,(tx,t) in zip(s['pngs'],s['cards']): st.append((p,t))
    st[0]=(st[0][0],0.0)
    d=round((slides.CLIPS[a][1]-slides.CLIPS[a][0])*30)/30
    pieces.prof_piece(a,a,st,d)
    print(a,'ok',flush=True)
open(W+'/prof.fatto','w').write('1')
