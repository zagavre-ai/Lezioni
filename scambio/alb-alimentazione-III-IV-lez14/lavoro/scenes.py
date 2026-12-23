# -*- coding: utf-8 -*-
import os, sys, json, subprocess
from engine import *
MAT = "Scienza e cultura dell'alimentazione"
FOOT = lambda n: f"{MAT.upper()} · Pagina {n}"
LEAD = 0.8
IMGD = '/work/lez/img'
ARG = ["Il Testo Unico sulla sicurezza sul lavoro", "Le figure della sicurezza e i documenti obbligatori", "La segnaletica di sicurezza", "L'HACCP e l'albero delle decisioni", "L'etichettatura alimentare"]
ICO = {
 'div': '<svg width="110" height="110" viewBox="0 0 90 90"><circle cx="45" cy="45" r="38" fill="#fff" stroke="#D32F2F" stroke-width="9"/><line x1="19" y1="71" x2="71" y2="19" stroke="#D32F2F" stroke-width="9"/><circle cx="45" cy="45" r="13" fill="#111"/></svg>',
 'inc': '<svg width="110" height="110" viewBox="0 0 90 90"><rect x="6" y="6" width="78" height="78" rx="6" fill="#D32F2F"/><path d="M45 20c10 14 16 20 8 32-3 5-13 5-16-1-3-6 2-10 4-15 2 4 4 5 5 3 1-6-3-11-1-19z" fill="#fff"/></svg>',
 'avv': '<svg width="110" height="110" viewBox="0 0 90 90"><path d="M45 8 L84 78 H6 Z" fill="#FFD600" stroke="#111" stroke-width="6" stroke-linejoin="round"/><rect x="41" y="30" width="8" height="26" fill="#111"/><circle cx="45" cy="66" r="5" fill="#111"/></svg>',
 'pre': '<svg width="110" height="110" viewBox="0 0 90 90"><circle cx="45" cy="45" r="39" fill="#1565C0"/><circle cx="45" cy="33" r="9" fill="#fff"/><path d="M27 66c0-12 8-20 18-20s18 8 18 20z" fill="#fff"/></svg>',
 'sal': '<svg width="110" height="110" viewBox="0 0 90 90"><rect x="6" y="6" width="78" height="78" rx="6" fill="#2E7D32"/><path d="M26 46l14 14 26-30" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
def row(cards, y=380, h=480, x0=60, x1=1860, gap=30):
    n = len(cards); w = (x1 - x0 - gap * (n - 1)) / n; out = []
    for i, c in enumerate(cards):
        c = dict(c); c.update(x=int(x0 + i * (w + gap)), y=y, w=int(w), h=h); out.append(c)
    return out
def beat(titolo, s0, cards=None, s1=None, img=None):
    b = dict(titolo=titolo, s0=s0, cards=cards or []);
    if s1 is not None: b['s1'] = s1
    if img: b['img'] = img
    return b
C = lambda h3, p, col='pag', at=None, **k: dict(h3=h3, p=p, col=col, at=at, **k)
S = {}   # nome scena -> dict(kind scena, voce, data, ...)

# ---------- approfondimenti (voce Kore) ----------
S['A1'] = dict(voce='A1_APPROF', pag=8, label='APPROFONDIMENTO · PERICOLO E RISCHIO', beats=[
 beat("Pericolo e rischio non sono sinonimi!", 0, row([C("Pericolo", "Proprietà intrinseca di un fattore che ha il potenziale di causare danni.", 'pes', 1), C("Rischio", "Probabilità che si raggiunga quel livello potenziale di danno, nelle condizioni di impiego o di esposizione.", 'cel', 2)], y=360, h=520), s1=2),
 beat("Due tipi di rischio", 3, row([C("Infortunistici", "Legati alla sicurezza del lavoratore.", 'men', 3), C("Igienico-ambientali", "Legati alla salute del lavoratore.", 'lil', 3)], y=360, h=420)),
 beat("Due strategie del Testo Unico", 4, row([C("Prevenzione", "Disposizioni per evitare o ridurre i rischi professionali.", 'men', 5), C("Protezione", "Misure per limitare le conseguenze dannose di un evento già manifestatosi.", 'pag', 6)], y=360, h=460), s1=6),
 beat("Ora torniamo dalla professoressa", 7)])
S['A2'] = dict(voce='A2_APPROF', pag=20, label='APPROFONDIMENTO · CHI SI OCCUPA DELLA SICUREZZA', beats=[
 beat("Chi si occupa della sicurezza in azienda?", 0),
 beat("Il Datore di Lavoro (DL)", 1, row([C("Datore di Lavoro (DL)", "Ha i principali obblighi relativi all'osservanza della sicurezza sul luogo di lavoro.", 'pes', 1)], y=360, h=330, x0=300, x1=1620)),
 beat("Lavora a stretto contatto con", 2, row([C("RSPP", "Responsabile del Servizio di Prevenzione e Protezione", 'pag', 2, fr=0.0), C("Preposti", "Chi sorveglia le attività lavorative", 'pag', 2, fr=0.3), C("ASPP", "Addetti del Servizio di Prevenzione e Protezione", 'pag', 2, fr=0.55), C("MC", "Medico Competente", 'pag', 2, fr=0.8)], y=380, h=420, gap=24)),
 beat("L'RLS: un ponte", 3, row([C("RLS", "Rappresentante dei Lavoratori per la Sicurezza: informa il datore di lavoro sulle problematiche riscontrate.", 'men', 3), C("Datore di Lavoro", "Stabilisce le regole per tutelare maggiormente i dipendenti.", 'pes', 4)], y=380, h=460), s1=4)])
S['A3'] = dict(voce='A3_APPROF', pag=28, label='APPROFONDIMENTO · COLORI E FORME', beats=[
 beat("Cinque colori, cinque forme!", 0, [], s1=1),
 beat("Segnaletica di sicurezza · UNI EN ISO 7010:2012", 2, row([
  C("Divieto", "Rosso · forma rotonda · pittogramma nero su fondo bianco", 'pag', 2, ico=ICO['div']),
  C("Antincendio", "Rosso · quadrata o rettangolare · pittogramma bianco su fondo rosso", 'pag', 3, ico=ICO['inc']),
  C("Avvertimento", "Giallo · triangolare · pittogramma nero su fondo giallo", 'pag', 4, ico=ICO['avv']),
  C("Prescrizione", "Azzurro · rotonda · pittogramma bianco su fondo azzurro", 'pag', 5, ico=ICO['pre']),
  C("Salvataggio", "Verde · quadrata o rettangolare · pittogramma bianco su fondo verde", 'pag', 6, ico=ICO['sal'])], y=330, h=600, gap=22), s1=6)])
S['A4'] = dict(voce='A4_APPROF', pag=36, label='APPROFONDIMENTO · LE TEMPERATURE', beats=[
 beat("Quanto deve essere caldo un piatto per essere sicuro?", 0, [], img=dict(src=IMGD + '/IMG_A4_TERMOMETRO.png', x=1000, y=330, w=800, h=640)),
 beat("Cottura", 1, row([C("Almeno 70 °C al cuore", "Per tutelare chi mangerà il nostro piatto, bisogna arrivare a 70 °C al cuore dell'alimento.", 'pes', 1), C("Perché?", "Solo così si preservano le caratteristiche organolettiche e la salute del consumatore.", 'men', 2)], y=360, h=460), s1=2),
 beat("Conservazione", 3, [C("Zona pericolosa: da 7 °C a 65 °C", "I batteri si moltiplicano molto velocemente: gli alimenti vanno conservati fuori da questo intervallo.", 'lil', 4, x=160, y=380, w=1600, h=420)], s1=4),
 beat("Ora torniamo dalla professoressa", 5)])
S['A4B'] = dict(voce='A4B_APPROF', pag=40, label="APPROFONDIMENTO · L'ALBERO DELLE DECISIONI", beats=[
 beat("Come si capisce se una fase di lavoro è un CCP?", 0, row([C("CCP", "Punto Critico di Controllo", 'pes', 0), C("Albero delle decisioni", "Lo strumento che aiuta a identificarlo.", 'pag', 1)], y=400, h=340), s1=1),
 beat("Le domande dell'albero", 2, row([C("Prima domanda", "È possibile predisporre misure di controllo per il pericolo considerato?", 'cel', 2), C("Seconda domanda", "Questa fase elimina il pericolo, o ne riduce l'entità a livelli accettabili?", 'cel', 3)], y=360, h=460), s1=3),
 beat("Il risultato", 4, row([C("Risposta sì → È UN CCP", "Si possono applicare subito le azioni correttive.", 'men', 4), C("Controllo non necessario → NON È UN CCP", "Il controllo in questa fase non è necessario per la salubrità del prodotto.", 'pag', 5)], y=360, h=460), s1=5),
 beat("E se l'alimento è alterato?", 6, [C("Non è più un rischio potenziale: è un pericolo", "Deve solo essere eliminato.", 'lil', 7, x=160, y=380, w=1600, h=360)], s1=7),
 beat("Ora torniamo dalla professoressa", 8)])
ALL = ["Arachidi e derivati","Frutta a guscio","Latte e derivati","Molluschi","Pesce","Sesamo","Soia","Crostacei","Glutine","Lupini","Senape","Sedano","Anidride solforosa e solfiti","Uova e derivati"]
chips = []
for i, a in enumerate(ALL):
    r, c = divmod(i, 7)
    chips.append(dict(h3=f"{i+1}", p=a, col='pag', at=2, fr=i / 14.0 * 0.9, x=60 + c * 258, y=360 + r * 300, w=240, h=270))
for c in chips: c['_small'] = 1
S['A5'] = dict(voce='A5_APPROF', pag=48, label='APPROFONDIMENTO · I QUATTORDICI ALLERGENI', beats=[
 beat("Quattordici allergeni da riconoscere!", 0, row([C("In grassetto", "<b>Latte</b>, <b>uova</b>, <b>soia</b>", 'pag', 1, fr=0.0), C("Con un fondo diverso", "<span style='background:#FFE600;padding:2px 8px'>Latte, uova, soia</span>", 'pag', 1, fr=0.35), C("Sottolineati", "<u>Latte, uova, soia</u>", 'pag', 1, fr=0.7)], y=420, h=330), s1=1),
 beat("I quattordici allergeni", 2, chips),
 beat("Anidride solforosa e solfiti", 3, [C("Dove si trovano?", "Di solito nei cibi sott'aceto, sott'olio, in salamoia, nei funghi secchi, nelle conserve e anche nei vini.", 'men', 3, x=160, y=380, w=1600, h=330)]),
 beat("Ora torniamo dalla professoressa", 4)])
for n, v in S.items():
    if n.startswith('A') and 'beats' in v:
        for b in v['beats']:
            for c in b['cards']:
                pass

# ---------- mappe ----------
LN = lambda d: dict(d=d)
def mp(nome, voce, pag, domanda, nodes, lines, nodeline, steps, nota=None, leg=('pes','pag','men'), lil=False):
    return dict(voce=voce, pag=pag, kind='map', domanda=domanda, nodes=nodes, lines=lines, nodeline=nodeline, steps=steps, nota=nota, leg=leg)
N = lambda t, col, x, y, w, h, html: dict(t=t, col=col, x=x, y=y, w=w, h=h, html=html)
B = lambda items: ''.join(f'<div>{i}</div>' for i in items)
M = {}
M['M1'] = mp('M1', 'MAP_1', 11, "Che cosa dice il decreto legislativo 81/2008 sulla sicurezza sul lavoro?", [
 N('ce','pes',480,330,780,200,"Sicurezza sul lavoro (D.Lgs. 81/2008): obiettivi, rischi e concetti base"),
 N('hd','pag',60,610,520,84,"Obiettivo"),
 N('dt','men',60,740,520,200,"<span>Tutela della salute, sicurezza e dignità della persona in ogni ambiente lavorativo.</span>"),
 N('hd','pag',690,610,540,84,"Gestione"),
 N('dt','men',640,740,640,200,B(["Prevenzione → evitare o ridurre i rischi","Protezione → limitare i danni (DPI, divise Ho.Re.Ca.)"])),
 N('hd','pag',1300,610,520,84,"Pericolo vs rischio"),
 N('dt','men',1290,740,540,200,B(["Pericolo → proprietà che può causare danno","Rischio → probabilità che il danno avvenga"])),
 N('hd','pag',1260,190,560,84,"Tipologie di rischio"),
 N('dt','men',1270,310,540,200,B(["Infortunistici → sicurezza fisica","Igienico-ambientali → salute generale"]))],
 ['M870 530 V570 H320 V610','M870 530 V610 H960 V610','M870 530 V570 H1560 V610','M320 694 V740','M960 694 V740','M1560 694 V740','M1100 330 V232 H1260','M1540 274 V310'],
 {1:[0],2:[3],3:[1],4:[4],5:[2],6:[5],7:[6],8:[7]},
 [dict(s=1,n=[0]),dict(s=2,n=[1,2]),dict(s=3,n=[3,4]),dict(s=4,n=[5,6]),dict(s=5,n=[7,8])],
 nota="D.Lgs. = decreto legislativo · DPI = dispositivi di protezione individuale · Ho.Re.Ca. = Hotellerie, Restaurant e Café/Catering")
M['M2'] = mp('M2', 'MAP_2', 21, "Chi si occupa della sicurezza e quali documenti servono?", [
 N('ce','pes',460,200,1000,130,"Organigramma della sicurezza e documentazione obbligatoria"),
 N('hd','pag',60,400,1020,84,"Figure di riferimento"),
 N('dt','men',60,520,1020,350,B(["Datore di Lavoro (DL) → responsabile principale","RSPP → organizza la prevenzione","RLS → rappresenta i lavoratori","Medico Competente (MC)","Preposti, ASPP, Addetti emergenze (primo soccorso / antincendio)"])),
 N('hd','pag',1120,400,740,84,"Documenti obbligatori"),
 N('dt','men',1120,520,740,350,B(["DVR → Documento di Valutazione dei Rischi","Piano di Emergenza ed Evacuazione","Manuali, registri, procedure interne"]))],
 ['M960 330 V365 H570 V400','M960 330 V365 H1490 V400','M570 484 V520','M1490 484 V520'],
 {1:[0],2:[2],3:[1],4:[3]},
 [dict(s=1,n=[0]),dict(s=2,n=[1,2]),dict(s=3,n=[3,4])],
 nota="DL = datore di lavoro · RSPP = responsabile del servizio di prevenzione e protezione · RLS = rappresentante dei lavoratori per la sicurezza · ASPP = addetti del servizio di prevenzione e protezione · DVR = documento di valutazione dei rischi")
M['M3'] = mp('M3', 'MAP_3', 29, "Quali colori e forme ha la segnaletica di sicurezza?", [
 N('ce','pes',460,200,1000,130,"Segnaletica di sicurezza (UNI EN ISO 7010:2012)"),
 N('hd','pag',660,420,600,84,"Colori e significati"),
 N('dt','men',360,540,1200,330,B(["Rosso (rotondo) → divieto","Rosso (quadrato) → antincendio","Giallo (triangolare) → avvertimento","Azzurro (rotondo) → prescrizione","Verde (quadrato) → salvataggio / uscite di emergenza"]))],
 ['M960 330 V420','M960 504 V540'],{1:[0],2:[1]},
 [dict(s=1,n=[0]),dict(s=2,n=[1,2])], nota="UNI EN ISO = norma europea e internazionale di unificazione")
M['M4'] = mp('M4', 'MAP_4', 41, "Come garantisce la sicurezza alimentare l'HACCP?", [
 N('ce','pes',470,290,770,190,"Sicurezza alimentare (HACCP): obiettivi, igiene e CCP"),
 N('hd','pag',60,610,520,84,"Obiettivo"),
 N('dt','men',60,720,520,240,"<span>Garantire la sicurezza lungo tutta la filiera alimentare per l'OSA (Operatore Settore Alimentare).</span>"),
 N('hd','pag',690,610,540,84,"Strumenti"),
 N('dt','men',640,720,640,240,B(["Manuale di autocontrollo","Schede operative","Albero delle decisioni → identifica i CCP (punti critici)"])),
 N('hd','pag',1330,610,500,84,"Azioni correttive"),
 N('dt','lil',1300,720,560,240,"<span>Interventi immediati in caso di anomalie (merce alterata, temperature errate).</span>"),
 N('hd','pag',1250,180,580,84,"Regole di igiene"),
 N('dt','men',1250,290,580,265,B(["Cottura → ≥70°C al cuore","Conservazione → evitare la “zona pericolosa” 7–65°C","Igiene personale → lavaggio frequente delle mani"]))],
 ['M855 480 V575 H320 V610','M855 480 V575 H960 V610','M855 480 V575 H1580 V610','M320 694 V720','M960 694 V720','M1580 694 V720','M1100 290 V222 H1250','M1540 264 V290'],
 {1:[0],2:[3],3:[1],4:[4],5:[2],6:[5],7:[6],8:[7]},
 [dict(s=1,n=[0]),dict(s=2,n=[1,2]),dict(s=3,n=[3,4]),dict(s=4,n=[5,6]),dict(s=5,n=[7,8])],
 nota="HACCP = Hazard Analysis and Critical Control Points · CCP = punti critici di controllo")
M['M5'] = mp('M5', 'MAP_5', 52, "Che cosa deve riportare l'etichetta degli alimenti?", [
 N('ce','pes',460,200,1000,130,"Etichettatura alimentare (Reg. UE 1169/2011)"),
 N('hd','pag',60,430,640,84,"Requisiti"),
 N('dt','men',60,550,640,250,"<span>Informazioni chiare, leggibili, in lingua italiana.</span>"),
 N('hd','pag',1020,430,840,84,"Indicazioni obbligatorie"),
 N('dt','men',1020,550,840,400,B(["Denominazione di vendita","Elenco ingredienti","Allergeni → 14 categorie, evidenziati graficamente","Additivi → nome o sigla “E + numero”","Tabella nutrizionale"]))],
 ['M960 330 V380 H380 V430','M960 330 V380 H1440 V430','M380 514 V550','M1440 514 V550'],
 {1:[0],2:[2],3:[1],4:[3]},
 [dict(s=1,n=[0]),dict(s=2,n=[1,2]),dict(s=3,n=[3,4])], nota="UE = Unione Europea · Reg. = regolamento")
M['MF'] = mp('MF', 'MAPPA_FINALE', 57, "Che cosa abbiamo visto in questa lezione?", [
 N('ce','pes',660,230,600,150,"Sicurezza sul lavoro")] + [N('hd','pag',60+i*358,590,340,300,t) for i, t in enumerate(["Il Testo Unico (D.Lgs. 81/2008)","Organigramma della sicurezza e documentazione obbligatoria","Segnaletica di sicurezza (UNI EN ISO 7010:2012)","HACCP (Hazard Analysis and Critical Control Points)","Etichettatura alimentare (Reg. UE 1169/2011)"])],
 [f'M960 380 V485 H{230+i*358} V590' for i in range(5)], {1+i: [i] for i in range(5)},
 [dict(s=1,n=[0]),dict(s=2,n=[1,2,3,4,5])])

# ---------- altre scene ----------
RIP = {
 1: ["Il Testo Unico (D.Lgs. 81/2008) tutela la salute e la dignità di ogni lavoratore", "Pericolo: può causare danni · Rischio: probabilità che il danno avvenga", "I rischi sono infortunistici o igienico-ambientali", "La prevenzione evita o riduce i rischi", "La protezione limita le conseguenze dannose, con i DPI (dispositivi di protezione individuale) e le divise Ho.Re.Ca."],
 2: ["Il datore di lavoro (DL) ha i principali obblighi sulla sicurezza", "L'RSPP (responsabile del servizio di prevenzione e protezione) organizza il servizio", "Il DL lavora con i preposti, gli ASPP (addetti del servizio di prevenzione e protezione) e il medico competente", "L'RLS (rappresentante dei lavoratori per la sicurezza) informa il datore di lavoro", "Il DVR (documento di valutazione dei rischi) e il piano di emergenza e di evacuazione"],
 3: ["La norma è la UNI EN ISO 7010:2012", "Rosso rotondo: divieto", "Rosso quadrato o rettangolare: antincendio", "Giallo triangolare: avvertimento", "Azzurro rotondo: prescrizione", "Verde quadrato o rettangolare: salvataggio"],
 4: ["L'HACCP garantisce la sicurezza lungo tutta la filiera, con manuale di autocontrollo e schede operative", "Si cuoce almeno a 70 °C al cuore", "La zona pericolosa va da 7 °C a 65 °C", "L'albero delle decisioni identifica i CCP (punti critici di controllo)", "Davanti a un'anomalia si applicano subito le azioni correttive"],
 5: ["Il Reg. UE (Unione Europea) 1169/2011 vuole etichette chiare, leggibili e in lingua italiana", "Denominazione di vendita ed elenco degli ingredienti", "Gli allergeni sono 14 e vanno evidenziati", "Gli additivi: nome o sigla E + numero", "Serve la tabella nutrizionale"]}
FIN = [
 ("Il Testo Unico", [C("Decreto legislativo 81/2008", "Tutela la salute e la dignità di ogni lavoratore.", 'pag'), C("Pericolo e rischio", "Il pericolo può causare danni; il rischio è la probabilità che il danno avvenga.", 'pes'), C("Due strategie", "Prevenzione e protezione.", 'men')]),
 ("Figure e documenti", [C("Il datore di lavoro", "Lavora con l'RSPP (responsabile del servizio di prevenzione e protezione), i preposti, gli ASPP (addetti del servizio di prevenzione e protezione) e il medico competente.", 'pag'), C("L'RLS", "Rappresentante dei lavoratori per la sicurezza: informa il datore di lavoro.", 'men'), C("Documenti di base", "DVR (documento di valutazione dei rischi) e piano di emergenza e di evacuazione.", 'pes')]),
 ("La segnaletica", [C("Norma UNI EN ISO 7010:2012", "Colori e forme precisi.", 'pag'), C("Cinque categorie", "Divieto, antincendio, avvertimento, prescrizione, salvataggio.", 'pes')]),
 ("L'HACCP", [C("Sicurezza lungo la filiera", "Manuale di autocontrollo e schede operative.", 'pag'), C("Temperature", "Cottura: almeno 70 °C al cuore · zona pericolosa: da 7 °C a 65 °C.", 'pes'), C("Albero delle decisioni", "Identifica i CCP (punti critici di controllo).", 'men')]),
 ("L'etichettatura", [C("Chiara, leggibile, in italiano", "Come vuole il Reg. UE (Unione Europea) 1169/2011.", 'pag'), C("Indicazioni obbligatorie", "Ingredienti, 14 allergeni evidenziati, additivi.", 'pes'), C("Tabella nutrizionale", "Sempre presente.", 'men')])]
GL = [("Pericolo", "Proprietà intrinseca di un fattore che ha il potenziale di causare danni.", 'pes'), ("Rischio", "Probabilità che si raggiunga il livello potenziale di danno.", 'cel'), ("Prevenzione", "Disposizioni per evitare o ridurre i rischi professionali.", 'men'),
 ("Protezione", "Misure per limitare le conseguenze dannose di un evento già manifestatosi.", 'pag'), ("DPI", "Dispositivi di protezione individuale.", 'men'), ("OSA", "Operatore del settore alimentare.", 'cel'),
 ("RSPP", "Responsabile del servizio di prevenzione e protezione.", 'pag'), ("RLS", "Rappresentante dei lavoratori per la sicurezza.", 'men'), ("DVR", "Documento di valutazione dei rischi.", 'cel'),
 ("CCP", "Punti critici di controllo.", 'pes'), ("Allergeni", "Sostanze che possono provocare reazioni allergiche.", 'lil'), ("Additivi", "Sostanze aggiunte volontariamente, come coloranti e conservanti.", 'pag')]
COMP = ["Quali sono le differenze fondamentali tra i concetti di pericolo e rischio secondo il Decreto Legislativo n. 81/2008 (Testo Unico sulla Sicurezza sul Lavoro), e in cosa si distinguono le strategie di prevenzione e protezione?",
 "Come si compone l'organigramma della sicurezza all'interno di un'azienda, e quali sono i ruoli principali rivestiti dal Datore di Lavoro (DL), dal Responsabile del Servizio di Prevenzione e Protezione (RSPP), dal Medico Competente (MC) e dal Rappresentante dei Lavoratori per la Sicurezza (RLS)?",
 "Quali sono i significati, le forme geometriche e i codici cromatici associati alle diverse categorie di segnaletica di sicurezza normate dalla norma UNI EN ISO 7010:2012 (divieto, antincendio, avvertimento, prescrizione e salvataggio)?",
 "In che modo viene utilizzato l'albero delle decisioni all'interno del sistema HACCP per identificare i CCP (Punti Critici di Controllo), e quali azioni correttive immediate devono essere attuate in caso di anomalie come un prodotto alterato o una temperatura di conservazione inadeguata?",
 "Quali informazioni minime obbligatorie devono essere riportate in etichetta secondo il Regolamento UE 1169/2011, con particolare attenzione alla chiara evidenziazione delle categorie di allergeni alimentari e degli additivi?"]

def alla_scena(nome, d, steps, total, voce_t=None, jingle=None, lead=LEAD, coda=1.2):
    out = f'{SC}/{nome}'
    data = d
    n, c = render(data, steps, total, out + '_m.mp4')
    items = []
    if voce_t: items.append((voce_t[0], voce_t[1]))
    for j, t in (jingle or []): items.append((f'{SUON}/{j}', t))
    mix(out + '.wav', total, items)
    mp4(out + '_m.mp4', out + '.wav', out + '.mp4')
    os.remove(out + '_m.mp4'); open(out + '.ok', 'w').write(str(total))
    return total, n, c

def shift(st, lead): return [[a + lead, b] for a, b in st]

def costruisci(nome):
    if os.path.exists(f'{SC}/{nome}.ok'): return
    if nome in ('A1','A2','A3','A4','A4B','A5'):
        v = S[nome]; st, D = steps_voce(v['voce']); wav, _ = voce(v['voce']); tot = LEAD + D + 1.2
        d = dict(kind='beats', label=v['label'], beats=v['beats'], foot=FOOT(v['pag']))
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
    if nome in M:
        v = M[nome]; st, D = steps_voce(v['voce']); wav, _ = voce(v['voce']); tot = LEAD + D + 4.3
        nodeline = {int(k): vv for k, vv in v['nodeline'].items()}
        lnames = dict(pes='concetto centrale', cel='date e sequenze', pag='parole chiave', men='esempi e opere', lil='conseguenze')
        leg = ['pes', 'pag', 'men'] + (['lil'] if any(n['col'] == 'lil' for n in v['nodes']) else [])
        d = dict(kind='map', label='MAPPA', domanda=v['domanda'], nodes=v['nodes'], lines=[dict(d=x) for x in v['lines']], nodeline=nodeline, steps=v['steps'], legenda=leg, lnames=lnames, nota=v['nota'], foot=FOOT(v['pag']))
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
    if nome[0] == 'R' and nome[1:].isdigit():
        k = int(nome[1:]); vn = f'RIP_{k}'; st, D = steps_voce(vn); wav, _ = voce(vn); lead = 3.2; tot = lead + D + 1.5
        d = dict(kind='rip', label='RIPASSO', titolo=ARG[k-1], righe=RIP[k], sidx=list(range(1, len(RIP[k]) + 1)), foot=FOOT(v_pag(nome)))
        return alla_scena(nome, d, shift(st, lead), tot, (wav, lead), [('repaso.wav', 0.0)])
    if nome[0] == 'T' and nome[1:].isdigit():
        k = int(nome[1:]); d = dict(kind='tit', label=f'ARGOMENTO {k}', titolo=ARG[k-1], foot=FOOT(v_pag(nome)))
        return alla_scena(nome, d, [[0, 1]], 3.6, None, [('titolo.wav', 0.0)])
    if nome[0] == 'Q' and nome[1:].isdigit():
        k = int(nome[1:]); d = dict(kind='quiz', label='METTITI ALLA PROVA', big='Quiz', titolo=f'Quiz {k} · {ARG[k-1]}', sotto='5 domande · per continuare serve almeno l’80%', foot=FOOT(v_pag(nome)))
        return alla_scena(nome, d, [[0, 1]], 4.3, None, [('quiz.wav', 0.5)])
    if nome == 'GL':
        st, D = steps_voce('GLOSSARIO'); wav, _ = voce('GLOSSARIO'); tot = LEAD + D + 1.5
        beats = []
        for g in range(4):
            cs = [dict(h3=GL[g*3+i][0], p=GL[g*3+i][1], col=GL[g*3+i][2], at=1 + g*3 + i) for i in range(3)]
            beats.append(beat("Glossario", 0 if g == 0 else 1 + g*3, row(cs, y=330, h=520)))
        d = dict(kind='beats', label='GLOSSARIO', beats=beats, foot=FOOT(55))
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
    if nome == 'RF':
        st, D = steps_voce('RIPASSO_FINALE'); wav, _ = voce('RIPASSO_FINALE'); tot = LEAD + D + 1.5
        beats = []
        for i, (tt, cs) in enumerate(FIN):
            cs2 = [dict(c, at=None) for c in cs]
            beats.append(beat(tt, 0 if i == 0 else i + 1, row(cs2, y=360, h=500) if len(cs2) else []))
        # la prima beat parte alla frase 0
        for i, b in enumerate(beats):
            b['s0'] = 0 if i == 0 else i + 1 - 1 + 1 - 1 + 1 if False else (0 if i == 0 else i + 1)
        d = dict(kind='beats', label='RIPASSO FINALE', beats=beats, foot=FOOT(56))
        # le frasi: 0 'Ripasso finale. Primo argomento…' è una sola frase unita; vedi nota nel rapporto
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
    if nome == 'AR':
        st, D = steps_voce('A0_ARGOMENTI'); wav, _ = voce('A0_ARGOMENTI'); tot = LEAD + D + 1.2
        d = dict(kind='args', titolo='Gli argomenti', voci=ARG, sidx=[1,2,3,4,5], foot=FOOT(2))
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
    if nome == 'C0':
        st, D = steps_voce('A0_BENVENUTO'); wav, _ = voce('A0_BENVENUTO'); tot = LEAD + D + 1.0
        d = dict(kind='cov', label=MAT.upper(), titolo='Sicurezza sul lavoro', img=IMGD + '/IMG_COPERTINA.png', prof=False, foot=FOOT(1))
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
    if nome == 'VE':
        st, D = steps_voce('VERIFICA'); wav, _ = voce('VERIFICA'); tot = LEAD + D + 1.0
        d = dict(kind='quiz', label='VERIFICA DI SBARRAMENTO', big='Verifica', titolo='Sicurezza sul lavoro', sotto='5 domande · per superarla serve almeno l’80%', foot=FOOT(58))
        return alla_scena(nome, d, [[LEAD, D]], tot, (wav, LEAD))
    if nome == 'CI':
        d = dict(kind='tit', label='ORA TOCCA A TE', titolo='Compiti', foot=FOOT(59))
        return alla_scena(nome, d, [[0, 1]], 3.6, None, [('titolo.wav', 0.0)])
    if nome == 'CO':
        st, D = steps_voce('COMPITI'); wav, _ = voce('COMPITI'); tot = LEAD + D + 1.5
        voci = ["Rispondi alle seguenti domande:"] + [f"<b>{i+1}.</b> {t}" for i, t in enumerate(COMP)] + ["Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti."]
        d = dict(kind='comp', voci=voci, sidx=[0, 2, 3, 4, 5, 6, 7], foot=FOOT(59))
        return alla_scena(nome, d, shift(st, LEAD), tot, (wav, LEAD))
PAG = {}
for k, (t, q, r) in {1:(3,13,12),2:(14,23,22),3:(24,31,30),4:(32,43,42),5:(44,54,53)}.items():
    PAG[f'T{k}'] = t; PAG[f'Q{k}'] = q; PAG[f'R{k}'] = r
def v_pag(n): return PAG[n]
if __name__ == '__main__':
    for n in sys.argv[1:]: print(n, costruisci(n), flush=True)
