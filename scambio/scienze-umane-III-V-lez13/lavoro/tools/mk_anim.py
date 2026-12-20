import sys,re,json,os;sys.path.insert(0,'/home/user/lav/tools')
import align,anim
V={x['nome']:x['testo'] for x in json.load(open('/home/user/lav/voci/testi_voci.json'))}
def sents(t): return [s.strip() for s in re.split(r'(?<=[.?!])\s+',t) if s.strip()]
K={'A1':("Approfondimento · Le forme storiche"),'A2':'Approfondimento · Tre sguardi sulla scala','A3':'Approfondimento · Come cambia la scala','A4':'Approfondimento · Che cosa vuol dire essere poveri'}
TT={'A1':'Le forme storiche della stratificazione','A2':'Marx, Weber e i funzionalisti','A3':'Classi medie e mobilità sociale','A4':'Le dimensioni della povertà'}
def spec(k):
    ss=sents(V[k+'_APPROF']); tm,D,real=align.segtimes(k+'_APPROF',ss)
    D=D+1.2
    return dict(scene=k,kick=K[k],title=TT[k],segs=[[a,b,s] for (a,b),s in zip(tm,ss)],dur=round(D,2),real=real,n=len(ss))
if __name__=='__main__':
    for k in sys.argv[1:]:
        sp=spec(k);print(k,sp['n'],sp['dur'],sp['real'])
        anim.render(sp,f'/home/user/lav/build/{k}_anim.mp4' if sp['real'] else f'/home/user/lav/build/{k}_anim_ph.mp4',fps=24)

def spec_GL():
    ss=sents(V['GLOSSARIO']); tm,D,real=align.segtimes('GLOSSARIO',ss)
    return dict(scene='GL',kick='Glossario',title='Le parole da ricordare',segs=[[a,b,s] for (a,b),s in zip(tm,ss)],dur=round(D+1.0,2),real=real)
def spec_CP():
    C=[x for x in re.split(r'(?=Compito (?:due|tre|quattro)\.)|(?=Svolgi i compiti)',V['COMPITI']) if x.strip()]
    tm,D,real=align.segtimes('COMPITI',C)
    return dict(scene='CP',kick='Compiti',title='',segs=[[a,b,s.strip()] for (a,b),s in zip(tm,C)],dur=round(D+1.0,2),real=real)
