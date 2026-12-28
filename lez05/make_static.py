import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import pieces,plan
TOP=['La carne: struttura e macellazione','La classificazione della carne','Conservazione, salumi e carne processata','Valore nutrizionale e sostenibilità della carne','I prodotti ittici: rischi, classificazione e freschezza','Molluschi, crostacei e conservazione']
Q=json.load(open(HERE+'/quiz_argomenti.json'))
for n in range(1,7):
    P=plan.P1 if n<=3 else plan.P2
    pieces.titolo(n,TOP[n-1],P['T%d'%n])
    pieces.quiz(n,Q['Q%d'%n]['title'],Q['Q%d'%n]['items'],P['Q%d'%n])
    print('T/Q',n,flush=True)
REF=SC+'ref/scambio/caputi/sigle/Sigla_Scienza_alimentazione_15s.mp4'
pieces.kitvideo('SIGLA',REF,'sigla')
pieces.kitvideo('SIGLAF',KIT+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4','sigla')
print('ok')
