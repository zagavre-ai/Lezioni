import json,re
f=json.load(open('frasi.json'))
WF=[(r"allerzie","allergie"),(r"fini commerciale\b","fini commerciali"),(r"di utilizzo Quindi queste","di utilizzo. Quindi queste"),(r"con il quale possiamo","con le quali possiamo"),(r"e così via questo, diciamo","e così via. Questo, diciamo"),(r"e così via Questo","e così via. Questo"),(r"gli lyocell","il lyocell"),(r"dell'lyocell","del lyocell"),(r"\bfilinamenti\b","filamenti"),(r"scusatemi, ",""),(r", scusatemi,",","),(r"\bPino o Pioppo\b","pino o pioppo"),(r"\bpiezza\b","pezza"),(r"per intimo irredimenti","per intimo, arredamenti"),
(r"candeggiati a base","candeggianti a base"),(r"temperature media\b","temperature medie"),(r"\btrappeggio\b","drappeggio"),(r"abbigliamenti essivi","abbigliamento estivo"),(r"foto-cinematografia Risulta","foto-cinematografia. Risulta"),(r"\bal Filiere dedicate","alle filiere dedicate"),
(r"fibra viene ottenuta dalla cellulosa di pino","fibra che viene ottenuta dalla cellulosa di pino"),(r"\bcamoche\b","camoscio"),(r"Lanital al stesso","Lanital stesso"),(r"diciamo Quali","diciamo quali"),(r"un'elevistenza","un'elevata resistenza"),(r"un forte d'acqua","un getto d'acqua"),
(r"tutto derivati da petrolio e catame","tutti derivati da petrolio e catrame"),(r"\bci conte\b","ci consente"),(r"\bstarati\b","strati"),(r"al tapo\b","al tatto"),(r"In ogo, ","In ogni caso, "),(r"sezionatura del filamento, della sua struttura","sezione del filamento, dalla struttura"),
(r"Collant ho di zaini","collant o di zaini"),(r"Viene ricato","Viene ricavata"),(r"l'acetilena e l'etilena","l'acetilene e l'etilene"),(r"La caratteristica e la sua","La caratteristica è la sua"),(r"È diciamo è molto morbida Perché ricor un po'","È, diciamo, molto morbida perché ricorda un po'"),
(r"allungamento e rottura","allungamento a rottura"),(r"^Polipropilenica Parliamo","Parliamo"),(r"Reclata\.","riciclata."),(r"dell'elastan e la sua","dell'elastan è la sua"),(r"\bVientotta\b","introdotta"),(r"caratteristica dell'elast perché","caratteristica dell'elastan perché"),
(r"in percentuali ridotte in fibra con altre fibre","in percentuali ridotte in mischia con altre fibre"),(r"del petrolio e del gas naturale","del petrolio e del gas naturale"),(r"derivano dal petrolio e del gas","derivano dal petrolio e dal gas"),(r"il proprio repellente","il finissaggio repellente"),
(r"Nel momento in cui Andiamo","Nel momento in cui andiamo"),(r"Fibra dall'inters","Fibra dai linters"),(r"\bdel chitosanos da dire\b","del chitosano c'è da dire"),(r"del chitosano da dire","del chitosano c'è da dire"),(r"caratteristi di fibra","caratteristica di fibra"),
(r"Poli proprio lenica, è il fatto","La particolarità della fibra polipropilenica è il fatto"),(r"molto leggera, con densità","molto leggera, con una densità"),(r"\bfibre di carbon\b","fibre di carbonio"),(r"\bspum\b","spun"),(r"\bspoon\b","spun"),(r"\bbenedetto\b","brevetto"),(r"\bChardonnay\b","Chardonnet"),(r"\bpoliessere\b","poliestere"),(r"\bpolie?ssere\b","poliestere"),
(r"prodotti messe","prodotte e messe"),(r"\btreetato\b","triacetato"),(r"\btrecetato\b","triacetato"),(r"\bIcel\b","lyocell"),(r"\bLio Cell\b","lyocell"),(r"\bLiocel\b","lyocell"),(r"\bIOCL\b","lyocell"),(r"\bdell'IOCL\b","del lyocell"),
(r"\bcausica\b","caustica"),(r"\brayan\b","rayon"),(r"\bBamberg\b","Bemberg"),(r"\bdall'inters\b","dai linters"),(r"\bdall'interz\b","dai linters"),(r"\bsirata\b","stirata"),(r"\bassugato\b","asciugato"),
(r"\bcupolo\b","cupro"),(r"\bcupra\b","cupro"),(r"\bmodel\b","modal"),(r"\btensel\b","Tencel"),(r"\bLanital\b","Lanital"),(r"\bmerinova\b","Merinova"),(r"\bacrylica\b","acrilica"),
(r"\bfogliera\b","filiera"),(r"\bpoluretani\b","poliuretani"),(r"\bLicra\b","Lycra"),(r"\baranide\b","aramide"),(r"\bmenmade\b","man-made"),(r"\bpolilactide\b","polilattide"),
(r"\bcamineria\b","calzetteria"),(r"\bgiubotti\b","giubbotti"),(r"\bcusitura\b","cucitura"),(r"\bcuscitur","cucitur"),(r"\bpeeling\b","pilling"),(r"\bsnugging\b","snagging"),
(r"\bPA6\.6\b","PA6.6"),(r"\bpolipropelin\.\.\.","polipropilenica"),(r"\bacido setico\b","acido acetico"),(r"\bfotoscinematografia\b","foto-cinematografia"),
(r"\bstroppate\b","stroppate"),(r"\bGiulio Nata\b","Giulio Natta"),(r"\bCarl Ziggler\b","Karl Ziegler"),(r"\bsabbilicea\b","sabbia silicea"),(r"\bdall'uminio\b","dall'alluminio"),
(r"\bpesce nera\b","pece nera"),(r"\bcarbon\b","carbonio"),(r"\bchitosanos\b","chitosano"),(r"\bChito sano\b","chitosano"),(r"\bbiscosa\b","viscosa"),(r"\bcrabion\b","crabyon"),
(r"\bregenerate\b","rigenerate"),(r"\bregenerate\b","rigenerate"),(r"\bpolisopreniche\b","poliisopreniche"),(r"\bpolisoprene\b","poliisoprene"),(r"\bpolilactide\b","polilattide"),
(r"\bNylon\b","nylon"),(r"\bdell'anita\b","del Lanital"),(r"\bLanital\b","Lanital"),(r"\bmarchio Orlon\b","marchio Orlon"),(r"\bidone\b","idonee"),(r"\bpoliammide\b","poliammide"),
(r"\bcaucica\b","caustica"),(r"\bsolfati\b","solfati"),(r"\bacido nitrico\b","acido nitrico"),(r"\bfioco\b","fiocco"),(r"\bfio\.","fiocco."),(r"\bIl poliessere\b","Il poliestere")]
DROP=[r"^Eh, um\.\.\.$",r"^Diciamo\.$"]
# unioni di card contigue (la prima contiene la sottostringa)

