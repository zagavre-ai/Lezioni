from scenes import *
def key_for(t,B,extra=0.0):
    ks=[B.cur(t)]
    for i in range(len(B.ss)): ks.append(round(ease((t-B.T(i))/0.5),2))
    ks.append(round(min(t,1.5),2)); return tuple(ks)
def dark(): return Image.new('RGBA',(W,H),(0,0,0,0))
# ---- titolo argomento
def title_card(n,title):
    def r(t,B=None):
        im=dark(); d=ImageDraw.Draw(im)
        a=ease(t/0.6); a2=ease((t-0.4)/0.7)
        d.text((120+(1-a)*-60,300),f"ARGOMENTO {n}",font=F('b',54),fill=A(YEL,a))
        tl=wrap(title,F('t',104),1650)
        for i,l in enumerate(tl): d.text((120,380+i*125+(1-a2)*40),l,font=F('t',104),fill=A(WHITE,a2))
        yb=380+len(tl)*125+20
        d.rectangle((120,yb,120+int(700*ease((t-0.8)/0.8)),yb+12),fill=YEL)
        return im
    return r
# ---- argomenti (voce A0_ARGOMENTI)
def argomenti(B):
    def r(t):
        im=dark(); header(im,"Di cosa parliamo","Gli argomenti di oggi")
        cur=B.cur(t)
        for i,a_ in enumerate(ARGOMENTI):
            y=300+i*170; ap=rise(t,0.3+0.15*i,0.5); lit=(cur==i+1)
            done=cur>i+1
            card(im,(110,y,1810,y+140),[(f"{i+1}.  {a_}",'b',50,None)],a=ap,lit=lit,dy=(1-ap)*30,pad=(40,34),fill=WHITE if (lit or done or cur<0 and False) else (236,241,250))
        return im
    return r
# ---- schede a elementi (approfondimenti)
def board(label,title,items):
    """items: dict(beat, kind, box/pos, ...). Il bordo giallo resta finché parla quella frase."""
    def r(t,B):
        im=dark(); header(im,label,title); cur=B.cur(t)
        for it in items:
            ap=rise(t,B.T(it['beat']),0.5)
            if ap<=0: continue
            lit=(cur==it['beat']) or (cur in it.get('also',()))
            k=it['k']
            if k=='card':
                x0,y0,x1,y1=it['box']
                card(im,(x0,y0,x1,y1),it['parts'],a=ap,lit=lit,dy=(1-ap)*26,fill=it.get('fill',WHITE),pad=it.get('pad',(30,22)))
            elif k=='arrow':
                arrow(im,it['p0'],it['p1'],a=ap)
        return im
    return r
def P(txt,k='r',s=40,c=None): return (txt,k,s,c)
BLUEL=(32,96,175)
def approf1():
    it=[dict(k='card',beat=1,box=(110,300,940,640),parts=[P("NEL NOVECENTO",'b',34,BLUEL),P("Il ricercatore cambia volto",'t',48),P("Da professionista neutro e impersonale a mente creativa e coinvolta.",'r',38)],also=(2,)),
        dict(k='card',beat=2,box=(110,660,940,860),parts=[P("Orientamenti e pregiudizi diventano preconoscenze e teorie: punti di forza.",'b',36)],fill=(255,247,170),pad=(30,16)),
        dict(k='card',beat=3,box=(980,300,1810,500),parts=[P("MATRICE MARXISTA",'b',34,BLUEL),P("La sociologia non è mai neutrale: riflette interessi legati ai conflitti di classe.",'r',36)]),
        dict(k='card',beat=4,box=(980,520,1810,690),parts=[P("Ricerca per un'azienda: più produttività, senza contestare il sistema.",'b',36)]),
        dict(k='card',beat=5,box=(980,700,1810,890),parts=[P("Ricerca per un ente assistenziale: dalla parte dei soggetti deboli, come le persone con disabilità.",'b',36)]),
        dict(k='card',beat=6,box=(110,915,1810,1045),parts=[P("CENSIS · Centro studi investimenti sociali · «Gli italiani in guerra?»",'b',36,BLUEL),P("Una società anestetizzata da un lungo periodo di pace e impreparata a scenari bellici.",'r',36)],also=(7,),pad=(30,10))]
    return board("Approfondimento","Chi fa la ricerca, e per chi?",it)
