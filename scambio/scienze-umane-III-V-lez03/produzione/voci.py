# testi per le voci Kore: numeri in lettere, nomi nella loro lingua, nome del docente mai
V = {}
V['BENVENUTO'] = "Benvenuti alla lezione di Scienze umane: Strategie di adattamento all'ambiente. Oggi vediamo quattro argomenti: l'economia di acquisizione, l'allevamento, l'agricoltura e la produzione industriale."
APPR = {
1: "Gli ultimi cacciatori-raccoglitori. Oggi ne restano poche migliaia in tutto il mondo. Gli inuit vivono tra i ghiacci, vicino al polo nord. I pigmei abitano la foresta equatoriale. I boscimani vivono nei deserti africani e gli aborigeni australiani, come gli aranda, in Australia. Tutti testimoniano un perfetto adattamento a condizioni ambientali estreme. Ma sono esposti al rischio di estinzione e di assimilazione culturale. Per studiarli l'antropologo Alfred Radcliffe-Brown ha usato l'osservazione partecipante e la ricerca sul campo a lungo termine, nelle isole Andamane e in Australia.",
2: "Gli allevatori di oggi. Esistono ancora popoli che vivono di allevamento: i tuareg, i masai, i sami e gli allevatori di cammelli al-Murrah. Per loro il bestiame è la principale fonte di sostentamento, ma è anche il simbolo supremo di prestigio sociale. Sono società fortemente patriarcali, basate sulla parentela e prive di un'autorità centrale. Spesso sono instabili e conflittuali, a causa della gestione dei confini e dei furti di bestiame. Oggi affrontano sfide immense: la perdita delle terre da allevamento e i confini geopolitici moderni, spesso instabili.",
3: "Dalla Mezzaluna fertile al mondo. Circa diecimila anni fa la temperatura si alza dopo l'ultima glaciazione e si diffondono i cereali selvatici. La popolazione aumenta e servono nuove fonti di cibo. Con strumenti in pietra levigata, come falcetti e mortai, si raccolgono e si lavorano i chicchi. La culla di questa trasformazione è la Mezzaluna fertile, dove sorgono i primi insediamenti stabili: Gerico e Çatal Hüyük. Poi l'agricoltura nasce in modo indipendente anche in Cina, nell'America centrale e meridionale, e nell'America settentrionale. L'archeologo Vere Gordon Childe la definì una svolta epocale: un processo lungo, complesso e graduale.",
4: "Dall'industria quattro punto zero alla cinque punto zero. La quarta rivoluzione industriale si basa sulla digitalizzazione, sull'interconnessione tra uomo e macchina tramite l'internet delle cose, sull'analisi dei big data e sulla stampa tridimensionale. Oggi si parla già di industria cinque punto zero, un paradigma promosso dalla Commissione Europea, che rimette al centro il benessere del lavoratore, la resilienza e la sostenibilità ambientale. Creatività umana, sostenibilità e nuove tecnologie non devono essere nemici, ma collanti tra loro.",
}
for k,t in APPR.items(): V[f'A{k}_APPROF']=t
MAP = {
1: ["Ecco la mappa dell'economia di acquisizione.",
    "È una forma di economia basata sul prelievo dei prodotti dalla natura.",
    "È la prima strategia di sopravvivenza attuata dal genere umano, praticata oggi da un'esigua minoranza.",
    "Si esplica attraverso la raccolta, la caccia e la pesca."],
2: ["Ecco la mappa dell'allevamento.",
    "Presuppone la domesticazione degli animali, favorita dalla mutazione genetica di alcune specie e dalle caratteristiche specifiche di alcuni tipi di animali, più docili e adattabili.",
    "È praticato da società di pastori, caratterizzate da stile di vita nomade o seminomade, instabilità, patrilinearità e assenza di stratificazione sociale o autorità centrale.",
    "Oggi può essere intensivo: gli animali sono allevati in stalle meccanizzate.",
    "Oppure estensivo: gli animali sono allevati in grandi spazi aperti."],
3: ["Ecco la mappa dell'agricoltura.",
    "Inizia con la rivoluzione neolitica,",
    "la quale segna il passaggio da un'economia acquisitiva a un'economia produttiva.",
    "Si è trasformata grazie all'impiego di nuovi macchinari,",
    "alla scoperta di nuove fonti di energia,",
    "alla ricerca scientifica",
    "e a una nuova attenzione per l'ambiente."],
4: ["Ecco la mappa della rivoluzione industriale.",
    "Si articola in quattro fasi,",
    "che prevedono la progressiva introduzione di nuovi macchinari, nuove fonti di energia e nuove tecnologie.",
    "Presenta conseguenze positive: crescita demografica ed economica, sviluppo sociale e politico.",
    "Conseguenze negative: disuguaglianze sociali e rischi ambientali.",
    "E nuove criticità e opportunità, legate alla digitalizzazione e alla diffusione dell'intelligenza artificiale."],
}
for k,L in MAP.items():
    for i,t in enumerate(L,1): V[f'A{k}_M{i}']=t
