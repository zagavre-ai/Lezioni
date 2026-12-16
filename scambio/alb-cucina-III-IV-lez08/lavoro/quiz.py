import json
# (domanda, [opzioni], indice giusta, spiegazione breve)
Q={
1:[("Che cosa fa un'azienda di ristorazione orientata al mercato?",["Analizza prima i bisogni dei clienti, poi costruisce offerta e menù","Predispone il servizio e cerca di venderlo in un secondo momento","Si occupa solo di ridurre i costi"],0,"Analizza prima i bisogni dei clienti e poi costruisce l'offerta."),
 ("Quali sono le quattro P del marketing mix?",["Product, price, place, promotion","Product, profit, people, promotion","Price, packaging, place, publicity"],0,"Product, price, place, promotion."),
 ("Che cosa mette al centro la teoria delle quattro C?",["Il cliente","L'azienda","Il fornitore"],0,"Sposta l'attenzione dall'azienda al cliente."),
 ("Qual è il primo punto di ogni piano di marketing?",["L'analisi del mercato","La stampa del menù","La scelta dei fornitori"],0,"Il primo punto è l'analisi del mercato."),
 ("Come si chiama tecnicamente il tipo di clientela?",["Target","Packaging","Brigata"],0,"Il tipo di clientela si chiama target.")],
2:[("Che cosa è la dieta iposodica?",["Una dieta per ipertesi e persone con insufficienze cardiache","Una dieta per soggetti sottopeso","Una dieta con ridotto contenuto di fibre"],0,"È la dieta per ipertesi e cardiopatici."),
 ("Quali sono le categorie di clienti in base al rapporto con l'impresa?",["Potenziali, casuali, saltuari, fidelizzati","Gourmet, foodie, business, turista","Fedeli, attivi, dormienti, persi"],0,"Potenziali, casuali, saltuari e fidelizzati."),
 ("In che cosa consiste lo storytelling?",["Nel racconto della filosofia, della storia e delle esperienze del locale","Nell'invio di buoni sconto","Nella stampa del menù"],0,"È il racconto della filosofia del locale."),
 ("Che cosa raccoglie il database del portafoglio clienti?",["Nomi, contatti e preferenze di chi ha interagito con il locale","Solo i prezzi dei concorrenti","Le ricette dello chef"],0,"Nomi, contatti e preferenze."),
 ("Che cosa sono le schede di guest satisfaction?",["Schede compilate dai clienti per monitorare la loro soddisfazione","Schede delle ricette","Schede dei fornitori"],0,"Monitorano il grado di soddisfazione dei clienti.")],
3:[("Quando appare il primo menù in lingua italiana?",["Nel 1908","Nel Rinascimento","Nell'antichità"],0,"Nel millenovecentotto, quando i Savoia adottano l'italiano a corte."),
 ("Che cosa prevede il servizio alla russa?",["Il servizio dei piatti in sequenza","Tutti i piatti insieme","Solo il buffet"],0,"Piatti in sequenza anziché tutti insieme."),
 ("Perché il menù è un documento giuridico?",["Perché all'ordinazione il cliente stipula un contratto con l'esercizio","Perché è stampato su carta speciale","Perché lo scrive il medico"],0,"Il cliente stipula un contratto con l'esercizio."),
 ("Che cosa è il menù à la carte?",["Un numero limitato di portate, mediamente tra cinque e sette per categoria","Un percorso di assaggi a prezzo fisso","Una lista che ruota a scadenze fisse"],0,"Poche portate per categoria, mediamente da cinque a sette."),
 ("Che cosa è il menù degustazione?",["Una successione ragionata di assaggi, a prezzo fisso e senza varianti","Un menù che ruota nelle mense","Un menù a prezzo turistico"],0,"Assaggi proposti dallo chef, a prezzo fisso e senza varianti.")],
4:[("Quanto tempo consulta di solito la carta un cliente?",["Circa cinque minuti","Circa un'ora","Circa trenta secondi"],0,"Circa cinque minuti."),
 ("Qual è l'area di maggior consultazione del menù?",["In alto a destra","In basso a sinistra","Al centro in basso"],0,"In alto a destra."),
 ("Quale indicazione è obbligatoria per legge nel menù?",["Gli allergeni presenti nelle pietanze","La storia dello chef","Il nome dei fornitori"],0,"Prezzi, costi aggiuntivi, alimenti surgelati e allergeni."),
 ("Come si scrivono i nomi delle materie prime nel menù?",["Al singolare","Sempre al plurale","Con la maiuscola"],0,"Sostantivi al singolare."),
 ("Quali sono i sei aspetti della progettazione del menù?",["Grafico, psicologico, gastronomico, nutrizionale, economico, marketing","Solo grafico e gastronomico","Prezzo, piazza, prodotto, promozione, persone, packaging"],0,"Grafico, psicologico, gastronomico, nutrizionale, economico-gestionale e marketing.")]}
import random
out={}
for k,qs in Q.items():
    r=random.Random(80+k); L=[]
    for i,(d,o,g,s) in enumerate(qs):
        idx=list(range(3)); r.shuffle(idx); opts=[o[j] for j in idx]; L.append({"domanda":d,"opzioni":opts,"giusta":idx.index(g),"spiegazione":s})
    out[k]=L
json.dump(out,open('quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
V=json.load(open('testi_voci.json'))
num=lambda s:s.replace("1908","millenovecentotto").replace("4P","quattro P")
for k,L in out.items():
    for i,q in enumerate(L):
        t=f"Domanda {i+1}. {q['domanda']} A: {q['opzioni'][0]}. B: {q['opzioni'][1]}. C: {q['opzioni'][2]}."
        V.append({"nome":f"Q{k}_{i+1}","testo":num(t)})
json.dump(V,open('testi_voci.json','w'),ensure_ascii=False,indent=1)
# verifica Excel
import openpyxl,glob
wb=openpyxl.load_workbook(glob.glob('/tmp/claude-0/s/954063192707/scratchpad/lez8/mat/Lezione 8/*.xlsx')[0]);ws=wb.active
ver=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0]: ver.append({"domanda":r[0],"giusta":r[1],"sbagliate":list(r[2:])})
json.dump(ver,open('verifica.json','w'),ensure_ascii=False,indent=1)
print(len(V),len(ver))
