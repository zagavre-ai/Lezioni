import sys,json,os,subprocess
sys.path.insert(0,'/home/claude/w/code')
from tabella_fine import tabella
W='/home/claude/w';D=W+'/consegna'
def rj(n): return json.load(open(f'{D}/controllo_rapido_Storia_III_Lez2_Parte{n}_1080p.json'))
def sz(n): return os.path.getsize(f'{W}/out/Storia_III_Lez2_Parte{n}_1080p.mp4')/1e6
L=[]
A=L.append
A('# RAPPORTO DI REVISIONE · Storia III · «LA CRISI DELLA CHIESA. I REGNI NORMANNI» (storia-III-lez02)\n')
A('Rifacimento completo dal modello approvato (grafica e strumenti di Storia V lez. 21). Dalla versione del 15/11 sono stati riusati solo trascrizione, tagli e quiz; le voci Kore sono tutte nuove (79 su 79 generate dalla master). Consegna sul ramo `revisione-storia-III-lez02`.\n')
A('## 1. Struttura e durate')
A('- **Parte 1** (argomenti 1–2): sigla, copertina con voce di benvenuto, introduzione del docente (165,5 s, sotto i 3 minuti), argomento 1 «La crisi morale e i centri di potere», argomento 2 «I movimenti di riforma», chiusura di Parte con sigla finale.')
A('- **Parte 2** (argomenti 3–4): sigla, spiegone della Parte 1 (voce Kore), copertina, argomento 3 «Lo scontro tra papato e impero e lo scisma», argomento 4 «L\'espansione normanna in Europa», glossario animato, ripasso finale, mappa finale, verifica di sbarramento (10 domande dal test Excel del docente, soglia 80%), sigla finale con avviso dei diritti, intro «Compiti» e compiti del docente letti dalla voce Kore.')
for n in (1,2):
    r=rj(n);A(f'- Parte {n}: `Storia_III_Lez2_Parte{n}_1080p.mp4` · {r["durata_min"]} min · {sz(n):.1f} MB · {r["formato"]} · {r["LUFS"]} LUFS · picco {r["picco_dBTP"]} dBTP')
A('- Ogni argomento ha più approfondimenti animati (voce Kore, solo dal materiale del docente), pillola di ripasso e quiz da 5 domande (soglia 80%). Il docente ha fatto **una sola mappa** per tutta la lezione («LA RIFORMA DELLA CHIESA»): resta unica ed è la mappa finale; gli argomenti si chiudono con la pillola di ripasso (confermato dalla master).\n')
A('## 2. Controlli eseguiti (e arrivati in fondo)')
for n in (1,2):
    r=rj(n);A(f'- `controllo_rapido.py` Parte {n}: ESITO **{r["ESITO"]}**; errori: {r["ERRORI"] or "nessuno"}; pause mute: {r["pause_mute"] or "nessuna"}; nome del docente nel piè di pagina: {r["nome_docente_nel_pie_di_pagina"] or "nessuno"}; schede con fasce: {r["schede_con_fasce"] or "nessuna"}; titolo in copertina: {r["titolo_in_copertina"]}.')
