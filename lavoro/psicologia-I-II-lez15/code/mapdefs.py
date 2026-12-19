from maps import *
def N(id,t,c,cx,top,w,up=False): return MN(id,t,c,cx,top,w,upper=up)
def build():
    maps={}
    # ---- 1 Fare ricerca: fasi e caratteristiche
    n=[N('r','la ricerca','c',960,170,460,True),
       N('a','l\'analisi di un problema','k',360,350,520),N('b','la formulazione di un\'ipotesi','k',960,350,520),N('c','procedure rigorose e ripetibili','k',1560,350,520),
       N('a2','la necessità di trovare una soluzione o una spiegazione','m',360,640,540),N('b2','la supposizione su un fenomeno o sul rapporto tra più fenomeni','m',960,640,540),N('c2','a risultati oggettivi e controllabili','l',1560,640,540)]
    e=[('r','a','prende avvio da'),('r','b','prevede'),('r','c','si avvale di'),('a','a2','che comporta'),('b','b2','che è'),('c','c2','che portano')]
    st=[(['r'],[],'Fare ricerca'),(['a'],[0],'La ricerca prende avvio'),(['a2'],[3],'che comporta'),(['b'],[1],'La ricerca prevede'),(['b2'],[4],'che è la supposizione'),(['c'],[2],'La ricerca si avvale'),(['c2'],[5],'che portano a risultati')]
    maps['M1']=(Mappa('Fare ricerca: fasi e caratteristiche',n,e,1),st,'A1_MAPPA')
    # ---- 6 metodologia
    n=[N('r','la metodologia della ricerca','c',960,170,760,True),N('a','le procedure per giungere a conclusioni scientifiche','k',960,350,900),
       N('b','nascono da un problema concreto o teorico','m',480,640,700),N('c','sono guidate da un\'ipotesi, che deve essere verificata','m',1440,640,700)]
    e=[('r','a','studia'),('a','b','le quali'),('a','c','le quali','bar',960)]
    st=[(['r'],[],'Che cos\'è la metodologia'),(['a'],[0],'La metodologia della ricerca studia'),(['b'],[1],'le quali nascono'),(['c'],[2],'e sono guidate')]
    maps['M6']=(Mappa('Che cos\'è la metodologia della ricerca?',n,e,1),st,'A1_MAPPA2')
    # ---- 2 osservazione
    n=[N('r','l\'osservazione','c',960,170,520,True),N('a','non partecipante','k',520,370,520),N('b','partecipante','k',1400,370,520),
       N('a2','l\'osservatore si mescola ai soggetti osservati','m',520,640,620),N('b2','l\'osservatore non si mescola ai soggetti osservati','m',1400,640,620)]
    e=[('r','a','può essere','bar',960),('r','b','può essere'),('a','a2','cioè'),('b','b2','cioè')]
    st=[(['r'],[],'L\'inizio di una ricerca'),(['a'],[0],'L\'osservazione può essere non'),(['a2'],[2],'cioè l\'osservatore si mescola'),(['b'],[1],'Può essere partecipante'),(['b2'],[3],'cioè l\'osservatore non si mescola')]
    maps['M2']=(Mappa('L\'inizio di una ricerca: l\'osservazione',n,e,1),st,'A2_MAPPA')
    # ---- 3 inchiesta
    n=[N('r','l\'inchiesta','c',960,160,440,True),N('i','informazioni sui comportamenti o sulle opinioni personali','k',960,310,900),
       N('q','questionari','k',270,520,440),N('v','interviste','k',730,520,440),N('p','una popolazione','k',1190,520,440),N('s','un campione','k',1650,520,440),
       N('q2','domande scritte, aperte o chiuse','m',270,700,440),N('v2','domande poste oralmente','m',730,700,440),N('p2','un insieme di individui accomunati da una certa caratteristica','m',1190,700,440),N('s2','una porzione rappresentativa della popolazione','m',1650,700,440)]
    e=[('r','i','raccoglie'),('i','q','attraverso','bar',500),('i','v','attraverso'),('i','p','in relazione a','bar',1420),('i','s','in relazione a'),
       ('q','q2','che prevedono'),('v','v2','che prevedono'),('p','p2','che è'),('s','s2','che è')]
    st=[(['r'],[],'La tecnica dell\'inchiesta'),(['i'],[0],'raccoglie informazioni'),(['q','v'],[1,2],'attraverso questionari'),(['q2'],[5],'I questionari prevedono'),(['v2'],[6],'Le interviste'),(['p','s'],[3,4],'L\'inchiesta è in relazione'),(['p2'],[7],'che è un insieme'),(['s2'],[8],'e a un campione')]
    maps['M3']=(Mappa('La tecnica dell\'inchiesta',n,e,1),st,'A3_MAPPA')
    # ---- 4 tecniche indirette
    n=[N('t','i test','c',560,170,420,True),N('q','i questionari autodescrittivi','c',1400,170,620,True),
       N('a','rilevare determinati aspetti del soggetto','k',300,430,500),N('m','procedure indirette di raccolta dei dati','k',960,430,500),N('b','misurare gli atteggiamenti del soggetto','k',1620,430,500),
       N('x','elementi indiziari','m',960,700,500)]
    e=[('t','a','hanno lo scopo di'),('t','m','sono','bar',760),('q','m','sono'),('q','b','hanno lo scopo di'),('m','x','che utilizzano')]
    st=[(['t','q'],[],'Le tecniche indirette'),(['a'],[0],'I test hanno lo scopo'),(['b'],[3],'I questionari autodescrittivi'),(['m'],[1,2],'Sono procedure indirette'),(['x'],[4],'che utilizzano')]
    maps['M4']=(Mappa('Le tecniche indirette di raccolta dei dati',n,e,1),st,'A4_MAPPA')
    # ---- 5 esperimento e fasi
    n=[N('r','l\'esperimento','c',960,160,520,True),
       N('a','quando un\'ipotesi riguarda il rapporto tra due fattori che si presentano associati','k',260,330,470),N('b','l\'intervento del ricercatore','k',720,330,430),N('c','il confronto dei risultati','k',1170,330,420),N('d','l\'utilizzo di precise tecniche','k',1640,330,480),
       N('b1','nel manipolare uno dei fattori su un gruppo di soggetti','m',420,690,330),N('b2','nel verificare eventuali variazioni sull\'altro fattore','m',790,690,330),N('c2','un gruppo di controllo','m',1170,690,360),N('d2','dare validità alla procedura','m',1640,690,400)]
    e=[('r','a','è utilizzato','bar',610),('r','b','prevede'),('r','c','prevede'),('r','d','prevede'),('b','b1','che consiste','bar',720),('b','b2','che consiste'),('c','c2','attraverso'),('d','d2','allo scopo di')]
    st=[(['r'],[],'L\'esperimento e le sue fasi'),(['a'],[0],'è utilizzato quando'),(['b'],[1],'Prevede l\'intervento'),(['b1','b2'],[4,5],'che consiste nel manipolare'),(['c'],[2],'Prevede il confronto'),(['c2'],[6],'attraverso un gruppo'),(['d'],[3],'Prevede l\'utilizzo'),(['d2'],[7],'allo scopo di')]
    maps['M5']=(Mappa('L\'esperimento e le sue fasi',n,e,1),st,'A5_MAPPA')
    # ---- 8 che cos'è l'esperimento
    n=[N('r','l\'esperimento','c',960,170,520,True),N('a','un gruppo sperimentale','k',520,370,560),N('b','un gruppo di controllo','k',1440,370,560),
       N('a1','una variabile indipendente (manipolata)','m',300,640,520),N('a2','una variabile indipendente (non manipolata)','m',820,640,520),N('b1','non viene manipolato nulla','m',1440,640,520)]
    e=[('r','a','coinvolge','bar',960),('r','b','coinvolge'),('a','a1','che si confronta con','bar',560),('a','a2','che si confronta con'),('b','b1','nel quale')]
    st=[(['r'],[],'Che cos\'è l\'esperimento'),(['a'],[0],'L\'esperimento coinvolge un gruppo sperimentale'),(['a1','a2'],[2,3],'che si confronta con'),(['b'],[1],'Coinvolge un gruppo di controllo'),(['b1'],[4],'nel quale non')]
    maps['M8']=(Mappa('Che cos\'è l\'esperimento?',n,e,1),st,'A5_MAPPA2')
    # ---- 7 tecniche dirette e indirette
    n=[N('r','le tecniche di raccolta dei dati','c',960,160,820,True),N('d','dirette','k',480,300,260),N('i','indirette','k',1440,300,260),
       N('o','l\'osservazione','k',270,440,440),N('c','l\'inchiesta','k',730,440,440),N('t','il test','k',1190,440,440),N('q','il questionario autodescrittivo','k',1650,440,440),
       N('o2','• usa la vista o supporti;\n• avviene in ambiente naturale o artificiale;\n• è partecipante o non partecipante','m',270,640,440),
       N('c2','• interpella una popolazione o un campione;\n• sfrutta il questionario scritto o l\'intervista','m',730,640,440),
       N('t2','pone il soggetto di fronte a una situazione-stimolo','m',1190,640,440),N('q2','invita il soggetto a confrontarsi con specifiche affermazioni','m',1650,640,440)]
    e=[('r','d','possono essere','bar',960),('r','i','possono essere'),('d','o','come','bar',500),('d','c','come'),('i','t','come','bar',1420),('i','q','come'),
       ('o','o2','la quale'),('c','c2','la quale'),('t','t2','il quale'),('q','q2','il quale')]
    st=[(['r'],[],'Quali sono le tecniche'),(['d','i'],[0,1],'possono essere dirette'),(['o','c'],[2,3],'Dirette: l\'osservazione'),(['t','q'],[4,5],'Indirette: il test'),(['o2'],[6],'L\'osservazione usa'),(['c2'],[7],'L\'inchiesta interpella'),(['t2'],[8],'Il test pone'),(['q2'],[9],'Il questionario autodescrittivo invita')]
    maps['M7']=(Mappa('Quali sono le tecniche dirette e indirette di raccolta dei dati?',n,e,1),st,'A6_MAPPA_FINALE')
    return maps
if __name__=='__main__':
    ms=build()
    for k,(m,st,v) in ms.items():
        print(k,m.check()); m.full().convert('RGB').save(f'/tmp/claude-0/s/068743447086/scratchpad/w/t_{k}.png')
