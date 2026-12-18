import json, re, math
U=json.load(open('/home/work/trasc/unita.json'))
def cap(s): return s[:1].upper()+s[1:]
OV={ # unità lunghe divise in schede intere (parole della prof; refusi corretti)
12:["Cereali monocotiledoni (prima foglia embrionale):","Cereali maggiori (di maggior consumo: frumento, riso e mais);","Cereali minori (di minor consumo: orzo, avena, miglio, segale, sorgo e varietà come farro, kamut e triticale);"],
13:None,
20:["Il riso, invece, si diffuse in Asia a partire dal 4.000 a.C. diventando il simbolo della cultura orientale;","Nello stesso periodo il mais rappresentava, invece, il cereale fondamentale per le popolazioni dell'America centrale come i Maya e gli Inca."],
23:["La segale e l'avena entrarono nell'uso comune rispettivamente nel 400 a.C. e nel 100 d.C.","Oggi la conservazione delle cariossidi è riservata a silos ad atmosfera controllata con azoto che permettono di proteggere il raccolto dai parassiti senza l'uso di aria."],
31:["A queste varietà si aggiungono i grani antichi come il farro;","Grano khorasan conosciuto commercialmente come kamut (marchio registrato, coltivato sotto licenza biologica e caratterizzato da un elevato contenuto proteico);","Triticale (primo cereale creato dall'uomo tramite l'incrocio tra frumento e segale)."],
43:["Questo complesso processo industriale si articola in diverse fasi che comprendono:","Pulitura e insilaggio (per eliminare ogni traccia di impurità o sostanza estranea come sassolini o semi di infestanti);","Conservazione del grano in silos (per prevenire l'attacco di parassiti);","Condizionamento (questa fase serve a mettere a riposo i chicchi per standardizzare l'umidità della massa);","Miscelazione (viene attuata su diversi tipi di grano per ottenere sfarinati di qualità costante);","Macinazione vera e propria (riduce in polvere la mandorla farinosa)."],
47:["Il grado di abburattamento indica la quantità di farina espressa in chilogrammi che si estrae dalla macinazione di 100 chilogrammi di grano;","Maggiore sarà questo grado e maggiore sarà la quantità di farina ottenuta ma minore risulterà il suo livello di finezza."],
129:["Il mais è un alimento ad alta funzione energetica (circa il 75% da amidi); naturalmente privo di glutine;","Possiede il 10% circa di proteine (di basso valore biologico perché carenti di amminoacidi essenziali come la lisina e il triptofano);","Il 3% di lipidi è concentrato nel germe, da cui si ricava un olio ricco di acidi grassi polinsaturi."],
130:["Contiene vitamine B1 e B2, ma la niacina (vitamina PP) è presente in una forma non assimilabile;","Questo ha causato, nel corso della storia, la pellagra (malattia delle 3 D: diarrea, dermatite, demenza) nelle popolazioni contadine che si nutrivano quasi esclusivamente di polenta."],
172:["Contengono circa il 16% di amido, il 2% di proteine, vitamina C, vitamine del gruppo B e sali minerali come potassio e fosforo;","Importante è prestare attenzione alla solanina, una sostanza tossica che si trova nella buccia e nelle parti verdi;","Per questo motivo, le parti verdi e l'acqua di cottura delle patate con buccia verde non devono essere consumate."],
179:["Viene raccolto in inverno e cucinato in modo simile alla patata;","A differenza della patata, la sua riserva energetica non è l'amido ma l'inulina, un polisaccaride composto da fruttosio che lo rende adatto all'alimentazione dei diabetici."],
}
FIX={ # correzioni di refusi (ortografia) sul testo del PDF, da elencare nel rapporto
"Scienze e cultura":"Scienza e cultura","Cereale naturalmente privo":"Cereale naturalmente privo",
"vaseline":"vaselina","rizotuberi":"rizotubero","mentra":"mentre","Il sorgo, viene":"Il sorgo viene","Il grano saraceno, è":"Il grano saraceno è","La manioca o cassava, è":"La manioca o cassava è",
"Poaceae (Graminacee)":"Poaceae (Graminacee)","Alimenti":"Alimenti","camolino":"camolino","d'orzo":"d'orzo"}
LISTA_REFUSI=[]
def pulisci(t):
    t=t.strip()
    for a,b in FIX.items():
        if a in t and a!=b: LISTA_REFUSI.append((a,b)); t=t.replace(a,b)
    return cap(t)
def cards_for(rng):
    a,b=rng; out=[]
    for k in range(a,b+1):
        if OV.get(k): out+= [(k,pulisci(x)) for x in OV[k]]
        else: out.append((k,pulisci(U[k])))
    return out
def righe(t): return max(1,math.ceil(len(t)/54))
def gruppi(cards):
    slides=[]; cur=[]; h=0
    for k,t in cards:
        hh=righe(t)*60+44+20
        lead = cur and cur[-1][1].rstrip().endswith(':')
        if cur and (len(cur)>=3 or h+hh>800) :
            slides.append(cur); cur=[]; h=0
        cur.append((k,t)); h+=hh
    if cur: slides.append(cur)
    return slides
if __name__=='__main__':
    import sys; sys.path.insert(0,'/home/work/lib')
    from topics import T
    for t in T[1:]:
        c=cards_for(t['unita']); g=gruppi(c); print(t['n'],t['titolo'],len(c),'schede',len(g))
