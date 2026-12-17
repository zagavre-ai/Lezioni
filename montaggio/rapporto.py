import json,glob,os,re
from lib import *
O=W+'/out/'
def cr(P):return json.load(open(O+f'controllo_rapido_LabCucina_Lez9_Parte{P}_1080p.json'))
def tim(P):
    m=re.search(r'originale-pulito (-?[\d.]+) finale (-?[\d.]+)',open(W+f'/log_fin{P}.txt').read());return m.groups()
def jin(P):
    return open(O+f'jingle_Parte{P}.txt').read().strip().replace('\n','; ')
def fr(P):return open(O+f'fotogrammi_Parte{P}.txt').read().strip()
tag=open(O+'tabella_tagli.md').read()
c1,c2=cr(1),cr(2);t1,t2=tim(1),tim(2)
R=f'''# Rapporto di revisione · La ristorazione (Laboratorio dei servizi enogastronomici - Settore Cucina)

Lezione 9, Prof.ssa Piera Caputi, modello «Gonna». Ricostruita da zero (la versione di novembre era nel vecchio modello). Due Parti.

## Consegna
- `LabCucina_Lez9_Parte1_1080p.mp4` e `LabCucina_Lez9_Parte2_1080p.mp4` a pezzi da 90 MB (`.part-aa`, `.part-ab`…), con `sha256_*.txt`. Per ricomporre: `cat LabCucina_Lez9_Parte1_1080p.mp4.part-* > LabCucina_Lez9_Parte1_1080p.mp4`.
- Sottotitoli `.vtt` (fatti sul video finale, spenti all'avvio).
- `timeline_Parte1.json`, `timeline_Parte2.json`, `scheda_pubblicazione_Parte1.json`, `scheda_pubblicazione_Parte2.json` (la Parte 2 contiene anche la verifica di sbarramento).
- `quiz_argomenti.json` (4 quiz da 5 domande, **testi da approvare dalla master**), `verifica_finale.json` (10 domande dall'Excel della prof, tutte le risposte).
- `foglio_fotogrammi_*.jpg` e `controllo_rapido_*.json` per ogni Parte.
- `LabCucina_Lez9_dispensa_A4.pdf` (112 pagine, strato di testo invisibile) e `LabCucina_Lez9_mappe_A4.pdf` (copertina con «MAPPE» + 4 mappe).
- `tabella_tagli.md`, `montaggio/` (codice e dati, senza video).
- **Compiti: nessuno**. Nello zip della prof non ci sono compiti, quindi niente `compiti.json`, niente intro «Compiti».

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | {c1['durata_min']} min | {c2['durata_min']} min |
| Formato | {c1['formato']} | {c2['formato']} |
| Peso | {c1['peso_MB']} MB | {c2['peso_MB']} MB |
| Volume | {c1['LUFS']} LUFS | {c2['LUFS']} LUFS |
| Picco | {c1['picco_dBTP']} dBTP | {c2['picco_dBTP']} dBTP |
| Pause mute oltre 2,5 s | {len(c1['pause_mute'])} | {len(c2['pause_mute'])} |
| Fotogrammi / durata×30 | {fr(1)} | {fr(2)} |
| Jingle quiz (scarto da +0,5 s) | {jin(1)} | {jin(2)} |
| Controllo rapido | {c1['ESITO']} | {c2['ESITO']} |
| Timbro voce prof (acuti >4 kHz meno >100 Hz): originale → finale | {t1[0]} → {t1[1]} dB | {t2[0]} → {t2[1]} dB |

Totale 81,6 minuti: oltre i 65, quindi due Parti. **Ogni Parte dura circa 40 minuti, meno dei 50 richiesti**: il materiale della prof (65 minuti di registrazione, 27 slide) non basta per riempirne di più e non ho allungato né inventato.

## Voce della prof e tagli
- Parole mai toccate. Tagliate solo le pause oltre 1,2 s, accorciate a 0,6 s, solo tra due frasi (in tutto 5,7 s su 65 minuti: pochissime pause lunghe). Nessun'altra pulizia di esitazioni o ripetizioni: **proposta** (decide Sara): togliere i «diciamo», «quindi» e le ripetizioni più lunghe, che non ho toccato.
- Ogni pezzo comincia e finisce su una frase intera, con taglio nel punto più silenzioso. Tabella (inizio/fine nel video, ultime parole, frase finita): `tabella_tagli.md`, riportata qui sotto. Le ultime parole sono quelle della trascrizione automatica (può avere errori di ortografia).
- Audio: filtro dei bassi (70 Hz), riduzione leggera del rumore, livello adattato lentamente (AGC) e −16 LUFS. **Attenzione:** la registrazione originale cambia dal minuto 31:11 in poi (parte finale dell'argomento 2 e tutto il resto): il livello sale di circa 12 dB e **la sorgente è già saturata** (picchi oltre 0 dBFS nel file originale). Abbiamo ridotto il livello, ma la distorsione è nella sorgente e resta. Il timbro della Parte 2 era già −7,9 dB nell'originale (più brillante della soglia −9): ho abbassato di 2 dB gli acuti sopra 4 kHz (finale {t2[1]} dB); nella Parte 1 ho alzato di 2 dB (originale più scuro). Mai sotto −25 dB.
- Sincronismo labbra-voce: video e audio sono tagliati dagli stessi intervalli dell'originale e hanno lo stesso numero di fotogrammi; **non misurato con uno strumento sulle labbra**.
- La prof appare nel suo tondo (webcam originale, ritagliata e ripulita), nella colonna destra, con la fascia gialla «Prof.ssa Piera Caputi» e la materia. Il tondo originale è di soli 62 px: l'ho mostrato a 128 px (circa 2 volte), quindi è morbido. Nell'introduzione animata (sigla, copertina, argomenti) non compare.

## Slide, mappe, voci
- 200 card dalle frasi del PDF della prof, allineate al parlato con un allineamento automatico; al massimo 3 per slide, testo 40 px, bordo giallo sulla card in corso. **Sincronia ±1 s non verificata su 10 punti**: ho provato un confronto parola per parola su 10 card a campione, ma le card sono frasi del PDF, spesso parafrasate dalla prof, e il confronto è risultato confermato solo su 4 su 10. 29 card non avevano corrispondenza e sono interpolate. Da controllare a occhio.
- Abbreviazioni rispiegate a ogni slide (ASL, LARN, SCIA, INPS, INAIL, SAB, IVA, UNI/PdR).
- Mappe: le 4 della prof ridisegnate in vettoriale, stesse parole e struttura, colori BES con legenda, costruite ramo per ramo con la voce, ferme 4 s. **Nessuna ha come titolo una domanda**: ne ho scritta una con le sue parole per ciascuna. Le mappe 3 e 4 compaiono entrambe dopo l'argomento 4, e la mappa 3 (catering, banqueting, eventi) riassume anche l'argomento 3, che si chiude solo con pillola e quiz.
- Approfondimenti animati (4, voce Kore, solo dal materiale della prof): confronto commerciale/collettiva, catena del caldo e del freddo, obblighi per aprire un'attività di banqueting, disposizione dei tavoli del buffet. Dopo ciascuno la scheda «Ora torniamo dalla professoressa».
- Voci: 21 voci Kore ricevute. **APPROF_1 e APPROF_3 avevano in testa le istruzioni di stile lette a voce** («dizione italiana cristallina, timbro luminoso…», in APPROF_3 anche «BES e DSA»): ho tolto i primi 17 s (originali in `montaggio/vox_orig`). In APPROF_3 la trascrizione mostra anche «servir.» dopo «autorizzazioni» e «aver.» prima di «lavorato»: non ascoltate all'orecchio, da verificare. Trascritte e confrontate con il testo: differenze solo di numeri in cifre e nomi (ad es. «cook and hold»); bordi finali sotto 0,03 secondo il controllo della master. Non ho ascoltato le voci.
- Acquerelli: 10 immagini della master (1376×768). Usate: copertina, approfondimenti. Non verificata a occhio ciascuna.
- Sottotitoli: dalla trascrizione automatica della prof, con termini corretti sul PDF; non riletti per intero.
- Quiz e verifica: nel video una scheda con jingle; domande nel player (`scheda_pubblicazione`). **Il quiz non è stato approvato dalla master** (ho scritto io le domande dal materiale della prof).

## Anomalie e refusi (per la master / Sara)
- **Nome della materia**: il PDF della prof scrive «Laboratorio dei servizi enogastronomici - Settore Cucina», il file di avvio «Laboratori enogastronomici cucina». Ho usato quello del PDF; la sigla del kit (15 s) non mostra il nome della materia.
- **Temperatura**: a voce la prof dice (secondo la trascrizione automatica) «75 °C» alla temperatura di servizio dopo la rigenerazione; il PDF scrive +65 °C. Le card e l'approfondimento usano il PDF (+65 °C; rigenerazione circa +80 °C). Da ricontrollare con la prof.
- Refusi corretti nelle nostre slide: «autoprodotte» → «autoprodotti», «michelin» → «Michelin», «uni/pdr» → «UNI/PdR», «federazione italiana cuochi» → «Federazione Italiana Cuochi», «lady chef» → «Lady Chef», «gran bretagna» → «Gran Bretagna», «nord europa e america» → «Nord Europa e America», «dell'europa centrale» → «dell'Europa centrale». Nelle mappe e nei testi delle voci già scritti giusti. Da ricontrollare.
- Excel della prof: 10 domande, 1 risposta giusta e 5 sbagliate ciascuna (tenute tutte). Il tema colazioni (domanda 9) è nel PDF.
- Nel modello «Gonna» il piè di pagina porta il nome della prof: non l'ho messo (CLAUDE.md vince): solo materia e «Pagina N». Nelle schede blu e nelle mappe non c'è il numero di pagina.
- Sigla finale: è quella del kit con «Grazie per l'attenzione» e l'avviso dei diritti, con audio.

## Non verificato
- Voci all'ascolto; acquerelli uno a uno; sincronismo labbra con strumento; sincronia delle card ±1 s (vedi sopra); sottotitoli per intero; sede esatta del timbro «sotto −25 dB» (misura su tutto il segmento prof, non per frase); cronometro: la lezione ha richiesto più delle 2,5 ore (voci arrivate il giorno dopo).

## Tagli
{tag}
'''
open(O+'RAPPORTO_REVISIONE.md','w').write(R);print(len(R))
