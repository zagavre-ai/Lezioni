# Contenuto delle slide del prof (parole sue), divise in pagine da 2 card
S={
'S2a':dict(t='Introduzione alla psicologia ambientale',cards=[
 '**Definizione e obiettivi:** disciplina nata nella seconda metà del Novecento per studiare le relazioni tra le persone e i contesti in cui vivono.',
 '**Le radici storiche:** il naturalista Humboldt già nel 1808 parlava di un’intima connessione tra la natura e la vita interiore dell’uomo.'],
 k=['Psicologia ambientale','Humboldt','Novecento']),
'S2b':dict(t='Introduzione alla psicologia ambientale',cards=[
 '**Origini teoriche:** affonda le radici nella Gestalt e nel cognitivismo.',
 '**Primi studi (1958):** Proshansky e Ittelson analizzano per la prima volta gli effetti degli spazi ospedalieri sui pazienti.'],
 k=['Gestalt','Cognitivismo','Proshansky','Ittelson']),
'S3a':dict(t='Ambiti di applicazione e benessere',cards=[
 '**Promozione della salute:** la disciplina contribuisce a migliorare la qualità della vita in diversi contesti quotidiani.',
 '**Organizzazione urbanistica:** progettazione inclusiva delle città e riqualificazione delle periferie.'],
 k=['Salute','Urbanistica','Periferie']),
'S3b':dict(t='Ambiti di applicazione e benessere',cards=[
 '**Spazi di lavoro:** miglioramento del comfort attraverso la gestione di rumore, illuminazione e rispetto della privacy.',
 '**Spazi scolastici:** ottimizzazione delle aule basata sulla cromoterapia e sulla corretta disposizione di banchi e cattedre.'],
 k=['Comfort','Cromoterapia','Aule']),
'S4a':dict(t='La nascita della società dei consumi',cards=[
 '**Tutti consumatori:** ogni individuo acquista beni e servizi per soddisfare i propri bisogni personali.',
 '**Il contesto storico:** la società dei consumi si afferma nella seconda metà del Novecento nei paesi occidentali.'],
 k=['Consumatori','Bisogni','Novecento']),
'S4b':dict(t='La nascita della società dei consumi',cards=[
 '**I fattori del boom:** crescita economica, incremento democratico, urbanizzazione e aumento della produttività industriale.',
 '**Dalle necessità al superfluo:** le campagne pubblicitarie mirate spingono le persone verso l’acquisto di beni non strettamente necessari.'],
 k=['Boom economico','Urbanizzazione','Superfluo']),
'S5a':dict(t='Il ruolo persuasivo della pubblicità',cards=[
 '**Le origini (anni Trenta):** la pubblicità decolla negli Stati Uniti come risposta alla grande crisi economica del 1929 per stimolare la domanda.',
 '**La tecnica dello spot:** brevi messaggi di pochi secondi inseriti per interrompere i programmi televisivi.'],
 k=['Anni Trenta','Crisi del 1929','Spot']),
'S5b':dict(t='Il ruolo persuasivo della pubblicità',cards=[
 '**Il modello europeo:** la televisione pubblica gestita dallo Stato senza interferenze private (es. Rai dal 1954).',
 '**Il fenomeno “Carosello”:** spazio specifico della televisione italiana che univa lo spettacolo all’informazione commerciale.'],
 k=['Televisione pubblica','Rai','Carosello']),
'S6a':dict(t='Strategie e impatto dei consumi',cards=[
 '**Meccanismi di persuasione:** la pubblicità crea falsi bisogni associando il prodotto a valori sociali come il successo o la bellezza.',
 '**Dai consumi ai rifiuti:** ogni prodotto genera scarti e imballaggi che mettono a rischio la sostenibilità del pianeta.'],
 k=['Persuasione','Falsi bisogni','Rifiuti']),
'S6b':dict(t='Strategie e impatto dei consumi',cards=[
 '**Il ruolo dei consumatori:** le scelte d’acquisto possono essere passive (guidate dalla pubblicità) o attive e responsabili.',
 '**Profilazione dei dati:** le moderne normative regolano l’analisi dei comportamenti degli utenti per evitare abusi di marketing.'],
 k=['Consumatori','Profilazione dei dati']),
'S7a':dict(t='Consumismo, sostenibilità ed economia circolare',cards=[
 '**Il problema del modello classico:** basato sullo sfruttamento indiscriminato delle risorse e sulla produzione di rifiuti tossici.',
 '**Sviluppo sostenibile:** modello che mira a soddisfare i bisogni attuali senza compromettere le generazioni future.'],
 k=['Modello classico','Sviluppo sostenibile']),
'S7b':dict(t='Consumismo, sostenibilità ed economia circolare',cards=[
 '**L’economia circolare:** sistema economico progettato per ridurre gli sprechi reinserendo gli scarti nei cicli produttivi.',
 '**Le quattro “R”:** pilastri fondamentali per i comportamenti virtuosi quotidiani:\n• riduzione   • riutilizzo   • riciclo   • recupero'],
 k=['Economia circolare','Quattro R']),
}
for v in S.values(): v['cards']=[{'t':c} for c in v['cards']]
S['S5b']['cards'][0]['nota']='Rai = Radiotelevisione italiana'
