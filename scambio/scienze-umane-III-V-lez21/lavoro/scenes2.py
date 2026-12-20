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
    it=[dict(k='card',beat=1,box=(110,300,900,630),parts=[P("OTTOCENTO",'b',34,BLUEL),P("Antropologi da tavolino",'t',50),P("Edward Tylor, Lewis Morgan, James Frazer: lavorano su documenti storici, letterari e racconti di viaggiatori.",'r',38)],also=(2,)),
        dict(k='arrow',beat=3,p0=(930,445),p1=(1000,445)),
        dict(k='card',beat=3,box=(1020,300,1810,630),parts=[P("INIZIO NOVECENTO",'b',34,BLUEL),P("La svolta: il contatto diretto",'t',50),P("Franz Boas, Marcel Griaule e soprattutto Bronisław Malinowski.",'r',38)],also=(4,)),
        dict(k='card',beat=4,box=(1020,650,1810,800),parts=[P("Isole Trobriand · prima guerra mondiale: nasce l'osservazione partecipante",'b',36)],fill=(255,247,170)),
        dict(k='card',beat=5,box=(110,810,640,1020),parts=[P("1 · Obiettivo scientifico preciso",'b',38)]),
        dict(k='card',beat=5,box=(660,810,1190,1020),parts=[P("2 · Vita a stretto contatto con la popolazione",'b',38)]),
        dict(k='card',beat=5,box=(1210,810,1810,1020),parts=[P("3 · Metodi adeguati per raccogliere ed elaborare i dati",'b',38)])]
    return board("Approfondimento","Dalla poltrona al campo",it)
def approf2():
    W2=(110,300,940,560);
    def bx(i): c,rw=i%2,i//2; return (110+c*860,310+rw*330,110+c*860+830,310+rw*330+300)
    it=[dict(k='card',beat=2,box=bx(0),parts=[P("OSSERVAZIONE SEMPLICE",'b',34,BLUEL),P("Solo i propri sensi: impressioni annotate in modo libero e personale.",'r',40)]),
        dict(k='card',beat=3,box=bx(1),parts=[P("OSSERVAZIONE ATTREZZATA",'b',34,BLUEL),P("Videocamere, registratori e schede predisposte.",'r',40)]),
        dict(k='card',beat=4,box=bx(2),parts=[P("OSSERVAZIONE ESTERNA",'b',34,BLUEL),P("Ai margini della popolazione, senza interferire: metodo simile a quello dell'etologia.",'r',40)]),
        dict(k='card',beat=5,box=bx(3),parts=[P("OSSERVAZIONE INTERNA O PARTECIPANTE",'b',34,BLUEL),P("La tecnica per eccellenza: si condivide pienamente la vita del gruppo.",'r',40)],also=(6,)),
        dict(k='card',beat=6,box=(110,985,1810,1050),parts=[P("Esempio classico: Margaret Mead nelle isole Samoa",'b',34)],fill=(255,247,170),pad=(30,8))]
    return board("Approfondimento","Quattro modi di osservare",it)
def approf3a():
    it=[dict(k='card',beat=1,box=(110,300,940,640),parts=[P("METODI QUALITATIVI",'b',34,BLUEL),P("Osservazione partecipante, interviste libere, storie di vita, registrazioni visive.",'r',40),P("Descrizioni e analisi dettagliate.",'b',40)]),
        dict(k='card',beat=2,box=(980,300,1810,640),parts=[P("METODI QUANTITATIVI",'b',34,BLUEL),P("Questionari e interviste strutturate per misurare i fenomeni sociali.",'r',40),P("Dati in tabelle e statistiche.",'b',40)]),
        dict(k='card',beat=3,box=(110,660,1810,760),parts=[P("Nelle scienze umane le due strade non si oppongono: si integrano.",'b',40)],fill=(255,247,170),pad=(30,16)),
        dict(k='card',beat=5,box=(110,790,940,1030),parts=[P("PROSPETTIVA OLISTICA",'b',34,BLUEL),P("Cerca la totalità di una cultura.",'r',40)],also=(4,)),
        dict(k='card',beat=6,box=(980,790,1810,1030),parts=[P("PROSPETTIVA SPECIALISTICA",'b',34,BLUEL),P("Analizza temi più circoscritti.",'r',40)])]
    return board("Approfondimento","Due modi di conoscere, che si integrano",it)
def approf3b():
    it=[dict(k='card',beat=1,box=(110,320,780,700),parts=[P("PHOTOVOICE",'b',34,BLUEL),P("Tecnica visiva: la comunità studiata racconta se stessa e il proprio territorio attraverso la fotografia.",'r',40)]),
        dict(k='arrow',beat=2,p0=(800,510),p1=(870,510)),
        dict(k='card',beat=2,box=(890,320,1810,700),parts=[P("IL PROGETTO PERIFERIE · TORINO",'b',34,BLUEL),P("Promosso dal Gruppo Abele: giovani delle periferie esplorano visivamente il proprio territorio e i propri vissuti.",'r',40)],also=(3,)),
        dict(k='card',beat=3,box=(890,720,1810,880),parts=[P("Attività proseguite durante l'isolamento della pandemia di Covid-19, grazie ai dispositivi digitali",'b',34)],fill=(255,247,170),pad=(30,14)),
        dict(k='card',beat=4,box=(110,900,1810,1040),parts=[P("RICERCA-AZIONE · la popolazione non è solo oggetto di studio: partecipa per comprendere e risolvere problemi reali del territorio",'b',36)],pad=(30,14))]
    return board("Approfondimento","Quando la comunità si racconta con le fotografie",it)