def approf2():
    it=[dict(k='card',beat=1,box=(110,300,1810,400),parts=[P("Schema circolare e continuo, in due grandi macrofasi",'b',40,BLUEL)],pad=(30,16)),
        dict(k='card',beat=2,box=(110,430,900,620),parts=[P("FASE IDEATIVA · il problema",'b',34,BLUEL),P("L'integrazione degli immigrati di seconda generazione, nati in Italia da genitori stranieri.",'r',36)]),
        dict(k='card',beat=3,box=(110,640,900,830),parts=[P("L'ipotesi",'b',34,BLUEL),P("«Non sono, per la maggior parte, integrati».",'r',38)],also=(4,)),
        dict(k='card',beat=4,box=(110,850,900,1040),parts=[P("Monovariata: una sola variabile. Multivariata: due o più variabili in rapporto.",'b',34)],fill=(255,247,170),pad=(30,12)),
        dict(k='card',beat=5,box=(930,430,1810,720),parts=[P("IL DISEGNO DI RICERCA",'b',34,BLUEL),P("Metodo e ampiezza dell'unità di analisi: micro, un piccolo gruppo o un quartiere; macro, l'intera popolazione di un paese.",'r',36)]),
        dict(k='card',beat=6,box=(930,740,1810,960),parts=[P("FASE PRATICA · sul campo",'b',34,BLUEL),P("Raccolta dei dati, elaborazione con fogli di calcolo, database e software grafici, interpretazione dei risultati.",'r',36)]),
        dict(k='card',beat=7,box=(930,980,1810,1050),parts=[P("Le ipotesi sono state verificate? E in che misura?",'b',34)],fill=(255,247,170),pad=(30,8))]
    return board("Approfondimento","Un'indagine, passo dopo passo",it)
def approf3a():
    it=[dict(k='card',beat=1,box=(110,300,940,620),parts=[P("METODI QUALITATIVI",'b',34,BLUEL),P("Capire come e perché accadono i fenomeni, studiando a fondo pochi casi significativi.",'r',38)],also=(2,)),
        dict(k='card',beat=2,box=(110,640,940,790),parts=[P("Tempi lunghi, pazienza, risorse: indagini intensive, sul campo.",'b',34)],fill=(255,247,170),pad=(30,12)),
        dict(k='card',beat=3,box=(980,300,1810,620),parts=[P("METODI QUANTITATIVI",'b',34,BLUEL),P("La frequenza dei fenomeni, misurata con statistiche e grafici.",'r',38)],also=(4,)),
        dict(k='card',beat=4,box=(980,640,1810,790),parts=[P("Stesse domande ad ampie quote di popolazione: indagini estensive e standardizzate.",'b',34)],fill=(255,247,170),pad=(30,12)),
        dict(k='card',beat=5,box=(110,830,1810,920),parts=[P("Oggi: strategia multimetodo, perché i due approcci sono complementari",'b',40,BLUEL)],pad=(30,14)),
        dict(k='card',beat=6,box=(110,940,1810,1050),parts=[P("Prima il qualitativo per sondare il contesto, poi il quantitativo per raccogliere i dati: culture giovanili, tifosi sportivi.",'b',34)],pad=(30,10))]
    return board("Approfondimento","Due strade che si integrano",it)
