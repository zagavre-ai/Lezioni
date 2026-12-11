# Testi delle voci Kore NUOVE (solo dal materiale del docente). Numeri in lettere; nomi stranieri nella loro lingua.
PILL={
 'PILL_1':["Dopo la guerra la capitale dell'arte si sposta da Parigi a New York.",
  "Molti maestri europei, come Mondrian, Ernst e Duchamp, fuggono negli Stati Uniti.",
  "La galleria Art of This Century di Peggy Guggenheim accoglie le nuove avanguardie.",
  "In Italia il piano INA-Casa, cioè alloggi pubblici a equo canone, risponde alla crisi degli alloggi: un esempio è il quartiere Tiburtino a Roma."],
 'PILL_2':["Frank Lloyd Wright progetta a New York il Guggenheim Museum: una rampa a spirale continua.",
  "Le Corbusier realizza l'Unité d'Habitation a Marsiglia, basata sul sistema di misura del Modulor.",
  "Poi crea le forme plastiche della Cappella di Ronchamp.",
  "Mies van der Rohe diffonde l'International Style: strutture in acciaio e vetro.",
  "Questo stile minimalista influenza città nuove, come Brasilia."],
 'PILL_3':["L'Informale rifiuta la forma tradizionale, figurativa o geometrica.",
  "Mette al centro la materia, il segno e il gesto spontaneo.",
  "Jean Fautrier esprime l'angoscia accumulando strati di materia pittorica.",
  "Jean Dubuffet usa l'ironia grottesca e i materiali poveri.",
  "Hans Hartung si concentra sulla forza dinamica del segno."],
 'PILL_4':["Lucio Fontana supera la tela per conquistare lo spazio reale.",
  "I suoi Concetti spaziali sono celebri per i buchi e per i tagli, le Attese.",
  "Alberto Burri usa materiali poveri e logori: la materia vissuta.",
  "Cuce i Sacchi di iuta e brucia la plastica nelle Combustioni.",
  "Crea superfici spaccate come terra secca: i Cretti."],
 'PILL_5':["La Scuola di New York è la prima vera avanguardia nata negli Stati Uniti.",
  "Si divide in Action Painting e Color Field Painting.",
  "L'Action Painting è la pittura d'azione, gestuale e istintiva.",
  "Jackson Pollock inventa il dripping: il colore cola sulla tela distesa a terra.",
  "Il Color Field Painting usa grandi campiture di colore, come in Mark Rothko."],
 'PILL_6':["Francis Bacon dipinge figure isolate e deformate, simboli della sofferenza del dopoguerra.",
  "Il suo capolavoro rielabora il ritratto di Innocenzo X di Velázquez.",
  "Alberto Giacometti crea sculture filiformi e scarnificate, che raccontano la solitudine.",
  "Henry Moore usa forme monumentali e levigate, con grandi vuoti che dialogano con lo spazio."],
}
VOCE_FIX=[("Innocenzo X","Innocenzo Decimo")]
def avoce(t):
    for a,b in VOCE_FIX:t=t.replace(a,b)
    return t
V={k:' '.join(avoce(x) for x in v) for k,v in PILL.items()}
V.update({
"MAP1":"Mappa: quali opere realizzano Le Corbusier e Wright? Arte Informale. Le Corbusier, Francia. Unité d'Habitation. Wright. Guggenheim.",
"MAP2":"Mappa: come si esprime l'Arte Informale in Italia? Arte Informale, Italia. Fontana. Concetti spaziali, Attese. Burri. Sacchi, Combustioni, Cretti.",
"MAP3":"Mappa: quali sono i protagonisti dell'Espressionismo astratto americano? Espressionismo astratto americano. Action Painting. Pollock, dripping, cioè gocciolamento. Color Field Painting. Bacon, Irlanda. Innocenzo Decimo di Velázquez.",
"MAPF":"Rivediamo le tre mappe della lezione. Prima mappa: Le Corbusier e Wright. Seconda mappa: Fontana e Burri. Terza mappa: Pollock e Bacon.",
"QUIZ_INTRO":"Quiz. Rispondi alle cinque domande. Per continuare serve almeno l'ottanta per cento di risposte giuste.",
"VERIFICA_INTRO":"Verifica finale. Dieci domande su tutta la lezione. Per superarla serve almeno l'ottanta per cento di risposte giuste.",
"COMPITI":"Compiti. Compito uno. Descrivi il contesto storico e culturale del secondo dopoguerra, spiegando perché la capitale dell'arte si sposta da Parigi a New York, anche grazie al ruolo di Peggy Guggenheim, e illustrando i principali sviluppi dell'architettura moderna attraverso le opere di Frank Lloyd Wright, Le Corbusier e Mies van der Rohe. Compito due. Definisci il significato e i caratteri fondamentali dell'Arte Informale in Europa, confrontando le ricerche dei pionieri francesi, Jean Fautrier, Jean Dubuffet e Hans Hartung, con le esperienze italiane dello Spazialismo di Lucio Fontana e della materia vissuta di Alberto Burri. Compito tre. Analizza l'Espressionismo Astratto americano nato nella Scuola di New York, distinguendo tra Action Painting e Color Field Painting e illustrando le tecniche e le poetiche di Jackson Pollock, Willem de Kooning e Mark Rothko. Compito quattro. Spiega come viene affrontato il tema della figura umana e dell'angoscia esistenziale nell'arte del dopoguerra, confrontando le deformazioni pittoriche di Francis Bacon, le sculture filiformi di Alberto Giacometti e le forme monumentali forate di Henry Moore. Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.",
"S1_R2":"Il Dopoguerra, da Parigi a New York. A causa della Seconda guerra mondiale molti maestri europei, come Mondrian, Ernst e Duchamp, fuggono a New York, che diventa la nuova capitale dell'arte. Peggy Guggenheim apre la galleria Art of This Century, punto di riferimento per le nuove avanguardie americane ed europee. In Europa, ferita dai bombardamenti, si risponde alla crisi degli alloggi con progetti pubblici, come il piano INA-Casa, cioè gli alloggi pubblici a equo canone pagati dallo Stato, e il quartiere Tiburtino a Roma.",
})
V["S2_R2"]="I maestri dell'architettura moderna. Frank Lloyd Wright progetta a New York il Guggenheim, un museo rivoluzionario basato su una rampa a spirale continua. Le Corbusier realizza l'Unité d'Habitation a Marsiglia, una città a misura d'uomo basata sul sistema del Modulor; poi rompe con il Razionalismo puro e crea le forme plastiche della Cappella di Ronchamp. Mies van der Rohe, con l'International Style, progetta strutture geometriche in acciaio e vetro, come la Farnsworth House e il Seagram Building, e influenza città nuove come Brasilia."
V["GL_R2"]="Ripassiamo le parole chiave della lezione. Informale: l'arte che rifiuta la forma e mette al centro materia, segno e gesto. Spazialismo: la conquista dello spazio reale oltre la tela, di Fontana. Cretti: le superfici spaccate di Burri, simili alla terra secca. Action Painting: la pittura d'azione, gestuale e istintiva. Dripping: il colore fatto colare sulla tela distesa a terra. Color Field Painting: la pittura di grandi campiture piatte di colore. Modulor: il sistema di misura di Le Corbusier."
if __name__=='__main__':
    import json;print(len(V),sum(len(v.split()) for v in V.values()),'parole')
