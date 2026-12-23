# -*- coding: utf-8 -*-
# Card = frase intera del docente (dalle sue slide, refusi corretti; sigle spiegate). t = secondi sul video originale della prof.
import re
from pezzi import SEG
def mm(s):
    m, r = s.split(':'); return int(m)*60 + float(r)
def _parole():
    out = []
    for s in SEG:
        cur = None
        for t, w in s['parole']:
            if w.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur = [t, w.strip()]
            else: cur[1] += w
        if cur: out.append(cur)
    return [(t, re.sub(r"[^\w]", "", w.lower())) for t, w in out]
_P = _parole()
def T(hint, frase=None):
    h = mm(hint) if isinstance(hint, str) else hint
    if not frase: return round(h, 2)
    f = [re.sub(r"[^\w]", "", x.lower()) for x in frase.split()]
    best = None
    for i in range(len(_P) - len(f) + 1):
        t = _P[i][0]
        if abs(t - h) > 14: continue
        if all(_P[i+j][1] == f[j] for j in range(len(f))):
            if best is None or abs(t - h) < abs(best - h): best = t
    return round(best if best is not None else h, 2)
def C(t, txt, kw=()): return dict(t=t, txt=txt, kw=list(kw))

PEZZO = {}
PEZZO['INTRO'] = dict(titolo="Micronutrienti", cards=[
 C(T('0:01.5'), "I micronutrienti svolgono funzioni <b>essenziali</b> per il nostro organismo.", ["Micronutrienti","Vitamine","Sali minerali"]),
 C(T('0:19.6'), "I micronutrienti sono <b>principi nutritivi essenziali</b> necessari in piccole quantità che non forniscono energia ma svolgono funzioni fisiologiche indispensabili per il metabolismo.", []),
])
PEZZO['A1_P1'] = dict(titolo="Che cosa sono i micronutrienti", cards=[
 C(T('1:32.4'), "<b>Vitamine</b>: composti organici necessari per i processi metabolici.", ["Vitamine"]),
 C(T('1:41.0'), "<b>Sali minerali</b>: divisi in <b>macroelementi</b> (fabbisogno > 100 mg, milligrammi, al giorno) e <b>microelementi</b> (o oligoelementi, fabbisogno < 100 mg al giorno).", ["Sali minerali","Macroelementi","Microelementi (oligoelementi)","mg = milligrammi"]),
 C(T('2:19.5'), "Le patologie correlate alle vitamine includono l’<b>avitaminosi</b> (mancanza totale), l’<b>ipovitaminosi</b> (carenza parziale) e l’<b>ipervitaminosi</b> (eccesso tossico, tipico delle vitamine liposolubili che si accumulano).", ["Avitaminosi","Ipovitaminosi","Ipervitaminosi"]),
])
PEZZO['A2_P1'] = dict(titolo="Le vitamine liposolubili", cards=[
 C(T('3:40.7'), "Le vitamine <b>liposolubili</b> sono solubili nei grassi e possono essere accumulate nel fegato e nel tessuto adiposo.", ["Liposolubili","Fegato","Tessuto adiposo"]),
 C(T('4:01.6'), "<b>Vitamina D</b> (Antirachitica): comprende D2 (ergocalciferolo) e D3 (colecalciferolo); quest’ultima viene sintetizzata nella pelle grazie ai raggi UV (ultravioletti) a partire dal 7-deidrocolesterolo.", ["Vitamina D","Raggi UV = ultravioletti"]),
 C(T('4:19.9'), "La carenza di vitamina D porta al <b>rachitismo</b> nei bambini e all’<b>osteomalacia</b> negli adulti.", ["Rachitismo","Osteomalacia"]),
 C(T('4:41.2'), "<b>Vitamina F</b> (Acidi Grassi Essenziali): composta da acido linoleico (omega-6) e linolenico (omega-3), contrasta i depositi di colesterolo e trigliceridi.", ["Vitamina F","Omega-6 e omega-3"]),
 C(T('5:13.0','la vitamina e'), "<b>Vitamina E</b> (Tocoferolo, Antisterilità): ha una potente funzione antiossidante, proteggendo le membrane cellulari dai radicali liberi.", ["Vitamina E","Antiossidante"]),
 C(T('6:00.1','vitamina k'), "<b>Vitamina K</b> (Antiemorragica): è essenziale per la coagulazione del sangue (sintesi della protrombina).", ["Vitamina K","Coagulazione"]),
])
PEZZO['A2_P2'] = dict(titolo="Le vitamine idrosolubili", cards=[
 C(T('6:21.3'), "Le vitamine <b>idrosolubili</b> non vengono accumulate e devono essere assunte regolarmente con la dieta.", ["Idrosolubili"]),
 C(T('6:55.4'), "<b>Vitamina C</b> (Acido L-ascorbico): fondamentale per la sintesi del collagene, il mantenimento dei vasi sanguigni e come antiossidante. La carenza causa lo <b>scorbuto</b>.", ["Vitamina C","Scorbuto"]),
 C(T('7:13.9','la vitamina b2'), "<b>Vitamina B2</b> (Riboflavina): costituisce i coenzimi FAD e FMN per le reazioni di ossido-riduzione.", ["Vitamina B2","FAD e FMN = coenzimi"]),
 C(T('7:22.0','vitamina p'), "<b>Vitamina PP o B3</b> (Niacina): costituisce i coenzimi NAD e NADP. La carenza causa la <b>pellagra</b> (malattia delle “3 D”: dermatite, diarrea, demenza).", ["Vitamina PP o B3","Pellagra"]),
 C(T('7:41.0','vitamina b12'), "<b>Vitamina B12</b> (Cobalamina): contiene un atomo di cobalto. Richiede il <b>fattore intrinseco di Castle</b> (secreto nello stomaco) per l’assorbimento intestinale. La carenza causa <b>anemia perniciosa</b>.", ["Vitamina B12","Cobalto","Anemia perniciosa"]),
])
PEZZO['A3_P1'] = dict(titolo="I sali minerali", cards=[
 C(T('8:28.1'), "I <b>sali minerali</b> sono principi nutritivi non energetici presenti in piccole quantità negli alimenti.", ["Sali minerali"]),
 C(T('9:04.0'), "Sono molto diffusi in natura perché rappresentano i principali costituenti della terra (particolarmente delle rocce); si trovano in soluzione nelle acque sotterranee e superficiali.", []),
 C(T('9:19.3'), "Rappresentano circa il <b>4%</b> in peso di tutto il corpo di un individuo e si trovano come costituenti della struttura ossea ma anche combinati a sostanze organiche o in soluzione nei liquidi organici.", ["4% del peso corporeo"]),
 C(T('9:44.3'), "<b>Macroelementi</b>: indicano i minerali presenti in quantità abbastanza elevate, il fabbisogno supera i 100 mg (milligrammi) al giorno.", ["Macroelementi","mg = milligrammi"]),
 C(T('9:52.0','gli oligoelementi'), "<b>Microelementi</b> o <b>oligoelementi</b>: indicano i minerali presenti in piccole quantità, il fabbisogno giornaliero non supera i 100 mg.", ["Microelementi","Oligoelementi"]),
 C(T('10:00.2'), "<b>Magnesio</b> (Mg): localizzato al 70% nelle ossa, interviene nella trasmissione neuro-muscolare.", ["Magnesio (Mg)"]),
 C(T('10:14.1'), "<b>Calcio</b> (Ca): il 99% è nello scheletro sotto forma di fosfati e carbonato. È regolato dagli ormoni calcitonina e paratormone.", ["Calcio (Ca)","Calcitonina e paratormone"]),
 C(T('10:33.4'), "<b>Iodio</b> (I): componente degli ormoni tiroidei (tiroxina e triiodotironina). La carenza causa gozzo e cretinismo.", ["Iodio (I)","Gozzo e cretinismo"]),
 C(T('10:51.1'), "<b>Potassio</b> (K): principale catione intracellulare, regola l’equilibrio idrico e la pressione osmotica.", ["Potassio (K)"]),
 C(T('11:01.2'), "<b>Fluoro</b> (F): importante per lo smalto dei denti; previene la carie.", ["Fluoro (F)","Carie"]),
])
PEZZO['A4_P1'] = dict(titolo="L’acqua", cards=[
 C(T('11:11.2'), "L’<b>acqua</b> costituisce circa il <b>60-75%</b> del peso corporeo.", ["Acqua","60-75% del peso corporeo"]),
 C(T('11:29.9'), "Non fornisce calorie ma è il <b>solvente</b> per il trasporto dei nutrienti e dei rifiuti, regola la temperatura corporea e permette le reazioni metaboliche.", ["Solvente"]),
 C(T('11:50.6'), "Composto chimico formato da due atomi di idrogeno (H) legati ad un atomo di ossigeno (O), è la sostanza maggiormente diffusa in natura; nell’organismo umano ne è contenuta una quantità che dipende dalla costituzione, dall’età e dal sesso (in un neonato circa il 75%, in un adulto circa il 60%).", ["H₂O"]),
 C(T('12:32.7'), "Mediamente i <b>⅔</b> sono acqua <b>intracellulare</b>, contenuta nelle strutture delle cellule, e ⅓ acqua <b>extracellulare</b>, quella dei fluidi circolanti (acqua plasmatica e interstiziale).", ["Intracellulare","Extracellulare"]),
 C(T('12:57.6'), "L’acqua è il solvente attraverso cui vengono trasportate le sostanze nutritive alle cellule e vengono eliminati i prodotti di scarto dalle cellule a reni, polmoni, cute.", ["Reni, polmoni, cute"]),
 C(T('13:34.1'), "Per ogni <b>kcal</b> (chilocaloria) assunta, gli adulti dovrebbero assumere un <b>ml</b> (millilitro) di acqua e bambini e lattanti 1,5 ml.", ["kcal = chilocaloria","ml = millilitro"]),
])
PEZZO['A4_P2'] = dict(titolo="Il bilancio idrico e il centro della sete", cards=[
 C(T('14:46.3'), "Il <b>bilancio idrico</b> indica la relazione che esiste tra volume di acqua in entrata (esogena + endogena) e quello in uscita dall’organismo nell’arco delle 24 ore.", ["Bilancio idrico","Entrata − uscita"]),
 C(T('15:07.6'), "A mantenere tale equilibrio vi è il <b>centro della sete</b>, situato nell’ipotalamo del cervello: regola la quantità di acqua da introdurre; interviene anche l’ormone antidiuretico (<b>ADH</b>), che aumenta il riassorbimento di acqua a livello del rene.", ["Centro della sete","Ipotalamo","ADH = ormone antidiuretico"]),
 C(T('16:28.5'), "L’acqua contribuisce alla termoregolazione corporea attraverso la sudorazione e la traspirazione ed è il mezzo in cui avvengono tutte le reazioni digestive e metaboliche.", ["Termoregolazione","LARN = livelli di assunzione di riferimento di nutrienti ed energia"]),
])
PEZZO['A4_P3'] = dict(titolo="Acqua legata e acqua libera", cards=[
 C(T('17:08.3'), "<b>Acqua legata</b>: incongelabile poiché chimicamente legata alle molecole che costituiscono la struttura del tessuto.", ["Acqua legata","Incongelabile"]),
 C(T('17:42.2'), "<b>Acqua libera</b>: congelabile perché può essere utilizzata come tale, risulta necessaria per la crescita dei microrganismi. È importante nella valutazione della sicurezza igienica degli alimenti.", ["Acqua libera","Congelabile","Microrganismi"]),
])
PEZZO['A5_P1'] = dict(titolo="Biomolecole, fitocomposti e principi attivi", cards=[
 C(T('18:11.0'), "Le <b>biomolecole</b> (indicate come <b>fitocomposti</b>) si distinguono in base alla loro funzione, che può essere positiva o negativa.", ["Biomolecole","Fitocomposti"]),
 C(T('18:37.1'), "Funzione <b>positiva</b>: proprietà antimicrobiche, antiossidanti, antitumorali, ecc.", ["Funzione positiva"]),
 C(T('18:51.3'), "Funzione <b>negativa</b>: apportano tossine o fattori antinutrizionali.", ["Funzione negativa"]),
 C(T('19:14.5'), "Diversi alimenti, soprattutto di origine vegetale, contengono molecole organiche chiamate <b>principi attivi</b> con proprietà antibiotiche (in grado di contrastare lo sviluppo di microrganismi).", ["Principi attivi","Proprietà antibiotiche"]),
 C(T('19:51.4'), "<b>Allicina</b>: presente nell’aglio. Si sviluppa quando l’aglio viene pestato o rotto. Questo composto possiede diversi effetti antibiotici e antifungini.", ["Allicina","Aglio"]),
 C(T('20:26.6'), "<b>Capsidiolo</b>: presente nel pepe, nel peperoncino e nei peperoni. Possiede una funzione batteriostatica e fungicida.", ["Capsidiolo"]),
 C(T('20:40.2'), "<b>Umulone</b>: presente nei fiori femminili del luppolo. Le proprietà sono aperitive, digestive, sedative del sistema nervoso centrale e della sfera sessuale, antinfiammatorie e antibatteriche delle vie urinarie.", ["Umulone","Luppolo"]),
 C(T('21:29.5'), "<b>Lisozima</b>: enzima costituito da 129 amminoacidi, si trova nell’albume d’uovo e possiede una intensa attività battericida.", ["Lisozima","Albume d’uovo"]),
 C(T('22:09.6'), "Il lisozima lisa (rompe) la parete batterica di alcuni batteri. Legandosi alla superficie batterica ne riduce la carica elettrica negativa superficiale, in questo modo rende più facile la fagocitosi del batterio prima che intervengano i fagociti del sistema immunitario.", ["Lisa la parete batterica","Fagocitosi"]),
 C(T('22:52.2'), "Il lisozima viene impiegato come <b>conservante</b> all’interno dell’industria alimentare (come formaggi, grana).", ["Conservante"]),
])
PEZZO['A5_P2'] = dict(titolo="Antiossidanti e radicali liberi", cards=[
 C(T('23:04.8'), "Le molecole bioattive o biomolecole ad azione <b>antiossidante</b> e <b>anticancerogena</b> presenti nei vegetali sono costituite da 3 gruppi principali.", ["Antiossidanti","Anticancerogene"]),
 C(T('23:28.5'), "<b>Carotenoidi</b>: pigmenti di colore giallo-arancio o rosso, come ad esempio il licopene dei pomodori, che possiede capacità antiossidanti.", ["Carotenoidi","Licopene"]),
 C(T('23:39.3'), "<b>Polifenoli</b>: oltre 8000 biomolecole che nelle piante svolgono una funzione protettiva e di pigmentazione.", ["Polifenoli"]),
 C(T('24:15.1'), "<b>Glucosinolati</b>: presenti in ortaggi come broccoli e cavoli.", ["Glucosinolati"]),
 C(T('24:29.0'), "I benefici dati dai polifenoli e dai bioflavonoidi derivano dalle loro proprietà antiossidanti, che possono agire come <b>spazzini dei radicali liberi</b>.", ["Spazzini dei radicali liberi"]),
 C(T('24:41.3'), "I <b>radicali liberi</b> sono atomi o molecole o complessi molecolari reattivi, caratterizzati da un elettrone chiamato <b>elettrone spaiato</b>: questa caratteristica permette loro di legarsi ad altri radicali liberi o di togliere un elettrone ad altre molecole a loro vicine.", ["Radicali liberi","Elettrone spaiato"]),
 C(T('25:10.3'), "Quando vi è una produzione eccessiva di radicali liberi si ottiene lo <b>stress ossidativo</b>, causando un effetto catena che comporta il danneggiamento di cellule.", ["Stress ossidativo"]),
])
PEZZO['A5_P3'] = dict(titolo="Bioflavonoidi e fattori antinutrizionali", cards=[
 C(T('25:26.5'), "I <b>bioflavonoidi</b> sono importanti anche per la loro capacità di aumentare la resistenza alla rottura dei capillari e regolarizzano la loro permeabilità, impediscono l’ossidazione della vitamina C, proteggono dalle emorragie, possiedono capacità antivirali e anticancerogene.", ["Bioflavonoidi","Capillari"]),
 C(T('25:48.1'), "<b>Rutina</b>: glicoside flavonoide presente nel grano saraceno, agrumi, menta piperita, eucalipto e diverse fonti vegetali. Capace di legarsi al ferro bivalente, impedisce la formazione di radicali liberi che possono danneggiare le cellule.", ["Rutina","Ferro bivalente"]),
 C(T('26:17.2'), "Funzione antiossidante e inibisce la formazione di alcuni tipi di tumore.", []),
 C(T('26:30.9'), "<b>Curcumina</b>: estratto della curcuma. Proprietà antiossidanti.", ["Curcumina"]),
 C(T('26:41.0','la luteina'), "<b>Luteina</b>: presente in diversi alimenti di origine animale. Sostanza antiossidante.", ["Luteina"]),
 C(T('26:50.4'), "<b>Naringina</b>: presente nel pompelmo, limone e arancia. Le sue proprietà sono antiossidanti.", ["Naringina"]),
 C(T('27:00.5'), "<b>Antocianidine</b>: presenti nei pigmenti vegetali e frutti di bosco. Funzione preventiva di tumori.", ["Antocianidine"]),
 C(T('27:28.7'), "I <b>fattori vitaminosimili</b> sono biomolecole che non possiedono il ruolo delle vitamine ma hanno una funzione loro simile. Generalmente sono coenzimi che possiedono il compito di aiutare il metabolismo cellulare nelle funzioni metaboliche.", ["Fattori vitaminosimili","Coenzimi"]),
 C(T('28:13.4'), "I <b>fattori antinutrizionali</b> sono rappresentati da biomolecole che interferiscono in modo negativo con i meccanismi della nostra nutrizione. Si legano ad alcuni nutrienti e ne limitano l’assorbimento e in alcuni casi possono avere effetti tossici per il nostro organismo.", ["Fattori antinutrizionali"]),
 C(T('28:45.2'), "<b>Avidina</b>: nell’albume crudo, lega la biotina impedendone l’assorbimento.", ["Avidina","Biotina"]),
 C(T('29:00.0','i fitati'), "<b>Fitati</b>: nei legumi e cereali, ostacolano l’assorbimento di calcio, ferro, magnesio e zinco.", ["Fitati"]),
 C(T('29:11.2'), "<b>Solanina</b>: alcaloide tossico presente nelle parti verdi delle patate.", ["Solanina"]),
 C(T('29:20.0','l amigdalina'), "<b>Amigdalina</b>: nelle mandorle amare, può liberare acido cianidrico tossico.", ["Amigdalina"]),
 C(T('29:35.0'), "<b>Acido ossalico</b>: lega minerali formando ossalati (es. calcoli renali).", ["Acido ossalico","Ossalati"]),
])
PEZZO['A5_P4'] = dict(titolo="Positivo e negativo, in eccesso o in difetto", cards=[
 C(T('29:50.8'), "Quando parliamo di microelementi, parliamo di un funzionamento organico all’interno del nostro corpo che può essere visto da più punti di vista.", []),
 C(T('30:09.2'), "Abbiamo delle situazioni positive, delle situazioni neutre e delle situazioni negative.", ["Positivo","Neutro","Negativo"]),
 C(T('31:12.0'), "Viene sottovalutata la carenza di alcuni sali minerali, di vitamine, ma viene sottovalutato anche l’eccesso.", ["Carenza","Eccesso"]),
 C(T('31:47.6'), "All’interno dei microelementi vi sono anche molecole molto nocive per il nostro corpo: dobbiamo capire anche come eliminare questi fattori antinutrizionali.", ["Fattori antinutrizionali"]),
])
PEZZO['A4_P1']['cards'] += PEZZO.pop('A4_P2')['cards']; PEZZO['A4_P1']['titolo'] = 'L’acqua e il bilancio idrico'
if __name__ == '__main__':
    for k, v in PEZZO.items(): print(k, [c['t'] for c in v['cards']])