def approf4():
    it=[dict(k='card',beat=1,box=(110,300,1000,560),parts=[P("PERCORSO DI STUDI",'b',34,BLUEL),P("Laurea triennale e magistrale in antropologia, settore M-DEA/01, cioè discipline demoetnoantropologiche.",'r',38)],also=(2,)),
        dict(k='card',beat=2,box=(1030,300,1810,560),parts=[P("TRE SETTORI",'b',34,BLUEL),P("Antropologia culturale · etnologia · demologia",'b',40)]),
        dict(k='card',beat=4,box=(110,590,640,830),parts=[P("SVILUPPO",'b',34,BLUEL),P("Nata negli anni Settanta: progetti economici e sociali.",'r',36)],also=(3,)),
        dict(k='card',beat=5,box=(660,590,1190,830),parts=[P("MEDICA",'b',34,BLUEL),P("Rappresentazioni culturali di salute e malattia.",'r',36)]),
        dict(k='card',beat=6,box=(1210,590,1810,830),parts=[P("URBANA",'b',34,BLUEL),P("La vita dentro le città.",'r',36)]),
        dict(k='card',beat=7,box=(110,860,1810,1030),parts=[P("SBOCCHI · cooperazione internazionale, mediazione culturale, musei etnografici, giornalismo scientifico",'b',38)],fill=(255,247,170))]
    return board("Approfondimento","Dal campo alle professioni",it)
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
1:["La ricerca antropologica è una disciplina eclettica: dagli antichi ominidi alla magia.","Il campo d'azione coincide con l'intero pianeta, comunità virtuali comprese.","Il lavoro sul campo è la specificità operativa dell'antropologia.","Con Malinowski nasce l'osservazione partecipante.","Tre pilastri: obiettivo scientifico preciso, vita a stretto contatto con la popolazione, metodi adeguati per raccogliere ed elaborare i dati."],
2:["Strumenti: lingua locale, diari di campo, tavole sinottiche, fotografie e riprese video.","Gli informatori aiutano a capire la cultura locale o fanno da mediatori culturali.","Ogni descrizione è un'interpretazione, mai una realtà «pura».","Tre tappe: fase empirica, fase di interpretazione, fase editoriale.","Lo sguardo da lontano: senso di estraneità, per evitare i pregiudizi della propria cultura."],
3:["Metodi qualitativi: descrizioni dettagliate. Metodi quantitativi: numeri e statistiche.","Approccio olistico: una cultura nella sua totalità. Approccio specialistico: temi circoscritti.","Relativismo culturale: descrivere i comportamenti senza giudizi di valore, nel loro contesto.","La comparazione confronta fenomeni simili in società diverse.","Intervista semistrutturata, photovoice e ricerca-azione: tecniche in cui la comunità partecipa."],
4:["Tre settori accademici (M-DEA/01, cioè discipline demoetnoantropologiche): antropologia culturale, etnologia, demologia.","Nuove specializzazioni: antropologia dello sviluppo, medica, urbana.","Sbocchi: insegnamento, ricerca, cooperazione internazionale, mediazione culturale, musei etnografici.","Servono solide competenze digitali e linguistiche."]}
def ripasso_finale():
    rows=[("1",ARGOMENTI[0],"Disciplina eclettica, lavoro sul campo, osservazione partecipante di Malinowski."),
          ("2",ARGOMENTI[1],"Strumenti, informatori, tre tappe della ricerca e sguardo da lontano."),
          ("3",ARGOMENTI[2],"Qualitativo e quantitativo, olistico e specialistico, relativismo, comparazione, tecniche partecipative."),
          ("4",ARGOMENTI[3],"Tre settori accademici, nuove specializzazioni, sbocchi professionali.")]
    def r(t,B):
        im=dark(); header(im,"Ripasso finale","Argomento per argomento"); cur=B.cur(t)
        for i,(n,a_,s_) in enumerate(rows):
            y=290+i*190; ap=rise(t,0.3+0.12*i,0.5); lit=(cur==i+1); done=cur>i+1
            card(im,(110,y,1810,y+170),[P(f"{n} · {a_}",'b',38,BLUEL),P(s_,'r',38,None)],a=ap,lit=lit,fill=WHITE if (lit or done) else (225,232,245),dy=(1-ap)*24,pad=(34,16))
        return im
    return r
# ---- glossario
GLOS=[("Antropologo da tavolino","Studioso dell'Ottocento che lavorava solo su documenti storici e racconti di viaggiatori."),
("Osservazione partecipante","La tecnica per eccellenza: si condivide pienamente la vita del gruppo studiato."),
("Informatore","Persona del luogo che aiuta il ricercatore a comprendere la cultura locale, o che fa da mediatore culturale."),
("Sguardo da lontano","Senso di estraneità verso ciò che si studia, con il giusto distacco critico."),
("Monografia etnografica","Testo scritto in prima persona che descrive in modo completo e obiettivo la cultura presa in esame."),
("Metodi qualitativi","Offrono descrizioni e analisi dettagliate."),
("Metodi quantitativi","Usano misurazioni numeriche e statistiche."),
("Relativismo culturale","Descrivere i comportamenti di un popolo in modo obiettivo, collegandoli al loro contesto, senza giudizi di valore."),
("Etnocentrismo","La tendenza a considerare la propria cultura superiore e a giudicare le altre in base ad essa."),
("Ricerca-azione","La popolazione partecipa attivamente per comprendere e risolvere problemi reali del territorio.")]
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
