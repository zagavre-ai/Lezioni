# righe di ripasso: (testo a schermo, testo parlato)
P={
1:("Il sistema moda",[
 ("Il ciclo della moda ha tre fasi: introduzione, gradimento e declino.",None),
 ("Lo stile è l'espressione di un'identità individuale, oltre le singole mode.",None),
 ("Le componenti sono tre: settore della moda, servizi per la moda e distribuzione.",None),
 ("I servizi sono creativi, di comunicazione, di rapporto con i clienti e di consulenza.",None),
 ("Le imprese sono rappresentate da associazioni, come Sistema Moda Italia e la Camera Nazionale della Moda.",None)]),
2:("Il Made in Italy",[
 ("Il Made in Italy è un marchio di creatività, qualità e stile di vita.",None),
 ("La creatività tecnologica unisce l'effetto Rinascimento e la tecnologia delle piccole imprese.",None),
 ("Dagli anni ’70 industria e creatività collaborano: design e modellistica, produzione, distribuzione e comunicazione.","Dagli anni settanta industria e creatività collaborano: design e modellistica, produzione, distribuzione e comunicazione."),
 ("Il successo dei prodotti italiani nasce da estetica, artigianalità, autenticità, cultura e varietà.",None),
 ("Il consumatore ha uno status medio-alto, è competente e curioso, ha disponibilità alla spesa e attenzione al benessere.",None)]),
3:("Imprese, distretti e subfornitura",[
 ("L'impresa integrata riunisce tutte le funzioni in un solo luogo: è l'insourcing.",None),
 ("Ha costi alti e poca flessibilità: per questo si ricorre all'outsourcing.",None),
 ("La rete di imprese è fatta da piccole e medie imprese specializzate, coordinate da una casa-madre.",None),
 ("Il distretto industriale è un insieme di imprese unite da relazioni, in un'area geografica circoscritta.",None),
 ("Con la subfornitura si lavora per un'azienda committente: conto terzi o prodotto su commessa.",None)]),
4:("La filiera del tessile-abbigliamento",[
 ("La filiera è il percorso del prodotto, dalle materie prime ai prodotti finiti.",None),
 ("Le filiere principali sono due: tessile-abbigliamento e pelle-calzature-accessori.",None),
 ("La filiera tessile-abbigliamento ha tre settori: fibre, tessile e abbigliamento.",None),
 ("La pura lana vergine è certificata dal 1964 dall'I.W.S., cioè International Wool Secretariat.","La pura lana vergine è certificata dal millenovecentosessantaquattro dall'I.W.S., cioè International Wool Secretariat."),
 ("Il settore tessile comprende filatura, tessitura e nobilitazione: candeggio, tintura e finissaggio.",None)]),
5:("Il settore abbigliamento",[
 ("Il settore abbigliamento riguarda le fasi a valle della filiera: confezione e maglieria.",None),
 ("Prevalgono le piccole e medie imprese di origine artigianale, che lavorano in piccoli lotti.",None),
 ("I filoni sono tre: uomo, donna e bambino.",None),
 ("L'offerta si divide in linea uomo, linea donna e linea bambino.",None),
 ("Le imprese vanno dai grandi gruppi industriali ai subfornitori: terzisti e façonisti.",None)]),
6:("Il timing della filiera e i modelli di attività",[
 ("Le filature studiano le tendenze quasi due anni prima dell'arrivo nei negozi.",None),
 ("Le fiere di settore regolano queste fasi.",None),
 ("Programmato: due collezioni stagionali, lead time di 3-4 mesi e time to market di 9-10 mesi.","Programmato: due collezioni stagionali, lead time di tre, quattro mesi e time to market di nove, dieci mesi."),
 ("Pronto moda: lead time di 2 settimane e time to market da 20 giorni a 2 mesi.","Pronto moda: lead time di due settimane e time to market da venti giorni a due mesi."),
 ("Semiprogrammato: collezioni di base con pre-collezioni e flash.",None)]),
7:("Il fast fashion e i casi aziendali",[
 ("Il fast fashion ha grande copertura geografica, produzione delocalizzata e mini collezioni continue.",None),
 ("Sandro Ferrone: 800 modelli di base e micro-collezioni flash ogni settimana.","Sandro Ferrone: ottocento modelli di base e micro-collezioni flash ogni settimana."),
 ("Zara completa il ciclo operativo in 5 settimane.","Zara completa il ciclo operativo in cinque settimane."),
 ("Primark punta su bassi costi di gestione, rotazione rapida e grandi negozi.",None)]),
}
COMPITI=[
"Che cosa si intende per sistema moda e quali sono le sue principali componenti?",
"Descrivi le fasi del ciclo della moda e spiega come una tendenza nasce, si diffonde e declina.",
"Perché il Made in Italy è considerato un elemento di eccellenza nel settore moda? Quali caratteristiche lo contraddistinguono?",
"Che differenza c'è tra impresa integrata, rete di imprese e distretto industriale?",
"Che cos'è la filiera del tessile-abbigliamento e quali sono le principali fasi che la compongono?",
"Spiega il concetto di subfornitura e descrivi le due principali tipologie di subfornitura presenti nel settore moda.",
"Quali differenze esistono tra imprese del programmato, pronto moda, semiprogrammato e fast fashion?"]
ORD=['Primo compito','Secondo compito','Terzo compito','Quarto compito','Quinto compito','Sesto compito','Settimo compito']
INTRO="Benvenuti alla lezione «Moda e filiera», di Economia e marketing delle aziende della moda. Oggi vediamo la struttura del sistema moda italiano e l'organizzazione della sua filiera produttiva nel settore tessile-abbigliamento."
# Sette argomenti letti dopo la voce della prof
INTRO_ARG="Ecco i sette argomenti: il sistema moda; il Made in Italy; imprese, distretti e subfornitura; la filiera del tessile-abbigliamento; il settore abbigliamento; il timing della filiera e i modelli di attività; il fast fashion e i casi aziendali."
CFIN="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
def voci():
    out=[]
    for n,(t,r) in P.items():
        for k,(s,sp) in enumerate(r,1):
            out.append({'nome':f'RIP{n}_{k}','testo':sp or s})
    return out
