import sys;sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
import monta,json
REN={'GLOSS':'GL1','VERIFICA':'VF','FINALE':'FIN'}
for P,L,s in (('P1',monta.P1,'a'),('P2',monta.P2,'b')):
    tl,tot=monta.monta(L,s,f'/work/parte_{P}')
    tl=[[REN.get(n,n),t,l] for n,t,l in tl]
    json.dump(tl,open(f'/work/parte_{P}.timeline.json','w'));print(P,round(tot,1),round(tot/60,2),'min')