def approf3b():
    it=[dict(k='card',beat=1,box=(110,300,940,570),parts=[P("OSSERVAZIONE PARTECIPANTE",'b',34,BLUEL),P("Codificata da Malinowski, Boas e Lévi-Strauss; in sociologia da William Foote Whyte e Howard Becker.",'r',36)]),
        dict(k='card',beat=2,box=(980,300,1810,570),parts=[P("HOWARD BECKER",'b',34,BLUEL),P("Anni Quaranta: studia i musicisti da ballo suonando in varie orchestre.",'r',36)]),
        dict(k='card',beat=3,box=(110,590,940,860),parts=[P("PALESE O DISSIMULATA",'b',34,BLUEL),P("Ruolo dichiarato, oppure coperto: il ricercatore si infiltra in incognito.",'r',36)]),
        dict(k='card',beat=4,box=(980,590,1810,860),parts=[P("NON PARTECIPANTE",'b',34,BLUEL),P("Posizione distaccata: una classe scolastica, o un laboratorio con specchi unidirezionali.",'r',36)]),
        dict(k='card',beat=5,box=(110,880,940,1040),parts=[P("INTERVISTE LIBERE",'b',34,BLUEL),P("Un tema, sviluppato liberamente.",'r',36)],pad=(30,12)),
        dict(k='card',beat=6,box=(980,880,1810,1040),parts=[P("STORIE DI VITA",'b',34,BLUEL),P("Biografie di senzatetto e migranti.",'r',36)],pad=(30,12))]
    return board("Approfondimento","Osservare, intervistare, ascoltare",it)
def approf4():
    it=[dict(k='card',beat=1,box=(110,300,940,520),parts=[P("EFFETTO HAWTHORNE",'b',34,BLUEL),P("Elton Mayo, anni Venti del Novecento, stabilimenti della Western Electric.",'r',36)],also=(2,)),
        dict(k='card',beat=3,box=(110,540,940,740),parts=[P("Osservati = più produttivi: il comportamento cambia, e il feedback altera la verità oggettiva.",'b',34)],fill=(255,247,170),pad=(30,14)),
        dict(k='card',beat=4,box=(980,300,1810,520),parts=[P("SERENDIPITY",'b',34,BLUEL),P("Con Robert Merton: scoprire per caso un dato anomalo mentre se ne cerca un altro.",'r',36)]),
        dict(k='card',beat=5,box=(980,540,1810,740),parts=[P("Nuove ipotesi, quindi nuove teorie.",'b',38)],fill=(255,247,170),pad=(30,14)),
        dict(k='card',beat=6,box=(110,770,640,1040),parts=[P("STUDI",'b',34,BLUEL),P("Laurea triennale e laurea magistrale.",'r',36)]),
        dict(k='card',beat=7,box=(660,770,1190,1040),parts=[P("SBOCCHI",'b',34,BLUEL),P("Ricerca, insegnamento, marketing, servizi socio-sanitari, terzo settore.",'r',34)]),
        dict(k='card',beat=8,box=(1210,770,1810,1040),parts=[P("IN ITALIA",'b',34,BLUEL),P("Manca ancora un albo professionale.",'r',36)])]
    return board("Approfondimento","Imprevisti e professione",it)
# ---- pillola / ripasso finale
def lines_scene(label,title,lines,first_beat=0):
    def r(t,B):
        im=dark(); y0=header(im,label,title)+30; cur=B.cur(t)
        n=len(lines); size=40
        # altezze
        hs=[]
        for l in lines:
            hs.append(len(wrap(l,F('b',size),1600))*54+34)
        gap=16
        while sum(hs)+gap*(n-1)>1060-y0-10 and size>36: break
        y=y0
        for i,l in enumerate(lines):
            bi=i+first_beat; ap=rise(t,0.3+0.12*i,0.5)
            lit=(cur==bi); done=cur>bi
            fill=WHITE if (lit or done) else (60,84,140); tc=NIGHT if (lit or done) else (225,232,245)
            card(im,(110,y,1810,y+hs[i]),[P(l,'b',size,tc)],a=ap,lit=lit,fill=fill,border=(120,140,190),dy=(1-ap)*24,pad=(34,16))
            y+=hs[i]+gap
        return im
    return r
