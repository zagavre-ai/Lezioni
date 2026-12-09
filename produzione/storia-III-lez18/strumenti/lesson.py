from assemble import *
def _it(p,a,w,e): return dict(p=p,a=a,w=w,e=e)
QZ={1:[_it("Che cos'è la piccola era glaciale?","Un forte calo delle temperature, con più piogge estive",["Un lungo periodo di siccità e di caldo intenso","Un'epidemia che colpisce le grandi città","Una guerra combattuta nell'entroterra tedesco"],"Il brusco calo delle temperature e l'aumento delle piogge estive rovinano i raccolti."),
        _it("Perché i terreni sono impoveriti all'inizio del Seicento?","Perché nel Cinquecento erano stati sfruttati in modo eccessivo",["Perché erano stati abbandonati dai contadini","Perché erano coperti da boschi","Perché erano stati allagati dal mare"],"L'eccessivo sfruttamento agricolo del Cinquecento impoverisce i terreni."),
        _it("Quale conseguenza ha la riduzione del cibo disponibile?","Carestie e un aumento della mortalità",["Un forte aumento delle nascite","Un calo dei prezzi dei cereali","La fine delle guerre"],"Meno cibo significa carestie e più morti."),
        _it("Perché i matrimoni diventano più tardivi?","Per l'incertezza economica, che blocca le nascite",["Perché la Chiesa li vieta","Perché mancano le chiese","Perché le donne vanno in guerra"],"L'incertezza economica spinge a matrimoni tardivi, bloccando le nascite."),
        _it("Quali sono tra i fattori positivi del Seicento?","Nuove potenze globali e la nascita della scienza moderna",["Il ritorno della peste e le guerre continue","Il declino dell'Inghilterra","La fine di ogni carestia"],"Tra i fattori positivi ci sono nuove potenze globali e la nascita della scienza moderna.")],
    2:[_it("Che cosa favorisce la diffusione della peste?","Gli eserciti in movimento e le cattive condizioni igieniche",["Il clima troppo caldo","Il divieto di tutte le processioni","Le nuove colture americane"],"Il movimento degli eserciti e l'igiene precaria delle città accelerano il contagio."),
        _it("Quale grande città perde quasi la metà dei suoi abitanti per la peste?","Milano",["Londra","Napoli","Roma"],"Milano perde quasi la metà dei suoi abitanti."),
        _it("Perché le processioni religiose aumentano i contagi?","Perché riuniscono molte persone vicine tra loro",["Perché vengono fatte di notte","Perché si svolgono solo in campagna","Perché portano i malati fuori dalle città"],"Più gente vicina significa più possibilità di contagio."),
        _it("Che cosa fanno molti proprietari terrieri di fronte alla crisi dei cereali?","Ampliano i pascoli e l'allevamento, più redditizi",["Smettono di coltivare qualsiasi terreno","Coltivano solo grano","Vendono tutte le loro terre ai contadini"],"Il calo della domanda di cereali spinge a diversificare, con più pascolo e allevamento."),
        _it("Che cos'è l'industria a domicilio?","Famiglie contadine che lavorano i tessuti nelle proprie case per conto di mercanti",["Una grande fabbrica gestita dallo Stato","Il commercio dei prodotti caseari","Un monastero che produce stoffe"],"Per integrare i redditi, intere famiglie lavorano i tessuti a casa per conto di mercanti imprenditori.")],
    3:[_it("Quali potenze dominano le rotte oceaniche verso America e Asia?","Province Unite, Inghilterra e Francia",["Spagna, Portogallo e Italia","Germania, Polonia e Russia","Svezia, Danimarca e Turchia"],"Province Unite, Inghilterra e Francia dominano le rotte oceaniche."),
        _it("Perché la Spagna perde la sua centralità?","Per guerre continue, bancarotte e una gestione politica fallimentare",["Per l'espulsione di tutti i nobili","Per un lungo periodo senza guerre","Per un accordo con le Province Unite"],"Guerre, bancarotte e cattiva gestione politica fanno crollare la Spagna."),
        _it("Che cosa pesa sul meridione italiano sotto il dominio spagnolo?","Tasse insostenibili e lo strapotere dei baroni locali",["Una forte immigrazione dalle Americhe","La mancanza di corporazioni cittadine","Una grande crescita dei commerci"],"Le tasse sono insostenibili e i baroni non investono per migliorare la produzione."),
        _it("Perché l'Italia è esclusa dalle nuove rotte oceaniche?","Perché è un paese mediterraneo",["Perché non ha porti","Perché la Chiesa lo vieta","Perché non possiede navi"],"Le nuove ricche rotte sono atlantiche, e l'Italia è mediterranea."),
        _it("Perché i prodotti italiani perdono competitività?","Per i prezzi elevati, difesi dalle vecchie corporazioni cittadine",["Perché sono di qualità peggiore","Perché non esistono più mercanti","Perché le tasse sono state abolite"],"I manufatti italiani costano troppo, perché le corporazioni ne tutelano i prezzi.")],
    4:[_it("Che cosa impongono le istituzioni ecclesiastiche, cattoliche e protestanti?","Rigide norme di comportamento su azioni e coscienze",["La libertà di culto per tutti","L'abolizione dei tribunali","Il divieto di sposarsi"],"Le istituzioni controllano la vita dei fedeli, dalla nascita alla morte."),
        _it("Perché molte famiglie nobili chiudono le figlie nei monasteri di clausura?","Per risparmiare sulle doti e conservare il patrimonio",["Per proteggerle dalla peste","Per farle studiare all'università","Per farle partire per le colonie"],"Il monastero costa meno della dote da dare a un marito."),
        _it("Dove sono costretti a vivere gli ebrei in molti Stati?","Nei ghetti urbani",["Nei monasteri","Nelle campagne","Nelle colonie americane"],"Le misure contro gli ebrei includono l'apertura forzata dei ghetti urbani."),
        _it("Chi sono le principali vittime della caccia alle streghe?","Donne povere, sole o emarginate",["Nobili e mercanti","Soldati e magistrati","Monaci e teologi"],"Le donne povere, sole o emarginate sono accusate di patti con il demonio."),
        _it("Che cos'è il Malleus Maleficarum?","Un libro per riconoscere e punire le presunte streghe",["Un trattato di astronomia","Un testo scritto da Galileo","Un regolamento dei monasteri"],"Il martello dei malefici è un libro inquisitoriale contro le donne accusate di stregoneria.")],
    5:[_it("Su che cosa si basa il metodo scientifico di Galileo?","Osservazione, dati empirici, ipotesi e verifica con un esperimento",["Sull'autorità dei testi antichi","Sulle sacre scritture","Sulle sensazioni e sulle emozioni"],"Si osserva, si raccolgono dati, si formula un'ipotesi e la si verifica."),
        _it("Che cosa scopre Galileo con il cannocchiale?","I monti della Luna, le macchie solari e i satelliti di Giove",["Un nuovo continente","L'origine batterica della peste","Le leggi del moto dei corpi sulla Terra"],"Queste scoperte confermano la teoria eliocentrica."),
        _it("Quale legge formula Isaac Newton nel 1687?","La legge di gravitazione universale",["La legge del dubbio sistematico","La teoria eliocentrica","La legge del metodo sperimentale"],"Una stessa forza spiega la caduta dei corpi sulla Terra e il moto dei pianeti."),
        _it("Che cosa significa «Cogito, ergo sum» per René Descartes?","Penso, dunque sono: la ragione è fonte di ogni verità",["Credo, dunque spero","Osservo, dunque scopro","Obbedisco, dunque esisto"],"Descartes pone la ragione umana come principio di ogni verità."),
        _it("Che cosa sono le accademie?","Associazioni di intellettuali esterne alle università, come i Lincei e la Crusca",["Tribunali dell'Inquisizione","Monasteri di clausura","Compagnie di mercanti"],"Le accademie favoriscono lo scambio scientifico e letterario.")]}
