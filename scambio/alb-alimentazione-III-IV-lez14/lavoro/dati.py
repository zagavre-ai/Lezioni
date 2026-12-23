# -*- coding: utf-8 -*-
# Dati della lezione: pezzi della prof, slide e card (frasi intere dal testo della prof), parole chiave.
MATERIA = "Scienza e cultura dell'alimentazione"
TITOLO = "Sicurezza sul lavoro"
# card: (frase nel parlato per trovare l'inizio, t approssimato, testo)
# slide: titolo, [card...], parole chiave (<=5), immagine facoltativa
P = {}
P['D1a'] = dict(a=29.2, b=289.3, arg=1, slides=[
 dict(tit="Il Testo Unico sulla sicurezza", cards=[
  (29.2, "Il Decreto Legislativo n. 81/2008, ovvero Testo Unico sulla sicurezza sul lavoro (TUSL), si occupa della regolamentazione della sicurezza sul lavoro."),
  (45.5, "Viene applicato ad ogni lavoratore e ad ogni tipologia di lavoro, con l'obiettivo di tutelare la salute e la dignità della persona.")],
  kw=["D.Lgs. 81/2008","Testo Unico (TUSL)","Salute e dignità"]),
 dict(tit="Pericolo e rischio", cards=[
  (89.2, "È importante distinguere due concetti."),
  (108.7, "Pericolo: proprietà intrinseca di un fattore che ha il potenziale di causare danni."),
  (119.5, "Rischio: probabilità che si raggiunga il livello potenziale di danno nelle condizioni di impiego o esposizione a tale fattore.")],
  kw=["Pericolo","Rischio","Probabilità"]),
 dict(tit="I due tipi di rischio", cards=[
  (155.9, "I rischi si dividono in infortunistici (sicurezza del lavoratore) e igienico-ambientali (salute del lavoratore).")],
  kw=["Infortunistici","Igienico-ambientali"]),
 dict(tit="Due strategie", cards=[
  (197.3, "Per gestire la sicurezza il Testo Unico sulla Sicurezza sul Lavoro ha introdotto due strategie."),
  (213.0, "Prevenzione: disposizioni per evitare o ridurre i rischi professionali."),
  (250.7, "Protezione: misure finalizzate a limitare le conseguenze dannose di un evento già manifestatosi.")],
  kw=["Prevenzione","Protezione"]),
])
P['D1b'] = dict(a=290.0, b=424.0, arg=1, slides=[
 dict(tit="Esempi di protezione", cards=[
  (295.0, "Esempio di protezione: i Dispositivi di Protezione Individuale (DPI)."),
  (300.9, "Anche le divise Ho.Re.Ca. (Hotellerie, Restaurant e Café/Catering: bar e servizi di ristorazione), impiegate dagli OSA (operatori del settore alimentare), sono utili alla protezione di vario genere.")],
  kw=["DPI","Divise Ho.Re.Ca.","OSA"]),
 dict(tit="La segnaletica di sicurezza", cards=[
  (366.0, "La segnaletica specifica serve per la protezione da un determinato fattore di rischio."),
  (381.3, "È la segnaletica di sicurezza posta sotto la norma UNI EN ISO 7010:2012.")],
  kw=["Segnaletica","UNI EN ISO 7010:2012"]),
])
P['D2'] = dict(a=424.7, b=615.0, arg=2, slides=[
 dict(tit="Il Servizio di Prevenzione e Protezione", cards=[
  (424.7, "Le disposizioni legislative suggeriscono lo svolgimento del Servizio di Prevenzione e Protezione come gruppo di persone all'interno di ogni azienda."),
  (444.7, "L'azienda ha il compito di organizzare e gestire gli aspetti della sicurezza, rendendosi disponibile ai lavoratori attraverso il Responsabile del Servizio di Prevenzione e Protezione, ovvero RSPP.")],
  kw=["RSPP","Servizio di Prevenzione e Protezione"]),
 dict(tit="Il Datore di Lavoro", cards=[
  (475.0, "Il Datore di Lavoro (DL) ha i principali obblighi relativi all'osservanza della sicurezza sul luogo del lavoro."),
  (485.4, "Lavora a contatto con RSPP, Preposti, ASPP (Addetti del Servizio di Prevenzione e Protezione) e MC (Medico Competente).")],
  kw=["DL","RSPP","Preposti","ASPP","MC"]),
 dict(tit="Il Rappresentante dei Lavoratori", cards=[
  (528.8, "Il Rappresentante dei Lavoratori per la Sicurezza, ovvero RLS, deve informare il datore di lavoro sulle problematiche riscontrabili a lavoro sulla sicurezza.")],
  kw=["RLS","Informa il datore di lavoro"]),
 dict(tit="I documenti di base", cards=[
  (574.8, "Lo strumento utile per la redazione di documenti base è il Testo Unico."),
  (585.1, "Al suo interno troviamo il Documento di Valutazione dei Rischi (DVR) e il Piano di Emergenza e Evacuazione.")],
  kw=["DVR","Piano di Emergenza e Evacuazione"]),
 dict(tit="L'organigramma della sicurezza", img="org", imgt=597.8, cards=[]),
])
P['D3'] = dict(a=616.3, b=710.7, arg=3, slides=[
 dict(tit="La norma UNI EN ISO 7010:2012", cards=[
  (616.3, "La norma UNI EN ISO 7010:2012 prevede forme e colori specifici per la segnaletica di sicurezza.")],
  kw=["Forme","Colori"]),
 dict(tit="Divieto, antincendio, avvertimento", cards=[
  (640.3, "Rosso (divieto): forma rotonda, pittogramma nero su fondo bianco.|rotondo_div"),
  (650.1, "Rosso (antincendio): forma quadrata o rettangolare, pittogramma bianco su fondo rosso.|quad_rosso"),
  (660.0, "Giallo (avvertimento): forma triangolare, pittogramma nero su fondo giallo.|tri_giallo")],
  kw=["Divieto","Antincendio","Avvertimento"]),
 dict(tit="Prescrizione e salvataggio", cards=[
  (672.9, "Azzurro (prescrizione): forma rotonda, pittogramma bianco su fondo azzurro.|rotondo_az"),
  (684.4, "Verde (salvataggio): forma quadrata o rettangolare, pittogramma bianco su fondo verde.|quad_verde")],
  kw=["Prescrizione","Salvataggio"]),
])
P['D4a'] = dict(a=711.2, b=855.2, arg=4, slides=[
 dict(tit="L'HACCP", cards=[
  (713.5, "L'HACCP (Hazard Analysis and Critical Control Points) permette all'operatore del settore alimentare (OSA) di garantire la sicurezza lungo tutta la filiera."),
  (736.3, "Si basa su un manuale di autocontrollo e schede operative.")],
  kw=["HACCP","OSA","Filiera"]),
 dict(tit="Cuocere bene i cibi", cards=[
  (779.0, "Regola di igiene: cuocere bene i cibi, almeno 70 °C al cuore.")],
  kw=["70 °C al cuore"]),
 dict(tit="La zona pericolosa", cards=[
  (815.0, "Conservare gli alimenti fuori dalla zona pericolosa (tra i 7 °C e i 65 °C), dove i batteri si moltiplicano molto velocemente.")],
  kw=["Zona pericolosa","Da 7 °C a 65 °C"]),
])
P['D4b'] = dict(a=856.3, b=1026.8, arg=4, slides=[
 dict(tit="L'albero delle decisioni", cards=[
  (859.4, "Per identificare i CCP (Punti Critici di Controllo) si utilizza l'albero delle decisioni."),
  (869.1, "Questo strumento aiuta a stabilire se una fase di lavoro (come il ricevimento merci o lo stoccaggio) può essere controllata per eliminare o ridurre un pericolo.")],
  kw=["CCP","Albero delle decisioni"]),
 dict(tit="Le azioni correttive", cards=[
  (892.0, "Se si verifica un'anomalia come una temperatura inadeguata, è necessario applicare azioni correttive nell'immediato."),
  (920.6, "Si ripristinano le condizioni o si eliminano i prodotti alterati.")],
  kw=["Anomalia","Azioni correttive"]),
 dict(tit="L'albero delle decisioni", img="albero", imgt=928.0, zoom=[(928.0,None),(949.8,'q1'),(966.9,'q2'),(987.3,'q3'),(1005.7,None)], cards=[]),
])
P['D5a'] = dict(a=1027.0, b=1132.5, arg=5, slides=[
 dict(tit="Il Regolamento UE 1169/2011", cards=[
  (1027.0, "Le etichette seguono il Regolamento UE (Unione Europea) 1169/2011."),
  (1053.4, "Devono essere chiare, leggibili e in lingua italiana.")],
  kw=["Reg. UE 1169/2011","Chiare e leggibili","Lingua italiana"]),
 dict(tit="Le indicazioni obbligatorie", cards=[
  (1060.6, "Le indicazioni obbligatorie includono denominazione di vendita ed elenco degli ingredienti."),
  (1070.0, "Gli allergeni, ovvero sostanze che possono provocare reazioni allergiche, devono essere evidenziati rispetto agli altri ingredienti."),
  (1082.8, "Possono essere scritti in grassetto, avere un fondo diverso o essere sottolineati.")],
  kw=["Denominazione di vendita","Ingredienti","Allergeni"]),
 dict(tit="I quattordici allergeni", img="allerg", imgt=1098.0, cards=[]),
])
P['D5b'] = dict(a=1133.0, b=1244.3, arg=5, slides=[
 dict(tit="Gli additivi", cards=[
  (1133.0, "Additivi: sostanze aggiunte volontariamente (coloranti, conservanti, ecc.)."),
  (1146.0, "Sono indicati con il loro nome scientifico o con la sigla «E» seguita da un numero.")],
  kw=["Additivi","Sigla E + numero"]),
 dict(tit="Le regole sugli additivi", cards=[
  (1180.3, "Ci sono regole di sicurezza: alcuni additivi non possono essere inclusi."),
  (1193.7, "Per esempio negli insaccati DOP (denominazione di origine protetta), che non possono contenere nessun additivo."),
  (1220.9, "Se l'additivo non è a norma, il prodotto non può essere venduto.")],
  kw=["Additivi vietati","DOP"]),
 dict(tit="Chiarezza in etichetta", cards=[
  (1239.4, "L'etichetta deve essere sempre chiara, ben leggibile e in lingua italiana.")],
  kw=["Chiara","Leggibile","In italiano"]),
])

P['D0'] = dict(a=1.4, b=28.4, arg=0, slides=[dict(tit='', cover=True, cards=[(1.4,'')])])