RIP = {1:"l'economia di acquisizione",2:"l'allevamento",3:"l'agricoltura",4:"la produzione industriale"}
for k,t in RIP.items(): V[f'A{k}_RIP']=f"Ripassiamo insieme {t}. Guarda lo schema e ripeti ad alta voce."
SCH = {
1: ["Economia di acquisizione: si prende direttamente ciò che offre la natura.",
    "Raccolta: la pratica più antica, compito delle donne.",
    "Caccia: più tardiva, con cattura e uccisione. Si chiude con la spartizione della carne.",
    "Pesca: la terza grande risorsa, con fiocina, reti e imbarcazioni.",
    "Oggi: restano poche migliaia di cacciatori-raccoglitori."],
2: ["Domesticazione: nasce da una mutazione genetica che rende gli animali più docili.",
    "L'uomo controlla nutrizione, mobilità e riproduzione degli animali.",
    "Due modelli di allevamento: stanziale e pastorale.",
    "Società pastorali: comunità itineranti, con la transumanza.",
    "Tratti comuni: bestiame come prestigio, società patriarcali, nessuna autorità centrale."],
3: ["Rivoluzione neolitica: circa diecimila anni fa, nella Mezzaluna fertile.",
    "Si passa dall'economia di acquisizione all'economia produttiva.",
    "Sedentarietà: nascono i primi villaggi, come Gerico e Çatal Hüyük.",
    "Divisione del lavoro e stratificazione sociale: artigiani, guerrieri, sacerdoti e re.",
    "Nei secoli: aratro pesante, rotazione triennale, mais e patata, meccanizzazione."],
4: ["Prima rivoluzione: fine Settecento, macchina a vapore e fabbrica.",
    "Seconda: fine Ottocento, elettricità, petrolio e catena di montaggio.",
    "Terza: dopo la guerra, informatica, elettronica e automazione.",
    "Quarta: oggi, digitalizzazione, big data, intelligenza artificiale e robotica.",
    "Sfida di oggi: sostenibilità ed economia circolare."],
}
for k,L in SCH.items():
    for i,t in enumerate(L,1): V[f'A{k}_S{i}']=t
GL = [("Glossario: le parole chiave della lezione."),
 "Economia di acquisizione: prelievo diretto di ciò che offre la natura, senza tecniche produttive.",
 "Domesticazione: processo con cui l'uomo controlla nutrizione, mobilità e riproduzione degli animali.",
 "Transumanza: spostamento stagionale del bestiame alla ricerca di pascoli.",
 "Rivoluzione neolitica: passaggio da un'economia di acquisizione a un'economia produttiva, circa diecimila anni fa.",
 "Sedentarietà: vita stabile in villaggi, resa possibile da una disponibilità stabile di cibo.",
 "Stratificazione sociale: società complessa e gerarchica, che abbandona l'egualitarismo dei cacciatori-raccoglitori.",
 "Economia circolare: riduzione degli sprechi, riciclo, riutilizzo e rigenerazione dei materiali.",
 "Sviluppo sostenibile: sviluppo che soddisfa i bisogni delle generazioni presenti senza compromettere quelle future."]
for i,t in enumerate(GL): V[f'G{i}']=t
MF = ["Ecco la mappa di tutta la lezione: le strategie di adattamento all'ambiente.",
 "L'economia di acquisizione: raccolta, caccia e pesca.",
 "L'allevamento: dalla domesticazione degli animali alle società pastorali.",
 "L'agricoltura: dalla rivoluzione neolitica ai nuovi macchinari.",
 "La produzione industriale: quattro fasi, con conseguenze positive, negative e nuove criticità."]
for i,t in enumerate(MF,1): V[f'MF{i}']=t
V['RIEP'] = "Ripassiamo insieme ciò che abbiamo imparato. Primo: l'economia di acquisizione, cioè raccolta, caccia e pesca. Secondo: l'allevamento, nato dalla domesticazione degli animali. Terzo: l'agricoltura, con la rivoluzione neolitica di circa diecimila anni fa. Quarto: la produzione industriale, dalla macchina a vapore all'industria quattro punto zero."
if __name__=='__main__':
    import json
    out=[{"nome":k,"testo":v} for k,v in V.items()]
    json.dump(out,open('testi_voci.json','w'),ensure_ascii=False,indent=1)
    print(len(out),'voci',sum(len(v.split()) for v in V.values()),'parole')
V['COMPITI']="Che cosa si intende per economia di acquisizione e come si organizzavano la raccolta e la caccia in relazione ai ruoli di genere e alle regole di spartizione delle risorse nella comunità? Quali furono i passaggi chiave della rivoluzione neolitica e quali profonde conseguenze demografiche, economiche e sociali derivarono dal passaggio alla sedentarietà e alla produzione di eccedenze alimentari? Come si è evoluta l'agricoltura dal Medioevo fino all'età industriale e quali sono i tratti sociali, economici e organizzativi che caratterizzano l'allevamento e le società pastorali? Quali sono le caratteristiche principali delle quattro rivoluzioni industriali e in che modo soluzioni come l'economia circolare e l'agricoltura verticale rispondono oggi ai danni ecologici provocati dall'industrializzazione?"
V['COMPITI_FINE']="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