PILLOLE={
1:["La ricerca sociologica descrive e spiega i fenomeni sociali.","I protagonisti sono due: il ricercatore e il committente, che promuove e finanzia lo studio.","Gli istituti promotori sono le università e gli istituti pubblici o privati, come Istat, cioè Istituto nazionale di statistica, e Censis, cioè Centro studi investimenti sociali.","L'oggetto indagato è un fenomeno sociale, un processo o un'entità collettiva; le variabili sono qualitative o quantitative.","Tre scopi: descrivere un fenomeno nuovo, rispondere a interrogativi, individuare correlazioni per fare previsioni."],
2:["La ricerca ha due macrofasi: la fase ideativa e la fase pratica, o empirica.","Fase ideativa: definizione del problema, formulazione dell'ipotesi, disegno di ricerca.","L'ipotesi è monovariata se riguarda una sola variabile, multivariata se ne mette in rapporto due o più.","Fase pratica: raccolta dei dati, elaborazione delle informazioni, interpretazione dei risultati.","Alla fine si controlla se e in che misura le ipotesi iniziali sono state verificate."],
3:["I metodi qualitativi studiano a fondo pochi casi; i quantitativi misurano ampie quote di popolazione con numeri e grafici.","Oggi si preferisce integrare i due metodi: è la strategia multimetodo.","L'osservazione può essere partecipante, palese o dissimulata, oppure non partecipante.","L'inchiesta usa il questionario, con domande prevalentemente chiuse, o l'intervista strutturata.","Interviste libere, storie di vita e analisi di documenti sono metodi qualitativi."],
4:["L'effetto Hawthorne: chi sa di essere osservato modifica il proprio comportamento.","La serendipity è la scoperta casuale di qualcosa di utile durante un'indagine empirica.","I dati anomali e imprevisti possono dare origine a nuove ipotesi.","Per diventare sociologi servono una laurea triennale e una laurea magistrale.","Sbocchi: ricerca, insegnamento, servizi socio-sanitari, marketing, giornalismo; in Italia manca ancora un albo professionale."]}
def ripasso_finale():
    rows=[("1",ARGOMENTI[0],"Ricercatore e committente, istituti promotori, oggetto, variabili e tre scopi."),
          ("2",ARGOMENTI[1],"Fase ideativa e fase pratica: problema, ipotesi, disegno, dati e risultati."),
          ("3",ARGOMENTI[2],"Metodi qualitativi e quantitativi, osservazione, inchiesta, interviste libere, storie di vita."),
          ("4",ARGOMENTI[3],"Effetto Hawthorne, serendipity, percorso di studi, sbocchi e albo professionale.")]
    def r(t,B):
        im=dark(); header(im,"Ripasso finale","Argomento per argomento"); cur=B.cur(t)
        for i,(n,a_,s_) in enumerate(rows):
            y=290+i*190; ap=rise(t,0.3+0.12*i,0.5); lit=(cur==i+1); done=cur>i+1
            card(im,(110,y,1810,y+170),[P(f"{n} · {a_}",'b',38,BLUEL),P(s_,'r',38,None)],a=ap,lit=lit,fill=WHITE if (lit or done) else (225,232,245),dy=(1-ap)*24,pad=(34,16))
        return im
    return r
# ---- glossario
GLOS=[("Committente","La persona o l'ente che promuove, finanzia e può orientare lo svolgimento della ricerca."),
("Variabili","Gli aspetti o le proprietà che variano nel tempo e nello spazio, qualitative o quantitative."),
("Fase ideativa","Il momento in cui si progetta lo studio prima di raccogliere i dati."),
("Fase empirica","Il vero e proprio lavoro sul campo."),
("Ipotesi multivariata","Un'affermazione da verificare che mette in rapporto due o più variabili."),
("Metodi qualitativi","Analisi approfondite di pochi casi significativi, con tempo e presenza sul campo."),
("Metodi quantitativi","Analisi di ampie quote di popolazione con domande preparate in anticipo, che producono dati numerici e grafici."),
("Osservazione partecipante","Il ricercatore si mescola ai soggetti osservati e ne adotta le abitudini di vita."),
("Effetto Hawthorne","I soggetti osservati modificano il proprio comportamento perché sanno di essere controllati."),
("Serendipity","La capacità di scoprire per puro caso qualcosa di utile durante un'indagine empirica.")]
def glossario():
    def r(t,B):
        im=dark(); header(im,"Glossario","Le parole della lezione"); cur=B.cur(t)
        # elenco laterale + scheda grande della parola corrente
        for i,(w,dfn) in enumerate(GLOS):
            y=270+i*74; lit=(cur==i+1); done=cur>i+1
            ap=rise(t,0.3+0.06*i,0.4)
            d=ImageDraw.Draw(im)
            fill=A(WHITE,0.95*ap) if lit else A((60,84,140),0.9*ap)
            d.rounded_rectangle((110,y,720,y+60),14,fill=fill,outline=A(YEL if lit else (120,140,190),ap),width=5 if lit else 2)
            d.text((136,y+30),w,font=F('b',30),fill=A(NIGHT if lit else (225,232,245),ap),anchor='lm')
        if cur>=1 and cur<=len(GLOS):
            w,dfn=GLOS[cur-1]; ap=rise(t,B.T(cur),0.4)
            card(im,(780,300,1810,780),[P(w,'t',64,BLUEL),P(dfn,'r',46,None)],a=ap,lit=True,dy=(1-ap)*24,pad=(44,36))
        return im
    return r