WF3=[(r"utile\. All'ottenimento del nostro filato\.?$","utile all'ottenimento del nostro filato."),(r"\btessile presenti","tessili presenti"),(r"fibra idonee Da un punto","fibre idonee da un punto"),(r"\bgroscopicità\b","igroscopicità"),(r"\bscopinatricia\b","scopinatrice"),(r"\bbabe\b","bave"),(r"\bginatrice\b","ginnatrice"),(r"residui diffusti","residui di fusti"),
(r"Questa in realtà questa sgranatrice","Questa in realtà questa sgranatrice"),(r"due rul che","due rulli che"),(r"\bprovede\b","prevede"),(r"macchina priballe","macchina apriballe"),(r"le fibre artiche, Um May Maid\.","le fibre artificiali e le man-made."),
(r"Nel momento in cui Abbiamo","Nel momento in cui abbiamo"),(r"l'apribal stessa","l'apriballe stessa"),(r"apriballe vengose in fila","apriballe vengono messe in fila"),(r"Successivamente alla briballa","Successivamente all'apriballe"),
(r"Quella è la parte, però per noi","Questa è la parte, però, per noi"),(r"rapporarci","rapportarci"),(r"Queste vanno\.\.\. hanno","Queste hanno"),(r"Queste vanno hanno","Queste hanno"),(r"reattivo di Swezer","reattivo di Schweitzer"),(r"Schwarzer","Schweitzer"),(r"il comportamento e la combustione","il comportamento alla combustione"),
(r"\bflorescenza\b","fluorescenza"),(r"luce wood","luce di Wood"),(r"portoggetto","portaoggetti"),(r"coprioggetto","coprioggetti"),(r"vetrino a porta oggetti","vetrino portaoggetti"),(r"aghi, pinzet\.","aghi, pinzette."),(r"raccogliere Per quanto","raccogliere. Per quanto"),(r"E dire archiviare ovviamente","E archiviare"),
(r"sua versuttura","sua apertura"),(r"cartina di Tornasole","cartina di tornasole"),(r"verrà in umidità","verrà inumidita"),(r"\bvengtuate\b","vengono effettuate"),(r"nitro benzen","nitrobenzene"),(r"fibra poliestera","fibra poliestere"),(r"o fibetali","o fibre vegetali"),
(r"Con un alteramento di temperatura e PH\.","Con un'alterazione di temperatura e pH, cioè il livello di acidità."),(r"prova tintori ","prova tintoria "),(r"alla sete immersa","alla seta immersa"),(r"grezza, di rosso, di rosa","grezza, di rosa"),(r"azzurroniola","azzurrognola"),(r"Ovviamente È importantissimo","Ovviamente è importantissimo"),
(r"fibre Per quanto riguarda la loro origine","fibre per quanto riguarda la loro origine"),(r"ai principali ai principi generali che vengonuti all'interno","ai principi generali contenuti all'interno"),(r"l'anti l'articolo trentadue","l'articolo 32"),(r"inoltre nell'articolo","inoltre nell'articolo"),(r"in contras con","in contrasto con"),
(r"e ne renta proprio appunto al posto di lavoro","sul posto di lavoro"),(r"decreto legislativ numero 81 2008","decreto legislativo numero 81 del 2008"),(r"così chiamato TUSL\?","così chiamato TUSL, cioè testo unico sulla sicurezza sul lavoro?"),(r"di effettuare a manutenzione","di effettuare la manutenzione"),(r"visite medie","visite mediche"),
(r"periscolose","pericolose"),(r"piccole gruppe","piccole gru"),(r"sollevamento Parliamo","sollevamento, parliamo"),(r"segnalazione gustica","segnalazione acustica"),(r"movimentazione, Abbiamo","movimentazione, abbiamo"),(r"macchinari E quindi","macchinari. E quindi"),
(r"auto combustione","autocombustione"),(r"lossigeno atmosferico, ok\? Quindi\.\.\.","l'ossigeno atmosferico."),(r"rendere\.\.\.","rendere"),(r"I prodotsi invece","I prodotti tossici invece"),(r"effetti tali o gravi","effetti letali o gravi"),(r"rossamenti","arrossamenti"),
(r"utilizzare IDP, quindi i dispositivi di protezione individuale","utilizzare i DPI, quindi i dispositivi di protezione individuale"),(r"nel momento in cui maggior ragione","nel momento in cui a maggior ragione"),(r"Quindi Diciamo un'altra","Quindi, diciamo, un'altra"),(r"regolamento C1272 2008","regolamento CE 1272-2008"),
(r"regolamento CE 1272-2008","regolamento CE (Comunità Europea) 1272/2008"),(r"Um diciamo diverse","diciamo diverse"),(r"esplosivo e stabile","esplosivo instabile"),(r"relativa A po evitare le vie respiratorie","relativa a può irritare le vie respiratorie"),(r"20 gennaio duemila","20 gennaio 2009"),
(r"disciture","diciture"),(r"ci juta proprio","ci aiuta proprio"),(r"i bagno oculari","i bagni oculari"),(r"Evitato, ovviamente, consumare","Evitare, ovviamente, di consumare"),(r"i nostri DP,","i nostri DPI,"),(r"altri DP messi","altri DPI messi"),(r"capelli lunghi per\.\.\.","capelli lunghi per"),
(r"centro antivileno","centro antiveleni"),(r" По сім'я",""),(r"utilizzo frequenta","utilizzo frequente"),(r"con questa Con queste sostanze","con queste sostanze"),(r"L'acido certico","L'acido acetico"),(r"116<unk>C","116 °C"),(r"210<unk>C","210 °C"),(r"soprattuttoissimo","pericolosissimo"),
(r"Il Kashmir invece","Il cashmere invece"),(r"il Moir invece","il mohair invece"),(r"è un elevatissimo valore","ha un elevatissimo valore"),(r"infeltramento lo yak invece viene recuperato dal sottomelo della bovide dell'imalaya L'angora","infeltramento. Lo yak invece viene recuperato dal sottopelo del bovide dell'Himalaya. L'angora"),(r"Resiste alla usura","Resiste all'usura"),
(r"crescita del bello","crescita del vello"),(r"Sia Island, che abbiamo detto che\.","Sea Island, che abbiamo detto che è"),(r"il Sland","il Sea Island"),(r"analisi tessile, Per quanto","analisi tessile, per quanto"),(r"cashmere potrentare in misura","cashmere presente in misura"),(r"con un micronaggio\.$","con un micronaggio"),
(r"Al 23\.2 micron Quindi diciamo\.","Al 23,2 micron. Quindi diciamo."),(r"con la lana, Per me\.","con la lana,"),(r"Diciamo Mi juta","diciamo mi aiuta"),(r"disitura","dicitura"),(r"discitura","dicitura"),(r"\bcashmir\b","cashmere"),(r"io effettuato questa","io effettuo questa"),(r"laboratorio Prendendo","laboratorio, prendendo"),
(r"campione, Per effettuare questa situazioni","campione per effettuare queste situazioni"),(r"\bKashmir\b","cashmere")]
OV3=[("Avan che è l'osservazione","\u0000"),("Quindi in questo caso, ovviamente, poi si porterà","Quindi in questo caso, ovviamente, poi si porterà avanti l'osservazione al microscopio."),
("Di laboratorio che ci permettono di capire","Di laboratorio che ci permettono di capire quali proprietà sono poste in una determinata fibra."),("Sono poste in una determinata","\u0000"),("Fibra.","\u0000"),
("Questo possiamo andare ad infilare","Sopra il nostro vetrino portaoggetti possiamo andare a porre, diciamo, una goccia di liquido di contrasto per riuscire ad ottenere i risultati effettivi."),
("Una goccia di liquido di contrasto per riuscire","Al di sopra di questa goccia di liquido possiamo disporre in modo ben separato le fibre che dobbiamo andare ad analizzare."),
("Ed è ovviamente andare assolutamente evitato","Ed è ovviamente assolutamente da evitare di invadere quella che è la sede delimitata richiesta appunto alle manovre di movimento."),
("Quindi quest, diciamo","Quindi queste, diciamo, sono un po' le caratteristiche fisiche e chimiche di quelle che sono appunto le sostanze chimiche con le quali posso entrare in contatto all'interno dei miei laboratori."),("Un po' le caratteristiche","\u0000"),
("A determinare delle situazioni","A identificare meglio delle situazioni che possono proprio ledere la nostra salute."),
("La battitura può comunque essere effettuata","La battitura può comunque essere effettuata, diciamo, da queste macchine ad aria compressa, ma in ogni caso, al termine di queste operazioni avremo dei fiocchi mischiati che provengono da diverse balle e si presentano voluminosi e soffici.")]
JOINS3=[("Abbiamo già nominato diversi procedimenti chimico-meccanici.",'l'),("processo di scopinatura.",'l'),("separare la fibra di cotone dai semi.",'l'),("di fusti o resti di capsule",'x'),("il procedimento stesso utile.",'l'),
("capire quali proprietà sono poste in una determinata fibra",'x'),("fare riferimento a quali possono essere le analisi.",'l'),("Queste hanno ovviamente il compito di",'l'),("reattivo di Schweitzer.",'l'),("E archiviare",'x'),("ottenere una combinazione.",'l'),("Con un'alterazione di temperatura",'x'),("Diciamo quindi che questi sono",'l'),
("utilità sociale.",'l'),("che ovviamente",'l'),("emergenza relative.",'l'),("E soprattutto di sottoporsi",'x'),("Ai rischi che possono",'x'),("importantissimo per noi.",'l'),("abbiamo, diciamo.",'l'),("o comunque.",'l'),("velocità di marcia.",'l'),("Della nostra persona",'x'),
("sia in atmosfera.",'l'),("non è posto in modo idoneo.",'l'),("andare a mantenere.",'l'),("i prodotti esplosivi.",'l'),("maneggiare questi determinati prodotti.",'l'),("di rendere",'l'),("dove abbiamo ben.",'l'),("Infatti l'etichetta.",'l'),("Ritrovati sempre",'x'),("ci aiuta proprio.",'l'),
("andiamo utilizzare.",'l'),("invece è il simbolo.",'l'),("capelli lunghi per",'l'),("Negli occhi",'x'),("importantissimo, ovviamente.",'l'),
("in questo caso abbiamo, diciamo, una.",'l'),("viene ottenuto, diciamo.",'l'),("fibra semicontinua.",'l'),("Diciamo quindi.",'l'),("crescita del vello.",'l'),("fisiche, morfologiche.",'l'),("che abbiamo detto che è",'l'),("devono essere lavorate.",'l'),("Per quanto riguarda la conformità.",'l'),("con un micronaggio",'l'),
("tolleranza legale.",'l'),("sul totale.",'l'),("con la lana,",'l'),("dovesse essere riscontrato.",'l')]

