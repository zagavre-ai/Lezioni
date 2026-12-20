# contenuto delle slide del prof (PDF, refusi corretti) + eventi: (t_approssimato, regex_parola_iniziale, slide, card)
# Ogni card = (etichetta, testo)   (etichetta in grassetto)
S = {}
def s(id, topic, title, cards, kw): S[id] = dict(topic=topic, title=title, cards=cards, kw=kw)
s('S1',1,"Introduzione all'esperienza religiosa",[
 ("I concetti guida:","risponde ai bisogni profondi delle persone e si caratterizza in modo diverso a seconda del rapporto con la fede."),
 ("Criterio di studio:","classificazione in base all'origine geografica delle grandi religioni mondiali.")],
 ["bisogni profondi","rapporto con la fede","origine geografica"])
s('S2',1,"Aree geografiche considerate",[
 ("Medio Oriente:","ebraismo, cristianesimo, islam."),
 ("India, Cina e Giappone:","induismo, buddismo, taoismo, confucianesimo, shintoismo."),
 ("Religioni tradizionali:","Africa, Oceania e Asia.")],
 ["Medio Oriente","India, Cina e Giappone","Africa, Oceania e Asia"])
s('S3',1,"Atteggiamenti nei confronti della fede",[
 ("Un'esperienza antichissima:","documentata fin dai primordi dell'umanità, mantiene un'immutata capacità di rispondere ai bisogni umani anche nel mondo secolarizzato."),
 ("Il ruolo della tradizione:","conserva la parola sacra come garanzia di verità, pur affrontando mutamenti storici e complessi rapporti con la dimensione secolare.")],
 ["primordi dell'umanità","mondo secolarizzato","tradizione","parola sacra"])
s('S4',1,"Distinzioni lessicali fondamentali",[
 ("Credente e non credente:","chi professa una fede e chi non aderisce ad alcuna religione."),
 ("Miscredente:","termine rafforzativo per descrivere chi è privo di fede e mostra atteggiamenti irrispettosi o critici."),
 ("Ateo e agnostico:","il primo nega l'esistenza di Dio, il secondo si astiene dal prendere posizione sul tema.")],
 ["credente","miscredente","ateo","agnostico"])
s('S5',2,"L'ebraismo e le sue radici",[
 ("Caratteristiche principali:","è la religione e la civiltà degli ebrei, radicata nel Medio Oriente e basata sulla fede in un solo Dio."),
 ("Il patto storico:","si fonda sull'alleanza originaria tra Dio e il popolo eletto tramite figure chiave come Abramo e Mosè.")],
 ["un solo Dio","alleanza","Abramo","Mosè"])
s('S6',2,"I testi sacri della Bibbia e della tradizione",[
 ("La Torah (o Pentateuco):","contiene i primi cinque libri attribuiti a Mosè."),
 ("I Nevi'im e i Ketuvim:","raccolte dei Profeti e degli Scritti."),
 ("Il Talmud e la Mishnah:","raccolte di interpretazioni, discussioni e norme giuridiche.")],
 ["Torah","Pentateuco","Talmud","Mishnah"])
s('S7',2,"Storia, riti e festività ebraiche",[
 ("La storia del popolo:","segnata dalla diaspora dopo la distruzione del tempio di Gerusalemme, dalle persecuzioni medievali e dalla reclusione nei ghetti."),
 ("Riti di passaggio:","la circoncisione per i neonati maschi e il Bar-Mitzvah per l'ingresso dei giovani nella comunità religiosa.")],
 ["diaspora","ghetti","circoncisione","Bar-Mitzvah"])
s('S8',2,"Istituzioni e feste principali",[
 ("Il sabato (Shabbat):","giorno dedicato al riposo, alla famiglia e alla preghiera."),
 ("Capodanno (Rosh ha-Shanah) e Giorno dell'espiazione (Yom Kippur):","momenti di riflessione e digiuno."),
 ("La Pasqua (Pesach):","celebra la liberazione dalla schiavitù in Egitto.")],
 ["Shabbat","Rosh ha-Shanah","Yom Kippur","Pesach"])
s('S9',3,"Il cristianesimo: origini e dottrina",[
 ("Nascita e diffusione:","nasce in Palestina dall'ebraismo e si sviluppa intorno alla figura e al messaggio di Gesù di Nazareth."),
 ("Il messaggio di salvezza:","incentrato sull'amore verso Dio e verso il prossimo, inclusi i nemici e i più deboli.")],
 ["Palestina","Gesù di Nazareth","amore"])