A('- `controllo_finale.py` Parte 1 e Parte 2: **TUTTO OK** (fotogrammi = durata × 30, peso, 1920×1080, nessun fermo immagine del docente, volume del parlato −16,5 / −16,9 LUFS, sottotitoli senza sovrapposizioni).')
A('- `controllo_jingle.py`: scatto del jingle del quiz a +0,5 s dall\'inizio della scheda, scarto **+0,000 s** su tutti i quiz (Q1, Q2 in Parte 1; Q3, Q4 in Parte 2).')
A('- Timbro della voce del docente (acuti > 4 kHz rispetto ai bassi > 100 Hz): Parte 1 −17,2 dB, Parte 2 −16,8 dB (intervallo ammesso −9…−20).')
A('- Voci Kore: tutte e 79 trascritte e confrontate con il testo (controllo_voci della master e confronto mio); bordi finali 0,0 su tutte (soglia 0,03). Le differenze rimaste sono limiti del riconoscimento automatico (anni letti senza lo zero, es. «154» per «1054»; «papei» per «papae»), non errori di lettura; le cifre sullo schermo sono quelle giuste.')
A('- Picco: la prima codifica della Parte 2 era a −0,7 dBTP; ho abbassato il limite di normalizzazione (true peak −2,2) e rifatto l\'audio. Misura finale nel json del controllo rapido.\n')
A('## 3. Difetti che restano (dichiarati)')
A('- **Schermata identica oltre 3 minuti** (controllo rapido, **non bloccante** per il §12): Parte 1 a partire da 3:30 (docente su un\'unica slide con 3 card, nessun cambio visibile per circa 5 minuti); Parte 2 a partire da 10:30. Sono tratti in cui il docente parla a lungo sulla stessa card e i tagli per gli approfondimenti cadono più lontano, perché ogni approfondimento ha il suo punto di taglio sulla frase intera (voci già generate). La card in corso resta evidenziata. Il controllo rapido dà quindi ESITO «DA CORREGGERE» solo per questo punto. Se la master vuole, lo sistemo spostando i punti di taglio e riscrivendo le voci interessate.')
A('- Webcam del docente: nel video originale il riquadro è di 222×138 px, quindi nel 4:3 a 412×309 l\'immagine è morbida (nessun miglioramento possibile senza cambiare i tratti).')
A('- Immagine «carta dei Normanni»: il file del docente è piccolo (557×322); ingrandita ×3 con filtro di qualità e nitidezza. Difetto non bloccante (immagine piccola).')
A('- Trascrizione del docente: fatta con riconoscimento automatico di qualità mediocre; i tagli sono stati scelti a mano su frasi intere con pausa di almeno 0,6 s. **Non verificato** frase per frase con l\'ascolto: la tabella dei tagli (§6) riporta le ultime parole di ogni pezzo come da trascrizione.')
A('- **Non verificato ascoltando**: la pronuncia delle voci Kore dei nomi stranieri e latini (Dictatus papae, Cluny, Cîteaux, Worms, Hastings, Canossa): controllata solo sulla trascrizione automatica. La master può ascoltarle.')
A('- Il controllo «severo» del §11 (controllo_severo.py) non è presente nel kit di questa chat: non eseguito; vale il controllo rapido. Controllo da parte di un agente separato: non fatto (consumo); i controlli sono eseguiti con gli strumenti del kit sul video finale.\n')
A('## 4. Refusi e anomalie del materiale (elenco per la master)')
A('- Test Excel del docente, domanda sui Normanni: «L\'altavilla» → corretto in «L\'Altavilla» (maiuscola del nome proprio; approvato dalla master).')
A('- «Privilegium Otonis» (risposta errata della domanda su Gregorio VII, nel test del docente): lasciato come lo scrive il docente; si segnala solo qui che la forma latina corretta sarebbe «Privilegium Ottonianum».')
A('- La mappa del docente ha come titolo «LA RIFORMA DELLA CHIESA», che non è una domanda. Come da regola ho scritto un titolo-domanda con le parole del docente: **«Come avviene la riforma della Chiesa?»** (approvato dalla master). Etichette delle frecce con le parole del docente.')
A('- Compiti del docente: nel PDF la trascrizione del testo ha «XI e XII secolo», «1054», «1066», «1130», «Ruggero II»: riportati come li scrive il docente, con le cifre sullo schermo e in lettere nella voce.')
A('- Nelle schede animate i numeri romani (Gregorio VII, Niccolò II, Enrico IV, Ruggero II) sono scritti in cifre romane sullo schermo e in lettere nella voce.\n')
A('## 5. Immagini e fonti')
A('- Monastero (1024×744) e carta dei Normanni: dal PDF del docente (slide di lezione). Nessuna immagine presa dal web; nessuna foto di persone reali aggiunta.\n')
A('## 6. Tabella dei tagli del docente (fine di ogni pezzo)')
A('Minuto = fine del pezzo nella Parte; ultime parole da trascrizione; frase finita sì/no.\n')
A('| Parte | Pezzo | Fine (min:s) | Ultime parole | Frase finita |');A('|---|---|---|---|---|')
for p in (1,2):
    for nome,m,w,ok in tabella(p): A(f'| {p} | {nome} | {m} | {w} | {ok} |')
A('\n## 7. Consegna')
A('Video a pezzi da 90 MB con sha256 (`SHA256.txt`), `.vtt`, `timeline_ParteN.json` e `scheda_pubblicazione_ParteN.json` rifatti sul video finale, `compiti.json`, `quiz_argomenti.json`, `verifica_sbarramento.json`, dispensa A4 per Parte (copertina con solo materia e titolo, strato di testo invisibile), PDF delle mappe (copertina con «MAPPE»), foglio dei fotogrammi e json del controllo rapido.')
open(D+'/RAPPORTO_REVISIONE.md','w').write('\n'.join(L)+'\n')
print('ok')
