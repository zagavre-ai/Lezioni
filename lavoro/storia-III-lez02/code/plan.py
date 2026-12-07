# Piano della lezione: Storia III · lezione 02 · «LA CRISI DELLA CHIESA. I REGNI NORMANNI»
import json
SEGS=json.load(open('/home/claude/w/asr/trasc_prof.json'))
# seg 607: tengo solo la prima frase intera (la seconda resta in sospeso nel parlato del docente)
SEGS[607]['testo']='Andiamo avanti, quindi il problema non si risolve.';SEGS[607]['fine']=3443.3
MATERIA='STORIA III'
TITOLO='LA CRISI DELLA CHIESA. I REGNI NORMANNI'
def T(i): return round(SEGS[i]['inizio'],1)
CAP={
 'monastero':"**Ricostruzione di un monastero.** Un monastero extraurbano, con il refettorio, i magazzini, il dormitorio, il mulino, il chiostro e la chiesa abbaziale.",
 'carta':"**L'espansione dei Normanni.** I Normanni attraversano l'Europa e conquistano progressivamente l'Italia del Sud.",
}
ARG=[
 dict(n=1,tit="La crisi morale e i centri di potere",slide="La crisi morale e i centri di potere",
      kw=["Simonia","Concubinato","Nicolaismo","Vescovi-conte","Alto clero"],
      segs=[(35,311)],
      cards=[("**Centri di potere ecclesiastici:** monasteri, abbazie e diocesi diventano ricchi centri economici e politici gestiti dall'aristocrazia.",T(117)),
             ("**Alto clero senza vocazione:** nobili scelti per guidare la Chiesa solo per ottenere prestigio e ricchezze (patrimoni terrieri).",T(127)),
             ("**Vescovi-conte ottoniani:** gli imperatori nominano vescovi fidati, trasformandoli in personalità politiche e amministratori piuttosto che guide spirituali.",T(204)),
             ("**Simonia:** diffusa pratica di compravendita delle cariche ecclesiastiche in cambio di denaro o beni materiali.",T(241)),
             ("**Concubinato:** condotta immorale del clero che viola l'obbligo di castità, dando vita a frequenti convivenze e famiglie di fatto.",T(256)),
             ("**Nicolaismo:** strettamente collegato al concubinato, indicava la tendenza dei preti a contrarre matrimoni o a vivere pubblicamente con concubine.",T(277))],
      photos=[('monastero',943.6,971.8)],
      ap=[('AP1_0',445),('AP1_1',565),('AP1_2',790),('AP1_3',940),('AP1_4',1047),('AP1_5',1258),('AP1_6',1550),('AP1_7',1700)]),
 dict(n=2,tit="I movimenti di riforma",slide="I movimenti di riforma",
      kw=["Cluny","Cistercensi","Certosini","Pataria"],
      segs=[(312,372)],
      cards=[("**Riforma monastica (Cluny):** nel 910 nasce in Borgogna l'abbazia di Cluny, modello basato su preghiera, studio e sottomissione diretta al papa per evitare il controllo dei nobili.",T(315)),
             ("**Ordini rigorosi:** nascono i cistercensi e i certosini, caratterizzati da eremitismo, ascesi e rifiuto delle ricchezze materiali.",T(324)),
             ("**Movimenti popolari:** la pataria a Milano unisce laici (artigiani e mercanti) che boicottano i sacerdoti corrotti e contestano la ricchezza del clero.",T(334)),
             ("**Clero «secolare» vs «regolare»:** i primi vivono nel mondo (sacerdoti, vescovi), i secondi seguono una regola monastica in isolamento.",T(357))],
      photos=[],
      ap=[('AP2_0',1830),('AP2_1',1905)]),
 dict(n=3,tit="Lo scontro tra papato e impero e lo scisma",slide="Lo scontro tra papato e impero e lo scisma",
      kw=["Niccolò II","Scisma d'Oriente","Dictatus papae","Canossa","Worms"],
      segs=[(373,606)],
      cards=[("**I papi riformatori:** Leone IX e Niccolò II combattono la corruzione; nel 1059 Niccolò II stabilisce che l'elezione del papa spetta solo ai cardinali.",T(385)),
             ("**Scisma d'Oriente (1054):** rottura definitiva per ragioni teologiche e politiche tra la Chiesa cattolica occidentale (Roma) e la Chiesa ortodossa orientale (Costantinopoli).",T(410)),
             ("**Gregorio VII e il *Dictatus papae* (1075):** documento che afferma il primato del papa su tutta la cristianità e il potere di deporre gli imperatori.",T(438)),
             ("**Lotta per le investiture:** scontro totale con l'imperatore Enrico IV sulla nomina dei vescovi.",T(518)),
             ("**Umiliazione di Canossa (1077):** Enrico IV è costretto a chiedere perdono al papa attendendo tre giorni nella neve.",T(535)),
             ("**Concordato di Worms (1122):** accordo finale che separa l'investitura religiosa (riservata al clero) da quella temporale (spettante al sovrano).",T(540))],
      photos=[],
      ap=[('AP3_0',2300),('AP3_1',2455),('AP3_2',2548),('AP3_3',2890),('AP3_4',3062),('AP3_5',3200),('AP3_6',3340)]),
 dict(n=4,tit="L'espansione normanna in Europa",slide="L'espansione normanna in Europa",
      kw=["Normandia","Hastings","Altavilla","Ruggero II"],
      segs=[(608,733)],
      cards=[("**Origini:** popolazioni scandinave si stanziano nel Nord della Francia, fondando il Ducato di Normandia.",T(608)),
             ("**Conquista dell'Inghilterra (1066):** il duca Guglielmo il Conquistatore sconfigge gli anglosassoni nella battaglia di Hastings e centralizza il potere monarchico.",T(633)),
             ("**Normanni nel Sud Italia:** cavalieri mercenari (tra cui la famiglia Altavilla) sfruttano le divisioni tra bizantini e longobardi per conquistare territori.",T(679)),
             ("**Alleanza con il papato (1059):** papa Niccolò II nomina Roberto il Guiscardo suo vassallo per ottenere protezione militare contro l'Impero.",T(699)),
             ("**Regno di Sicilia (1130):** fondato da Ruggero II dopo aver strappato l'isola ai musulmani; diventa un modello politico centralizzato e uno Stato fortemente multiculturale (influenze cattoliche, bizantine e arabo-islamiche).",T(710))],
      photos=[('carta',3869.9,3896.5)],
      ap=[('AP4_0',3705),('AP4_1',3790),('AP4_2',4015)]),
]
DROP_TXT={'Yeah.','Mm.','Mm','Uh','Um','Like.','Okay.'}