s('S10',3,"La dottrina cristiana",[
 ("I testi sacri:","i quattro Vangeli canonici (Matteo, Marco, Luca, Giovanni) e gli altri scritti del Nuovo Testamento."),
 ("I fondamenti dottrinali:","l'incarnazione di Dio in Gesù, la dottrina della Trinità (Padre, Figlio e Spirito Santo) e la risurrezione dei morti.")],
 ["Vangeli","Nuovo Testamento","incarnazione","Trinità"])
s('S11',3,"Le confessioni cristiane: la Chiesa cattolica",[
 ("La Chiesa cattolica:","guidata dal papa, riconosce l'autorità dei sette sacramenti (tra cui battesimo, eucaristia, matrimonio) e attribuisce grande importanza al culto della Vergine e dei santi.")],
 ["papa","sette sacramenti","Vergine e santi"])
s('S12',3,"Le confessioni cristiane: ortodossi e protestanti",[
 ("Le Chiese ortodosse:","nate dallo scisma d'Oriente, sono Chiese nazionali «autocefale» prive di un'autorità centrale unica e caratterizzate dal culto delle icone."),
 ("Le Chiese protestanti:","nate dalla Riforma del XVI secolo (Lutero, Calvino), rifiutano l'autorità del papa e il sacerdozio ministeriale, riducono i sacramenti e si basano sul principio del libero esame delle Scritture.")],
 ["scisma d'Oriente","icone","Riforma","libero esame"])
s('S13',4,"L'islam e la dottrina musulmana",[
 ("Origini e diffusione:","fondato nella penisola arabica dal profeta Maometto nel VII secolo d.C., è la seconda religione al mondo per numero di aderenti."),
 ("Il Corano:","testo sacro ritenuto parola infallibile di Dio, rivelata a Maometto tramite l'angelo Gabriele.")],
 ["Maometto","VII secolo d.C.","Corano"])
s('S14',4,"I cinque pilastri dell'islam (1)",[
 ("La testimonianza di fede (shahada):","la professione di fede in un solo Dio e nel suo profeta."),
 ("La preghiera rituale (salat):","da compiere cinque volte al giorno verso la Mecca."),
 ("L'elemosina (zakat):","obbligo di assistenza ai poveri.")],
 ["shahada","salat","zakat"])
s('S15',4,"I cinque pilastri dell'islam (2)",[
 ("Il digiuno (sawm):","da osservare nel mese di Ramadan."),
 ("Il pellegrinaggio (hajj):","viaggio alla Mecca da compiere almeno una volta nella vita.")],
 ["sawm","Ramadan","hajj","Mecca"])
s('S16',5,"L'induismo",[
 ("Caratteristiche generali:","antico insieme di credenze e correnti originario del subcontinente indiano, privo di un fondatore unico o di una struttura dogmatica rigida."),
 ("I testi sacri:","i Veda rappresentano i testi più antichi, seguiti da poemi e testi filosofici come le Upanishad.")],
 ["subcontinente indiano","Veda","Upanishad"])
s('S17',5,"I concetti chiave dell'induismo",[
 ("Il ciclo delle rinascite (samsara):","la reincarnazione delle anime regolata dalla legge del karma."),
 ("La liberazione (moksha):","il fine ultimo dell'uomo, inteso come liberazione dal ciclo delle rinascite."),
 ("La stratificazione sociale:","tradizionale divisione della popolazione in caste, formalmente abolita dalla Costituzione indiana ma ancora influente.")],
 ["samsara","karma","moksha","caste"])
s('S18',5,"Il buddismo",[
 ("Origini:","nasce in India nel VI-V secolo a.C. dall'insegnamento di Siddhartha Gautama, detto il Buddha («l'Illuminato»).")],
 ["India","Siddhartha Gautama","Buddha"])
s('S19',5,"Le quattro nobili verità",[
 ("Prima verità:","la vita è sofferenza."),
 ("Seconda verità:","l'origine della sofferenza è il desiderio."),
 ("Terza verità:","la cessazione del desiderio porta alla cessazione del dolore.")],
 ["sofferenza","desiderio","cessazione del dolore"])
s('S20',5,"La via della liberazione e le correnti del buddismo",[
 ("Quarta verità:","la via per la liberazione è il «nobile ottuplice sentiero» (comprendente retta visione, retta intenzione, retta parola, retto comportamento, ecc.)."),
 ("Correnti principali:","il buddismo Theravada (più legato alla tradizione monastica) e il buddismo Mahayana (aperto alla salvezza di tutti i fedeli).")],
 ["ottuplice sentiero","Theravada","Mahayana"])
