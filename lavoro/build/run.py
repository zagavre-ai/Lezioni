import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
from scn import *
AP={
'AP_T1A':("Una scienza recente",[dict(big='XIX secolo',h='Origini moderne',t="L'antropologia si sviluppa nell'Ottocento; radici più antiche nella filosofia."),dict(big='1848',h='Londra',t="Nasce il Royal Anthropological Institute, prima istituzione pubblica di studi antropologici."),dict(big='1855',h='Parigi',t="In Francia viene istituita la prima cattedra di antropologia."),dict(big='Anni 1850',h='Stati Uniti',t="Henry Lewis Morgan pubblica i primi studi sui nativi americani.")],
  ["Una scienza recente","L'istituzione formale","Nel milleottocentocinquantacinque","Negli anni cinquanta"],["Paesi guida: Gran Bretagna","Francia","Stati Uniti"]),
'AP_T1B':("Uno sguardo specifico",[dict(h='Biologia',t='Analizza il funzionamento del corpo.'),dict(h='Psicologia',t='Analizza il comportamento individuale.'),dict(h='Sociologia',t='Analizza il comportamento sociale della società in generale.'),dict(h='Antropologia',t="Studia l'uomo come elaboratore di cultura.")],
  ["La biologia analizza","La psicologia analizza","La sociologia analizza","L'antropologia adotta"],["regole matrimoniali","giuridiche","economiche","morali","religiose"]),
'AP_T2':("Due grandi aree",[dict(h='Antropologia fisica',t="Studia l'uomo come essere biologico: evoluzione, adattamento all'ambiente, varianti ereditarie."),dict(h='Antropologia culturale',t="Chiamata etnologia in Francia e antropologia sociale in Gran Bretagna: studia la produzione di cultura."),dict(h='Specializzazioni',t="Parentela, religione, politica, economia, linguistica, paleoantropologia."),dict(h='Nuovi indirizzi',t="Urbana, ambientale, medica (anche le pandemie globali) e visiva.")],
  ["L'antropologia fisica studia","L'antropologia culturale, chiamata","Si ramifica in specializzazioni","Oggi si aprono nuovi indirizzi"],None),
'AP_T3':("Che cos'è la cultura",[dict(big='1871',h='Tylor',t="Prima definizione scientifica ed estesa di cultura: conoscenze, credenze, arte, morale, diritto, costume."),dict(h='Nessun popolo senza cultura',t="Anche i popoli cosiddetti primitivi hanno sistemi complessi di regole e visioni del mondo."),dict(h='Tre direzioni',t="Si trasmette dai genitori ai figli, tra coetanei, dai giovani agli adulti."),dict(h='Il caso di Victor',t="Mostra il bisogno di cultura e di socializzazione.")],
  ["Nel milleottocentosettantuno","Non esistono popoli","La cultura non è innata","Il caso di Victor"],None),
'AP_T4':("Sul campo",[dict(h='Disciplina di confine',t="Si fonda sull'esperienza diretta e sull'osservazione (Marco Aime)."),dict(h='Nessun manuale',t="I legami sociali si basano su fiducia e sensibilità reciproca: sono soggettivi, variabili, imprevedibili."),dict(h='Posizionamento',t="Come il ricercatore vede il mondo e come lo percepisce la comunità ospitante."),dict(h='Genere, età, nazionalità',t="Influenzano l'accesso alle informazioni e il dialogo interculturale.")],
  ["Come evidenzia","La ricerca sul campo non può","Il ricercatore deve essere","Genere, età e nazionalità"],None),
}
def scene_apx(name,key,k):
    title,tiles,cues,chips=AP[key]
    return scene_ap(name,key,SEC(k),title,tiles,cues,chips)
def build(upto=None):
    sc=[]
    sc.append(scene_sigla('00_sigla'))
    sc.append(scene_cover_kore('01_cover'))
    sc.append(scene_intro_prof('02_intro'))
    sc.append(scene_argomenti('03_argomenti'))
    sc.append(scene_title('04_T1',1))
    sc.append(scene_prof('05_D1','D1'))
    sc.append(scene_apx('06_AP1A','AP_T1A',1))
    sc.append(scene_prof('07_D2','D2'))
    sc.append(scene_apx('08_AP1B','AP_T1B',1))
    sc.append(scene_map('09_MAP1','MAP_T1','MAP_T1'))
    sc.append(scene_pillola('10_PIL1','PIL_T1',1))
    sc.append(scene_quiz('Q1',1,'QUIZ 1',('Quiz · '+TOPICS[0],'5 domande · per continuare serve almeno l\'80%')))
    sc.append(scene_title('11_T2',2))
    sc.append(scene_prof('12_D3','D3'))
    sc.append(scene_apx('13_AP2','AP_T2',2))
    sc.append(scene_map('14_MAP2','MAP_T2','MAP_T2'))
    sc.append(scene_pillola('15_PIL2','PIL_T2',2))
    sc.append(scene_quiz('Q2',2,'QUIZ 2',('Quiz · '+TOPICS[1],'5 domande · per continuare serve almeno l\'80%')))
    sc.append(scene_title('16_T3',3))
    sc.append(scene_prof('17_D4','D4'))
    sc.append(scene_apx('18_AP3','AP_T3',3))
    sc.append(scene_map('19_MAP3','MAP_T3','MAP_T3'))
    sc.append(scene_pillola('20_PIL3','PIL_T3',3))
    sc.append(scene_quiz('Q3',3,'QUIZ 3',('Quiz · '+TOPICS[2],'5 domande · per continuare serve almeno l\'80%')))
    sc.append(scene_title('21_T4',4))
    sc.append(scene_prof('22_D5','D5'))
    sc.append(scene_apx('23_AP4','AP_T4',4))
    sc.append(scene_map('24_MAP4','MAP_T4','MAP_T4'))
    sc.append(scene_pillola('25_PIL4','PIL_T4',4))
    sc.append(scene_quiz('Q4',4,'QUIZ 4',('Quiz · '+TOPICS[3],'5 domande · per continuare serve almeno l\'80%')))
    sc.append(scene_glossario('26_GLOS'))
    sc.append(scene_ripasso('27_RIP'))
    sc.append(scene_verifica('28_VER'))
    sc.append(scene_finale('29_FIN'))
    return sc
if __name__=='__main__':
    sc=build()
    json.dump(sc,open(B+'/scenes.json','w'),indent=1)
    print(sum(s['dur'] for s in sc)/60,'min')
