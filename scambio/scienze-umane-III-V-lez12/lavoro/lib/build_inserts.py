import sys,os,json,pickle;sys.path.insert(0,'/home/user/w/lib')
from maps import *
ARG=[(1,'Le norme sociali'),(2,'Le istituzioni, gli status e i ruoli'),(3,'Le organizzazioni e la burocrazia'),(4,'La devianza'),(5,'Le teorie sulla devianza'),(6,'Il controllo sociale e le istituzioni totali')]
def isreal(*names):return all(os.path.exists(VOX+n+'.wav') for n in names)
def run(name,fn,voices,force=False):
    meta=WK+'ins/%s.meta'%name
    real=isreal(*voices) if voices else True
    if os.path.exists(meta) and not force:
        m=pickle.load(open(meta,'rb'))
        if m['real']==real:return
    p=fn()
    np.save(WK+'ins/%s.npy'%name,p.audio)
    pickle.dump(dict(name=p.name,dur=p.dur,video=p.video,kind=p.kind,real=real),open(meta,'wb'));print('fatto',name,round(p.dur,1),'real' if real else 'segnaposto',flush=True)
only=sys.argv[1:]
jobs=[]
jobs.append(('C0',piece_cover_welcome,['A0_BENVENUTO']))
for n,nome in ARG:
    jobs+=[('T%d'%n,lambda n=n,nome=nome:piece_title(n,nome),[]),
      ('A%d'%n,lambda n=n,nome=nome:piece_approf(n,nome),['A%d_APPROF'%n]),
      ('M%d'%n,lambda n=n,nome=nome:piece_mappa(n,nome),['A%d_MAPPA'%n]),
      ('R%d'%n,lambda n=n,nome=nome:piece_pill(n,nome),['A%d_RIPASSO'%n]),
      ('Q%d'%n,lambda n=n,nome=nome:piece_quiz(n,nome),[])]
jobs+=[('G',piece_glossario,['G_GLOSSARIO']),('RF',piece_ripasso_finale,['G_RIPASSO_FINALE']),('MF',piece_mappa_finale,['G_MAPPE_FINALE']),('V',piece_verifica,[]),
('IC',piece_intro_compiti,[]),('Z',piece_compiti,['Z_COMPITI'])]
for name,fn,vo in jobs:
    if only and name not in only:continue
    run(name,fn,vo)