def quiz_card(n,title):
    def r(t,B=None):
        im=dark(); d=ImageDraw.Draw(im); a=ease(t/0.5)
        d.text((960,250),"QUIZ",font=F('t',230),fill=A(YEL,a),anchor='ma')
        text_block(d,160,520,1600,title,'t',64,A(WHITE,a),anchor='m')
        text_block(d,160,760,1600,"5 domande · per continuare serve almeno l'80%",'b',44,A((225,232,245),a),anchor='m')
        return im
    return r
def verifica_card():
    def r(t,B=None):
        im=dark(); d=ImageDraw.Draw(im); a=ease(t/0.5)
        d.text((960,200),"VERIFICA",font=F('t',200),fill=A(YEL,a),anchor='ma')
        d.text((960,420),"DI SBARRAMENTO",font=F('t',110),fill=A(WHITE,a),anchor='ma')
        text_block(d,160,640,1600,"10 domande sul test del professore",'b',50,A((225,232,245),a),anchor='m')
        text_block(d,160,740,1600,"Per continuare serve almeno l'80%",'b',50,A((225,232,245),a),anchor='m')
        return im
    return r
def fine_card():
    def r(t,B=None):
        im=dark(); d=ImageDraw.Draw(im); a=ease(t/0.6)
        d.text((960,360),"Fine della lezione",font=F('t',130),fill=A(WHITE,a),anchor='ma')
        d.text((960,540),TITOLO,font=F('b',58),fill=A(YEL,a),anchor='ma')
        return im
    return r
def compiti_intro():
    def r(t,B=None):
        im=dark(); d=ImageDraw.Draw(im); a=ease(t/0.5)
        d.text((960,330),"COMPITI",font=F('t',250),fill=A(YEL,a),anchor='ma')
        d.text((960,640),"Svolgi e consegna: arrivano al docente",font=F('b',54),fill=A(WHITE,a),anchor='ma')
        return im
    return r
COMPITI=[None,None,None,None]
def compiti_scene(tasks):
    """tasks: 4 testi; beat 1,3,5,7 = testo di ciascun compito, beat 8 = frase finale. Due pagine: compiti 1-2, poi 3-4."""
    def r(t,B):
        im=dark(); cur=B.cur(t)
        page=0 if cur<5 else 1
        header(im,"Compiti",f"Compiti {2*page+1} e {2*page+2} di 4")
        y=250
        for j in (2*page,2*page+1):
            bi=1+2*j; lit=(cur in (bi-1,bi)); done=cur>bi
            ap=rise(t,B.T(2*page*1+ (0 if page==0 else 4)) if False else (0.4 if page==0 else B.T(4)),0.5)
            h=card(im,(110,y,1810,None),[P(f"Compito {j+1}",'b',34,BLUEL),P(tasks[j],'r',38)],a=ap,lit=lit,fill=WHITE,dy=(1-ap)*20,pad=(34,20))
            y+=h+24
        if cur>=8:
            ap=rise(t,B.T(8),0.5)
            card(im,(110,y+10,1810,None),[P("Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.",'b',40)],a=ap,lit=True,fill=(255,247,170),pad=(34,20))
        return im
    return r