WF=WF3+WF
OV=OV3
DROP=[r"^Eh, um\.\.\.$",r"^Diciamo\.$",r"^Um\.\.\.$"]
MERGE={}
out={}
for k,v in f.items():
    cards=v['cards'];txt=[];i=0
    # unioni
    L=[dict(c) for c in cards];res=[];i=0
    while i<len(L):
        c=dict(L[i])
        while i+1<len(L) and any(s in c['testo'] for s in MERGE.get(k,[])) :
            nx=L[i+1];c['t1']=nx['t1'];c['testo']+=' '+nx['testo'];i+=1
            # una sola unione per ogni sottostringa
            MERGE[k]=[s for s in MERGE[k] if s not in c['testo'] or s in nx['testo']]
        res.append(c);i+=1
    cs=[]
    for c in res:
        x=c['testo']
        for a,b in WF: x=re.sub(a,b,x)
        x=re.sub(r"(?:E um|Eh, um\.\.\.|Uh) ?","",x)
        x=re.sub(r"\.\.\.","",x)
        x=re.sub(r", e poi\.\s+Viene",", e poi viene",x)
        x=re.sub(r"Per quanto riguarda, diciamo, le differenze\s+Con il cotone la viscosa","Per quanto riguarda le differenze con il cotone, la viscosa",x)
        ss=re.split(r'(?<=[.!?])\s+(?=[A-ZÈÀ"«])',x.strip())
        ss2=[]
        for s in ss:
            for sub,rep in OV:
                if sub in s: s=rep;break
            if s.strip() and s!='\u0000' and not any(re.match(d,s) for d in DROP): ss2.append(s)
        if not ss2: continue
        L2=sum(len(s) for s in ss2);cur=c['t0']
        for s in ss2:
            d=(c['t1']-c['t0'])*len(s)/L2
            cs.append({'t0':round(cur,2),'t1':round(cur+d,2),'testo':s[0].upper()+s[1:]});cur+=d
    m=[]
    for c in cs:
        if m and len(c['testo'].split())<5 and not re.match(r"(Arriviamo|Infine|Quindi andiamo|Iniziamo|Per quanto|Come possiamo|Quindi per|Diciamo quindi|Per me|Quindi diciamo)",c['testo']):
            m[-1]['t1']=c['t1'];m[-1]['testo']+=' '+c['testo']
        else: m.append(c)
    for c in m: c['testo']=c['testo'].replace('. Riciclata.',' riciclata.').replace('addirittura. Riciclata','addirittura riciclata')
    JOINS=JOINS3
    # join: la card che contiene la chiave resta; 'l' = unisce la SUCCESSIVA minuscola; 'p' = unisce la successiva così com'è; 'x' = unisce questa alla PRECEDENTE (minuscola)
    def lw(t): return t[0].lower()+t[1:] if not re.match(r"[A-Z]{2}|Chardonnet|Lanital|Merinova",t) else t
    for key,mode in JOINS:
        idx=[i for i,c in enumerate(m) if key in c['testo']]
        if not idx: continue
        i=idx[0]
        if mode=='p' and i+1<len(m): m[i]['t1']=m[i+1]['t1'];m[i]['testo']=m[i]['testo']+' '+m[i+1]['testo'];del m[i+1]
        elif mode=='l' and i+1<len(m): m[i]['t1']=m[i+1]['t1'];m[i]['testo']=m[i]['testo'].rstrip('.')+' '+lw(m[i+1]['testo']);del m[i+1]
        elif mode=='x' and i>0 and m[i]['testo'].startswith(key[:12]): m[i-1]['t1']=m[i]['t1'];m[i-1]['testo']=m[i-1]['testo'].rstrip('.')+' '+lw(m[i]['testo']);del m[i]
    out[k]={'dur':v['dur'],'cards':m}
    print(k,len(cards),'->',len(m),'max parole',max(len(c['testo'].split()) for c in m))
json.dump(out,open('cards_P3.json','w'),ensure_ascii=False,indent=0)

# pulizia finale dopo le unioni
_c=json.load(open('cards_P3.json'))
for _k in _c:
    for _x in _c[_k]['cards']:
        _x['testo']=_x['testo'].replace("il procedimento stesso utile. All'ottenimento del nostro filato","il procedimento stesso utile all'ottenimento del nostro filato.")
json.dump(_c,open('cards_P3.json','w'),ensure_ascii=False)
