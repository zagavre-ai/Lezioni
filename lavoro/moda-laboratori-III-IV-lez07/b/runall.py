import sys,os,json
sys.path.insert(0,'/home/user/w/b')
import prof
T=['Il confezionamento industriale','Punti di cucitura e cuciture','Macchine da cucire e automazione','I componenti standardizzati','Il ciclo di confezione e la qualità']
P1=[('A1',2,32,T[0],['sagome','scheda tecnica','capo campione','scheda del ciclo di confezione','assemblaggio']),
 ('A2a',33,55,T[1],['punto di cucitura','sei classi di punti','da cento a seicento','punto annodato','sopraggitto']),
 ('A2b',56,102,T[1],['sottoclassi','lunghezza del punto','densità: punti al centimetro','contapunti','righello millimetrato']),
 ('A2c',103,213,T[1],['cucitura','taglio vivo','cucitura aperta, chiusa, a incastro','impuntura','a riva e a piedino']),
 ('A3a',214,258,T[2],['macchine a base piana','macchine a braccio','macchine a colonna','monoblocco','tagliacuci industriali']),
 ('A3b',259,275,T[2],['unità automatiche','tasche a filetto','asole e bottoni','bordatori','orlatori'])]
P2=[('A4a',276,365,T[3],['standardizzazione','tasca a toppa','tasca a filetto','cerniera','labbro']),
 ('A4b',366,432,T[3],['passanti','fascioni (cinture)','orli','sottopunto','travetta']),
 ('A4c',433,450,T[3],['asole','occhiello','vergolina','dima','tessuto di rinforzo']),
 ('A4d',451,466,T[3],['bottoni','attaccatura','bottone con gambo','bottone da jeans','bottone a pressione']),
 ('A5a',467,493,T[4],['scheda del ciclo','fasi di lavoro','operatori','stiro intermedio e finale','controllo di linea']),
 ('A5b',494,542,T[4],['cucirino','ago','tensione','affrancatura','fili volanti'])]
if __name__=='__main__':
    os.makedirs('/home/user/w/out',exist_ok=True)
    for part,L in ((1,P1),(2,P2)):
        page=1
        for pid,i0,i1,t,kw in L:
            f=f'/home/user/w/out/{pid}.json'
            if os.path.exists(f):
                page+=len(json.load(open(f))['slides']); continue
            ns,d=prof.build(pid,i0,i1,t,kw,page); page+=ns
            print(pid,ns,d,flush=True)
    open('/home/user/w/out/.fatto','w').write('ok')
