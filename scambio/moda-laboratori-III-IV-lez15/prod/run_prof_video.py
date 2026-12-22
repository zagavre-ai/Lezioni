import sys; sys.path.insert(0,'/home/user/w/prod')
import prof, frasi as F, json, os, time
from engine import *
import contenuti as C
ARGLAB={0:'LA LEZIONE',1:'COMMESSA DI TAGLIO E PIANIFICAZIONE',2:'STESURA DEL MATERASSO',3:'TECNICHE DI TAGLIO',4:'POST TAGLIO E CONFEZIONAMENTO'}
ARGTIT={1:C.ARG[0][0],2:C.ARG[1][0],3:C.ARG[2][0],4:C.ARG[3][0]}
def figh(n):
    import figs; return figs.get(n)
ids=sys.argv[1:] or [p[0] for p in F.PEZZI]
pag=json.load(open('/home/user/w/out/pagine.json')) if os.path.exists('/home/user/w/out/pagine.json') else {}
with Browser() as br:
    for pid in ids:
        pl=prof.piano_pezzo(pid); arg=pl['arg']
        p0=pag.get(pid,1)
        sl,_=prof.slides_da_cards(pl,p0,arg,figh)
        params=dict(label=ARGLAB[arg],title=ARGTIT.get(arg,C.TITOLO),slides=sl)
        t=time.time()
        n=render_scene(br,'/home/user/w/prod/prof.html',params,pl['dur'],f'/home/user/w/out/sc_{pid}.mp4',f'/home/user/w/out/tmp_{pid}')
        prof.tondo_pezzo(pl,f'/home/user/w/out/tn_{pid}.mp4')
        prof.comporre(f'/home/user/w/out/sc_{pid}.mp4',f'/home/user/w/out/tn_{pid}.mp4',f'/home/user/w/out/aud/{pid}.wav',f'/home/user/w/out/{pid}.mp4')
        json.dump(dict(slides=[dict(t0=s['t0'],pagina=s['pagina'],cards=[c['html'] for c in s['cards']]) for s in sl],dur=pl['dur']),open(f'/home/user/w/out/{pid}.json','w'),ensure_ascii=False)
        print(pid,'frame unici',n,'durata',round(pl['dur'],1),'in',round(time.time()-t),'s',flush=True)
