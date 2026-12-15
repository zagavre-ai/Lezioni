import json,re
from scenes import *
from pack import TITLES
OLD=json.load(open(B+'../old/scambio/moda-economia-III-IV-lez03/testi_voci.json'))
NEWV=json.load(open('/tmp/claude-0/s/951941295389/scratchpad/wv/scambio/moda-economia-III-IV-lez03/testi_voci.json'))
V={**OLD,**NEWV}
DIG=[('millenovecentottantotto','1988'),('duemilaquattordici','2014')]
def dg(s):
    for a,b in DIG: s=s.replace(a,b)
    return s
RL=[["Marketing: creare relazioni di scambio soddisfacenti con i clienti","Il cliente è il cuore di tutte le attività aziendali","Miopia di marketing: guardare ai beni invece che ai benefici","Mercato: gli acquirenti con lo stesso bisogno o desiderio","Mercato obiettivo: il gruppo omogeneo di consumatori scelto dall'impresa"],
["Globalizzazione e tecnologia: il mercato diventa planetario","Più concorrenza: più costi di marketing e margini ridotti","Il consumatore confronta le offerte e condivide opinioni sui social media","Nuovi canali online: Privalia, Yoox, Net-a-porter, Zalando","Responsabilità sociale: tutela di consumatore, filiera e ambiente"],
["Analisi del consumatore: comportamenti prima, durante e dopo l'acquisto","6W, cioè le sei domande: what, who, where, why, how, when","Analisi della concorrenza: rivali diretti e indiretti","Fasi: identificare i concorrenti, definire il mercato, scegliere la strategia"],
["Differenziazione: un'immagine distintiva e riconoscibile","Leadership di costo: costi di produzione al livello più basso","Concentrazione: una nicchia con esigenze omogenee","Nicchia: capacità di marketing, dimensione sufficiente, offerta adattata"],
["Marketing strategico: obiettivi di medio e lungo termine","Marketing operativo: attua le decisioni con il marketing mix","4P, cioè prodotto, prezzo, distribuzione e promozione","Esempi: Louis Vuitton, MaxMara, H&M, Mango","Maison Martin Margiela: dal 1988 al 2014"],
["Ambiente di marketing: fattori controllabili e incontrollabili","Fattori interni: struttura e funzioni aziendali","Fattori esterni: microambiente e macroambiente","Microambiente: clienti, fornitori, intermediari, concorrenti","Quota di mercato relativa: sopra 1 leader, sotto 1 follower"],
["Cinque forze di Porter: misurano l'intensità della competizione","Barriere all'entrata: investimenti, marca, canali, economie di scala, politiche","Macroambiente: economico, politico-legislativo, tecnologico, sociale e culturale","Ambiente economico: reddito disponibile e disoccupazione","Consumerismo e ambientalismo"]]
def b(t): return t
def s_spec(k,page0):
    key=f'S{k+1}'; sents=V[key]; d,st,real=vinfo(key,sents)
    first=sents[0].split('. ',1)
    cards=[dg(first[1]) if len(first)>1 else dg(first[0])]+[dg(x) for x in sents[1:]]
    # tempi: la prima frase contiene titolo+contenuto
    scr=[];L=1.8
    for i in range(0,len(cards),3):
        grp=cards[i:i+3]; idx=list(range(i,i+len(grp)))
        t0s=[L+st[j] for j in idx]
        end=(L+st[i+3]-0.0) if i+3<len(cards) else None
        scr.append({'cards':[{'html':c,'t0':t} for c,t in zip(grp,t0s)],'t0':max(0,t0s[0]-0.4) if i else 0,'t1':0})
    total=L+d+1.6
    for i,s in enumerate(scr): s['t1']=(scr[i+1]['t0'] if i+1<len(scr) else total)
    return key,{'type':'cards','label':'APPROFONDIMENTO','title':TITLES[k],'screens':scr,'foot':'%s · Pagina %d'%(MAT,page0),'fi':0.3,'fo':0.3},total,[ (L+0.0,)] ,d,st,L