FORCE={'AP5':185,'AP6':217}
def ap_cuts(a,B):
    cuts=[]
    for (v,t) in a['ap']:
        c=[i for i in B['sl'] if SEGS[i]['fine']>=t-0.01 and valid_cut(i)]
        i=FORCE.get(v,c[0]);iv=[x for x in B['iv'] if x[0]<=SEGS[i]['fine']<=x[1]][0]
        to=min(SEGS[i]['fine']+0.35,iv[1])
        cuts.append((v,i,to,fr(o2c(B,to))))
    return cuts
def build_arg(ctx,a,quiz_think=9.0):
    n=a['n'];R_=ctx.rend
    out=f'{OUTD}/p{ctx.part}_titolo{n}.mkv'
    if not os.path.exists(out): titolo_scene(R_,n,a['tit'],out,png=f'{SL}/titolo{n}.png')
    ctx.add(out,'titolo',f'Argomento {n} · {a["tit"]}',n,png=f'{SL}/titolo{n}.png',testo=f'Argomento {n}: {a["tit"]}')
    B=snap(build(a));cam,aud=extract_arg(f'a{n}',B);wins,m=windows(R_,a)
    cuts=ap_cuts(a,B)
    pts={B['iv'][0][0],B['iv'][-1][1]}
    for c,s in a['cards']:
        if s is not None and B['iv'][0][0]<s<B['iv'][-1][1]: pts.add(s)
    for v,i,to,c in cuts: pts.add(to)
    pts=sorted(pts);states=[]
    for p,q in zip(pts,pts[1:]):
        c0=fr(o2c(B,p));c1=fr(o2c(B,q))
        if c1-c0<1/30-1e-6: continue
        k=key_at(a,wins,(p+q)/2)
        if states and states[-1][2]==k: states[-1][1]=c1
        else: states.append([c0,c1,k])
    states[0][0]=0.0;states[-1][1]=fr(B['dur'])
    bounds=[0.0]+[c for _,_,_,c in cuts]+[fr(B['dur'])]
    for pi in range(len(bounds)-1):
        c0,c1=bounds[pi],bounds[pi+1]
        if c1-c0<0.2: 
            if pi<len(cuts): pass
            else: continue
        else:
            sts=[]
            for s0,s1,k in states:
                a0=max(s0,c0);a1=min(s1,c1)
                if a1-a0>=1/30-1e-6:
                    png=f'{SL}/a{n}_{"_".join(map(str,k))}.png';pk=(n,k[0],k[1])
                    if pk not in ctx.pagemap:
                        dp=f'{SL}/a{n}_win_{k[1]}_None.png'
                        pg=ctx.dpage(dp,a['slide'],pk);render_key(R_,a,wins,('win',k[1],None),pg,dp)
                    pg=ctx.pagemap[pk];render_key(R_,a,wins,k,pg,png);sts.append((a0,a1,png))
            sts[0]=(c0,sts[0][1],sts[0][2]);sts[-1]=(sts[-1][0],c1,sts[-1][2])
            out=f'{OUTD}/p{ctx.part}_a{n}_{pi}.mkv'
            if not os.path.exists(out): make_piece(f'a{n}',cam,aud,c0,c1,sts,out)
            ctx.add(out,'prof',f'{a["tit"]} · docente ({pi+1})',n,anim=False)
        if pi<len(cuts):
            v=cuts[pi][0];out=f'{OUTD}/p{ctx.part}_{v}.mkv'
            png=f'{SL}/{v}.png';pg=ctx.dpage(png,f'Approfondimento · {a["tit"]}',(v,))
            if not os.path.exists(out): ap_scene(R_,v,f'Argomento {n} · Approfondimento',a['slide'],out,pg,None,png=png)
            ctx.add(out,'approfondimento',f'Approfondimento {v}',n)
    out=f'{OUTD}/p{ctx.part}_pill{n}.mkv';png=f'{SL}/pill{n}.png'
    if not os.path.exists(out):
        from extras import pillola_unica
        pillola_unica(R_,n,a['tit'],f'PI{n}',out,png=png)
    ctx.add(out,'pillola',f'Ripasso · {a["tit"]}',n,png=png,testo=f'Ripasso · {a["tit"]}')
    q=dict(items=QZ[n]);out=f'{OUTD}/p{ctx.part}_quiz{n}.mkv';png=f'{SL}/quiz{n}.png'
    if not os.path.exists(out): quiz_scene(R_,f'Quiz · {a["tit"]}','',q['items'],out,'Per continuare servono almeno 4 risposte giuste su 5.',png=png,think=quiz_think,seed=n)
    ctx.add(out,'quiz',f'Quiz · {a["tit"]}',n,png=png,testo=f'Quiz · {a["tit"]}')
Ctx.rerender=False
