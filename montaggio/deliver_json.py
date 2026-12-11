import sys,json,openpyxl;sys.path.insert(0,'/tmp/claude-0/s/935009257754/scratchpad/w/build')
from contents import *
E1={
'T1':["Razionalizzare significa ridurre i costi e gli spazi e rendere tutto omogeneo, per renderlo funzionale.","Nell'Hufeisensiedlung gli edifici hanno una disposizione a ferro di cavallo e creano una corte interna protetta.","Il complesso residenziale di Berlino è stato progettato da Bruno Taut e Martin Wagner tra il 1925 e il 1933.","La decorazione superflua si esclude in nome della standardizzazione costruttiva e dell'efficienza economica.","I CIAM sono i Congressi internazionali di architettura moderna, che diffondono le idee dell'architettura moderna."],
'T2':["Il Padiglione tedesco è stato progettato da Mies van der Rohe per l'Esposizione internazionale di Barcellona del 1929.","Il padiglione poggia su un basamento in travertino ed è coperto da una lastra rettangolare in cemento armato.","Otto sottili pilastri d'acciaio cromato a sezione cruciforme sorreggono la lastra rettangolare in cemento armato.","Le pareti sono concepite come setti liberi e indipendenti, che non svolgono funzioni portanti.","Al suo interno spicca la celebre Poltrona Barcellona, progettata per integrarsi con l'architettura."],
'T3':["I pilotis sono i pilastri che sollevano la casa da terra: il primo dei cinque punti di Le Corbusier.","Nel 1926 Le Corbusier stabilisce i cinque punti della nuova architettura.","Le Corbusier studia prototipi economici come la Casa Dom-Ino.","Villa Savoye si trova a Poissy.","L'edificio culmina con il tetto terrazzo, che ospita un solarium e un giardino pensile."],
'T4':["L'architettura organica di Wright cresce in armonia con l'ambiente naturale, come un organismo vivente.","Wright è guidato dalla filosofia del Trascendentalismo.","La Robie House è stata costruita a Chicago nel 1909.","Wright progetta Fallingwater nel 1936 per Edgar Kaufmann.","Wright sceglie di posizionare l'abitazione direttamente sopra la cascata del torrente."],
'T5':["Alvar Aalto è un architetto finlandese: il suo è il funzionalismo finlandese.","La visione di Aalto inserisce i bisogni psicologici ed emotivi dell'individuo al centro del progetto.","Il Sanatorio di Paimio è progettato per malati di tubercolosi.","La pianta di Villa Mairea ha forma di L e definisce una corte semiaperta.","A Villa Mairea Aalto usa materiali naturali e caldi: il legno, la pietra e il mattone intonacato."],
}
out={}
for k,qs in QUIZ.items():
    n=int(k[1:]);items=[]
    for (p,ans),e in zip(qs,E1[k]):items.append(dict(p=p,a=ans[0],w=ans[1:],e=e,ref=e))
    out['Q%d'%n]=dict(title=f'Quiz {n} · {ARG[n-1]}',items=items)
B='/tmp/claude-0/s/935009257754/scratchpad/w/build/'
json.dump(out,open(B+'quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
wb=openpyxl.load_workbook('/tmp/claude-0/s/935009257754/scratchpad/w/mat/DOMANDE LEZIONE 11.xlsx');ws=wb.active
dom=[]
for i,r in enumerate(list(ws.iter_rows(values_only=True))[1:],1):
    if not r[0]:continue
    dom.append(dict(n=i,p=str(r[0]).strip(),a=str(r[1]).strip(),w=[str(x).strip() for x in r[2:5]]))
json.dump(dict(titolo="Verifica finale · Storia dell'arte V · I maestri dell'architettura moderna",domande=dom),open(B+'verifica_finale.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(titolo="Compiti · Storia dell'arte V · I maestri dell'architettura moderna",esercizi=[dict(n=i+1,tipo='aperta',testo=t) for i,t in enumerate(COMPITI)]),open(B+'compiti.json','w'),ensure_ascii=False,indent=1)
print(len(dom),'domande verifica',sum(len(v['items']) for v in out.values()),'quiz')
