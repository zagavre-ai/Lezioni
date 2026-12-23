# Mappe del docente, stesse parole, in vettoriale. k = frase chiave pronunciata dalla voce (per i tempi).
MAPS={
'M1':{'voce':'M1_UOVA','titolo':"Com'è strutturato l'uovo e quali proprietà tecnologiche ha?",
 'root':{'t':'UOVA: STRUTTURA, CLASSIFICAZIONE E PROPRIETÀ TECNOLOGICHE','c':'pes','k':"Com'è strutturato"},
 'br':[
 {'t':'STRUTTURA E COMPOSIZIONE','c':'pag','k':'Struttura e composizione','subs':[
   {'h':'Albume (60%)','c':'men','k':'Albume, sessanta','b':['acqua 88%','proteine 12% (ovoalbumina)','lisozima (antibatterico)','avidina (indigeribile se cruda)']},
   {'h':'Tuorlo (30%)','c':'men','k':'Tuorlo, trenta','b':['lipidi (trigliceridi, lecitina)','proteine (fosvitina)','vitamine A, D, B','antiossidanti (luteina)']},
   {'h':'Camera d’aria → indica freschezza','c':'lil','k':"Camera d'aria: indica",'b':[]}]},
 {'t':'CLASSIFICAZIONE E RINTRACCIABILITÀ','c':'pag','k':'Classificazione e rintracciabilità','subs':[
   {'h':'Codice sul guscio','c':'men','k':'Codice sul guscio','b':['metodo allevamento','Stato','comune','provincia']},
   {'h':'Metodi di allevamento','c':'cel','k':'Metodi di allevamento','b':['0 = biologico','1 = all’aperto','2 = a terra','3 = in gabbia']},
   {'h':'Qualità commerciale','c':'men','k':'Qualità commerciale','b':['Categoria A (fresche)','Categoria B (industria)','Extra (freschissime fino al 9° giorno)']},
   {'h':'Peso','c':'cel','k':'Peso: S','b':['S <53 g (piccole)','M 53–63 g (medie)','L 63–73 g (grandi)','XL ≥73 g (grandissime)']}]},
 {'t':'PROPRIETÀ TECNOLOGICHE','c':'pag','k':'Proprietà tecnologiche','subs':[
   {'h':'','c':'men','k':'Potere schiumogeno','b':['Potere schiumogeno → albume (meringhe)','Potere emulsionante → tuorlo (maionese)','Potere coagulante e colorante → creme, pasta, sformati']}]}]},
'M2':{'voce':'M2_LATTE','titolo':"Com'è fatto il latte, come viene trattato e come viene prodotto?",
 'root':{'t':'LATTE: COMPOSIZIONE, TRATTAMENTI E PRODUZIONE','c':'pes','k':"Com'è fatto il latte"},
 'br':[
 {'t':'STRUTTURA E COMPOSIZIONE','c':'pag','k':'Struttura e composizione','subs':[
   {'h':'','c':'men','k':'Acqua, da ottantasette','b':['Acqua → 87–88%','Proteine → 3–3,5%','caseina 78%','sieroproteine','Lipidi → 3,5% (grassi saturi)','Lattosio → 4,5–5% (fermentabile)']}]},
 {'t':'CLASSIFICAZIONE COMMERCIALE','c':'pag','k':'Classificazione commerciale','subs':[
   {'h':'','c':'cel','k':'Intero: almeno','b':['Intero ≥3,2% grasso','Parzialmente scremato 1,5–1,8%','Scremato ≤0,5%','Speciali → HD (delattosato), Bio, ESL, polvere']}]},
 {'t':'PROCESSO DI PRODUZIONE','c':'pag','k':'Processo di produzione','subs':[
   {'h':'','c':'cel','k':'Mungitura, filtrazione','b':['Mungitura','Filtrazione','Refrigerazione','Pulitura','Degasatura','Standardizzazione grasso','Omogeneizzazione']}]},
 {'t':'TRATTAMENTI TERMICI','c':'pag','k':'Trattamenti termici','subs':[
   {'h':'','c':'lil','k':'Pastorizzazione H T S T','b':['Pastorizzazione HTST → 75–80°C per 15 sec','Sterilizzazione / UHT → 120–150°C','lunga conservazione','possibile reazione di Maillard']}]}]},
'M3':{'voce':'M3_YOGURT','titolo':'Come si produce lo yogurt e quali tipi esistono?',
 'root':{'t':'YOGURT: PRODUZIONE, TIPOLOGIE E FUNZIONI','c':'pes','k':'Come si produce'},
 'br':[
 {'t':'PRODUZIONE','c':'pag','k':'Produzione','subs':[{'h':'','c':'men','k':'Fermentazione del latte','b':['Fermentazione del latte tramite:','Streptococcus thermophilus','Lactobacillus bulgaricus']}]},
 {'t':'METODI','c':'pag','k':'Metodi','subs':[{'h':'','c':'cel','k':'A coagulo intero','b':['A coagulo intero → nei vasetti','A coagulo omogeneo → nei serbatoi']}]},
 {'t':'VARIETÀ','c':'pag','k':'Varietà','subs':[{'h':'','c':'men','k':'Probiotico','b':['Probiotico → ceppi vitali','Prebiotico → fibre (inulina)','Simbiotico → probiotico + prebiotico']}]}]},
'M4':{'voce':'M4_FORMAGGI','titolo':'Come si producono i formaggi e come si classificano?',
 'root':{'t':'FORMAGGI: COAGULAZIONE, PRODUZIONE E CLASSIFICAZIONE','c':'pes','k':'Come si producono'},
 'br':[
 {'t':'PROCESSO DI PRODUZIONE','c':'pag','k':'Processo di produzione','subs':[{'h':'','c':'cel','k':'Coagulazione della caseina','b':['Coagulazione della caseina','Cagliata','Rottura','Sgrondo','Formatura','Salatura','Maturazione']}]},
 {'t':'TIPI DI COAGULAZIONE','c':'pag','k':'Tipi di coagulazione','subs':[{'h':'','c':'men','k':'Presamica','b':['Presamica → caglio / enzimi','Acida → batteri o acidi']}]},
 {'t':'CLASSIFICAZIONE','c':'pag','k':'Classificazione','subs':[{'h':'','c':'men','k':'Per latte','b':['Per latte → vaccino, pecorino, caprino','Per grasso → grassi, semigrassi, magri','Per pasta → molle, dura','Per maturazione → fresca, media, lunga']}]},
 {'t':'TUTELA','c':'pag','k':'Tutela','subs':[{'h':'','c':'men','k':'D O P','b':['DOP → 53 formaggi italiani','STG → Mozzarella','Presìdi Slow Food']}]},
 {'t':'LATTICINI PARTICOLARI','c':'pag','k':'Latticini particolari','subs':[{'h':'','c':'lil','k':'Ricotta: dal siero','b':['Ricotta → dal siero, coagulazione sieroproteine a 85–90°C','Mascarpone → dalla panna, coagulazione acido-termica a 80–90°C']}]}]},
'M5':{'voce':'M5_SINTESI','titolo':'Che cosa abbiamo imparato sui derivati?',
 'root':{'t':'DERIVATI: SINTESI GENERALE','c':'pes','k':'Derivati'},
 'br':[
 {'t':'UOVA','c':'pag','k':'Uova','subs':[{'h':'','c':'men','k':'Struttura','b':['struttura → albume + tuorlo','proprietà tecnologiche → schiuma, emulsione, coagulazione','rintracciabilità → codice sul guscio']}]},
 {'t':'LATTE','c':'pag','k':'Latte','subs':[{'h':'','c':'men','k':'Composizione','b':['composizione → acqua, caseina, grassi, lattosio','trattamenti → pastorizzazione, UHT','classificazione → intero, parzialmente scremato, scremato']}]},
 {'t':'YOGURT','c':'pag','k':'Yogurt','subs':[{'h':'','c':'men','k':'Fermentazione lattica','b':['fermentazione lattica','probiotico / prebiotico / simbiotico']}]},
 {'t':'FORMAGGI','c':'pag','k':'Formaggi','subs':[{'h':'','c':'lil','k':'Coagulazione','b':['coagulazione → presamica / acida','classificazioni → latte, grasso, pasta, maturazione','prodotti speciali → ricotta, mascarpone']}]}]},
}
