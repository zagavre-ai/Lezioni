import json
from voci_testi import V
tag='moda-ideazione-III-IV-lez14'
out=[{"nome":k,"testo":v} for k,v in V.items()]
imgs=[
 {"nome":"IMG_COPERTINA","descrizione":"Figurino da stilista di una dama italiana del Cinquecento, in piedi, figura intera: busto rigido che appiattisce il petto, ampia gonna a campana sostenuta dalla faldiglia, maniche gonfie a sbuffo con tagli, gorgiera bianca al collo, tessuto di seta scura con motivo a melagrana dorata. Soggetto intero con margine, fondo bianco."},
 {"nome":"IMG_T1_sarto","descrizione":"Un sarto italiano del Cinquecento al lavoro nella sua bottega, con un grande libro aperto che raccoglie disegni di abiti, mostrato a un cliente: stoffe pesanti scure, metro e forbici sul tavolo. Scena intera con margine, fondo bianco."},
 {"nome":"IMG_T2_uomo","descrizione":"Figurino da stilista di un gentiluomo italiano del Cinquecento in piedi, figura intera, di tre quarti: giuppone corto in vita con imbottiture a petto d'anitra, colletto e polsini con piccole lattughe di lino bianco, braghesse a metà coscia con profondi tagli verticali che mostrano la fodera, calze aderenti, scarpe basse, berretta piatta di velluto scuro con piume, barba corta e baffetti. Soggetto intero con margine, fondo bianco."},
 {"nome":"IMG_T2_sopravvesti","descrizione":"Quattro figure maschili cinquecentesche affiancate, intere, ognuna con una sopravveste diversa: robone lungo e ampio con maniche foderate di pelliccia; lucco lungo fino ai piedi, sobrio; tabarro corto a mezza coscia con cappuccio; cappa corta da cavallo. Stile figurino da stilista, ognuno intero con margine, fondo bianco."},
 {"nome":"IMG_T3_silhouette","descrizione":"Figurino da stilista che mostra la costruzione della silhouette femminile del Cinquecento: a sinistra la dama vestita con gonna a campana; a destra la stessa figura con gli strati visibili, camicia di lino, busto con stecche di balena e faldiglia a cerchi di legno sotto la gonna. Soggetto intero con margine, fondo bianco."},
 {"nome":"IMG_T3_pianelle","descrizione":"Un paio di pianelle cinquecentesche con zeppe vertiginose molto alte, accanto a una dama in abito lungo che ne mostra l'altezza; acquerello da stilista, soggetto intero con margine, fondo bianco."},
 {"nome":"IMG_T5_maniche","descrizione":"Tre maniche femminili cinquecentesche disegnate affiancate, come in un figurino: manica a sbuffo ad attaccatura bassa, gonfia sul braccio e aderente sull'avambraccio; manica larga ad ala portata rovesciata; spalla con baragoni a grossi rulli imbottiti. Fondo bianco, ogni manica intera con margine."},
 {"nome":"IMG_T5_colletti","descrizione":"Tre colletti femminili del Cinquecento disegnati affiancati: colletto rialzato dietro la nuca e aperto davanti con gemme; gorgiera pieghettata a cerchio continuo, colletto albo; colletto semplice di lino bianco con piccole ruches. Acquerello da stilista, fondo bianco, intero con margine."},
 {"nome":"IMG_T5_zimarra","descrizione":"Figurino da stilista di una dama con la zimarra del tardo Cinquecento: soprabito lungo fino ai piedi, ampio e svasato, maniche corte, aperto sul davanti e chiuso da alamari e bottoni preziosi, tessuto sontuoso con passamanerie; sotto, capigliara a turbante con rete di velluto e nodi di nastro rossi. Figura intera con margine, fondo bianco."},
 {"nome":"IMG_T6_oggi","descrizione":"Figurino da stilista contemporaneo ispirato al Cinquecento: top nero con scollatura profilata da volant rossi, gonna a palloncino grigia plissettata con tagli verticali da cui emerge una fodera rossa; figura intera con margine, fondo bianco."},
]
import os
os.makedirs(f'/tmp/w/prod/out/scambio/{tag}',exist_ok=True)
json.dump(out,open(f'/tmp/w/prod/out/scambio/{tag}/testi_voci.json','w'),ensure_ascii=False,indent=1)
json.dump(imgs,open(f'/tmp/w/prod/out/scambio/{tag}/immagini.json','w'),ensure_ascii=False,indent=1)
print(len(out),len(imgs))