s('S21',6,"Il taoismo",[
 ("Il taoismo:","fondato da Lao-Tzu, si basa sul concetto di Tao (principio universale) e sull'equilibrio delle forze cosmiche complementari (Yin e Yang).")],
 ["Lao-Tzu","Tao","Yin e Yang"])
s('S22',6,"Confucianesimo e shintoismo",[
 ("Il confucianesimo:","basato sull'insegnamento di Confucio, promuove il rispetto della tradizione, delle virtù morali, della gerarchia sociale e della venerazione degli antenati."),
 ("Lo shintoismo giapponese:","religione autoctona incentrata sul culto dei Kami (spiriti ed entità naturali) e su complessi riti di purificazione legati alla natura.")],
 ["Confucio","antenati","Kami","purificazione"])
s('S23',7,"Le religioni tradizionali",[
 ("Caratteristiche antropologiche:","diffuse in Africa, Oceania e Asia, includono sistemi religiosi tradizionali animisti e sincretici incentrati sul culto degli antenati e degli spiriti della natura."),
 ("La concezione della morte:","considerata un evento quasi sempre innaturale provocato da forze divine o stregoneria, richiede che gli antenati siano onorati con offerte e preghiere.")],
 ["animisti","sincretici","antenati","morte"])
s('S24',7,"I culti del cargo (Melanesia)",[
 ("Il mito centrale:","l'attesa del miracoloso arrivo di navi o aerei occidentali carichi di beni guidati dagli antenati o da un messia liberatore."),
 ("Il significato antropologico:","forma di resistenza alla colonizzazione, di attaccamento alle tradizioni e di ricerca di una nuova identità culturale.")],
 ["cargo","Melanesia","resistenza alla colonizzazione"])
# eventi: argomento -> [(t_sorgente, slide, card)]  (la card si accende quando il prof comincia la frase)
EV = {
1:[(42,'S3',0),(113,'S3',1),(136,'S4',0),(147,'S4',1),(157,'S4',2),(232,'S1',0),(253,'S1',1),(260,'S2',0),(270,'S2',0),(276,'S2',1),(284,'S2',2),
   (300,'S3',0),(336,'S3',1),(349,'S4',0),(358,'S4',1),(366,'S4',2)],
2:[(377,'S5',0),(421,'S5',1),(438,'S6',0),(450.2,'S6',1),(453.2,'S6',2),(458.7,'S7',0),(494,'S8',0),(502.4,'S8',1),(506.9,'S8',2),(514.7,'S7',1),
   (542,'S5',0),(565,'S6',0),(571,'S6',1),(574,'S6',2),(580,'S5',1),(590,'S7',0),(600.4,'S8',0),(608.3,'S8',1),(615.6,'S8',2),(621.4,'S7',1)],
3:[(631,'S9',0),(669,'S9',1),(679,'S10',0),(740,'S10',1),(777,'S11',0),(820,'S12',0),(842,'S12',1),
   (906,'S9',0),(913,'S9',1),(920,'S10',0),(927,'S10',1),(936,'S11',0),(944,'S12',0),(960,'S12',1)],
4:[(976.4,'S13',0),(993,'S13',1),(1015.4,'S14',0),(1017.6,'S14',1),(1020.5,'S14',2),(1026.9,'S15',0),(1031.8,'S15',1),
   (1129,'S13',0),(1140,'S13',1),(1148,'S14',0),(1156.6,'S14',1),(1161.2,'S14',2),(1163.3,'S15',0),(1167.1,'S15',1)],
5:[(1172,'S16',0),(1182,'S16',1),(1196,'S17',0),(1215,'S17',1),(1231,'S17',2),
   (1254,'S16',0),(1267,'S16',1),(1273,'S17',0),(1280,'S17',1),(1286,'S17',2),
   (1295,'S18',0),(1337,'S19',0),(1339,'S19',1),(1347,'S19',2),(1351,'S20',0),(1409,'S20',1),
   (1435,'S18',0),(1443.9,'S19',0),(1445.9,'S19',1),(1448.1,'S19',2),(1451.2,'S20',0),(1457.7,'S20',1)],
6:[(1468,'S21',0),(1527,'S22',0),(1592,'S22',1),(1652,'S21',0),(1663,'S22',0),(1674,'S22',1)],
7:[(1686.8,'S23',0),(1767,'S23',1),(1804,'S24',0),(1862,'S24',1),(1884,'S23',0),(1900,'S23',1),(1915,'S24',0),(1928,'S24',1)],
}
# pezzi del prof: argomento -> (indice_primo_segmento, indice_ultimo_segmento) in trascrizione
