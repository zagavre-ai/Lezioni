import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from dati import *
V = []
V.append(dict(nome="BENVENUTO", testo=BENVENUTO))
V.append(dict(nome="ARGOMENTI", testo=ARGOMENTI_VOCE))
V.append(dict(nome="RITORNO", testo=RITORNO))
for k, a in APPROF.items(): V.append(dict(nome=k, testo=a['testo']))
for k, m in MAPPE.items():
    parti = [m['say_titolo']]
    for tit, items, col in m['rami']:
        parti.append(tit.capitalize().rstrip() + ".")
        parti += [s for _, s in items]
    V.append(dict(nome="MAPPA_" + k, testo=" ".join(parti)))
for k, righe in PILLOLE.items(): V.append(dict(nome="PILLOLA_" + k, testo=" ".join(righe)))
V.append(dict(nome="GLOSSARIO", testo=GLOSS_VOCE))
V.append(dict(nome="RIPASSO_FINALE", testo=RIPASSO_VOCE))
V.append(dict(nome="MAPPA_FINALE", testo=MAPPA_FIN_VOCE))
V.append(dict(nome="VERIFICA", testo=VERIFICA_VOCE))
ordn = ("Primo", "Secondo", "Terzo", "Quarto", "Quinto")
V.append(dict(nome="COMPITI", testo=" ".join(f"{ordn[i]} compito. {t}" for i, t in enumerate(COMPITI)) + " " + COMPITI_CHIUSURA))
json.dump(V, open('testi_voci.json', 'w'), ensure_ascii=False, indent=1)
print(len(V), 'voci', sum(len(v['testo'].split()) for v in V), 'parole')
for v in V: print(v['nome'], len(v['testo'].split()))
IM = [
 dict(nome="IMG_COPERTINA", descrizione="natura morta con cibi freschi dell'alimentazione: arance, limoni, broccoli, carote, pomodori, uova, mandorle e un bicchiere d'acqua, composti insieme su un ripiano"),
 dict(nome="IMG_SOLE", descrizione="un bambino che gioca all'aperto sotto un sole luminoso, con i raggi del sole che arrivano sulla pelle delle braccia"),
 dict(nome="IMG_AGRUMI", descrizione="arance e limoni interi e tagliati a metà, con foglie, accanto a una pannocchia gialla"),
 dict(nome="IMG_OSSA", descrizione="uno scheletro umano a figura intera con ossa e denti ben visibili, in posizione frontale, a colori tenui"),
 dict(nome="IMG_ACQUA", descrizione="una brocca d'acqua e un bicchiere pieno, con gocce d'acqua e un cubetto di ghiaccio"),
 dict(nome="IMG_UOVA", descrizione="alcune uova intere e un uovo rotto con tuorlo e albume in una ciotola"),
 dict(nome="IMG_BROCCOLI", descrizione="broccoli e cavoli, pomodori maturi e una carota, disposti insieme"),
 dict(nome="IMG_PATATA", descrizione="alcune patate con le parti verdi sulla buccia, accanto a mandorle amare e ai loro gusci"),
 dict(nome="IMG_AGLIO", descrizione="teste d'aglio, spicchi pestati e una cipolla tagliata, con foglie di prezzemolo, origano e timo"),
 dict(nome="IMG_LUPPOLO", descrizione="fiori di luppolo e un boccale di birra con la schiuma, su un tavolo"),
]
json.dump(IM, open('immagini.json', 'w'), ensure_ascii=False, indent=1)
