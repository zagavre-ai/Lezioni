def mk(prefix,root,cols,y_root=125,h_root=100,y_head=300,y_list=450,x0=60,fsroot=50,rootw=None,rootx=None,widths=None,gap=20):
    nodes=[];n=len(cols)
    widths=widths or [ (1800-gap*(n-1))//n ]*n
    rw=rootw or 800; rx=rootx if rootx is not None else (1920-rw)//2
    nodes.append(dict(id='root',txt=root,x=rx,y=y_root,w=rw,h=h_root,col='root',fs=fsroot))
    x=x0
    for i,(head,items,ch,cl) in enumerate(cols):
        w=widths[i]
        nodes.append(dict(id=f'h{i}',txt=head,x=x,y=y_head,w=w,h=110,col=ch,parent='root',fs=36))
        nodes.append(dict(id=f'l{i}',txt=items,x=x,y=y_list,w=w,col=cl,parent=f'h{i}',lst=True))
        x+=w+gap
    return nodes
MAPS={}
MAPS[1]=("Come si vestivano i Longobardi?",mk(1,"I Longobardi",[
 ("Storia e società",["Invasione dell'Italia nel 568","Re Alboino","Capitale: Pavia","Conversione con Teodolinda","Fine del regno con Carlo Magno"],'kw','date'),
 ("Costume maschile comune",["Tunica in lana o lino","Brache","Tibialia (fasce per gambe)","Mantello con fibula","Hosis e tubrugos","Capelli lunghi e barba folta"],'kw','ex'),
 ("Costume femminile comune",["Subucula ricamata","Crocina in pelliccia","Fascia per il seno","Velo per donne sposate","Capelli sciolti o intrecciati"],'kw','ex'),
 ("Guerriero exercitalis",["Elmo con nasale e guardanuca","Corazza a lamelle","Scudo con umbone","Scramasax","Spada e speroni"],'kw','ex')],rootw=700),
 ['come','storia e società','invasione','costume maschile','tunica in lana','costume femminile','subucula','guerriero exercitalis','elmo con nasale'])
MAPS[2]=("Com'era il costume dei Carolingi?",mk(2,"I Carolingi",[
 ("Società",["Impero di Carlo Magno","Incoronazione nell'800","Organizzazione feudale","Province governate dai conti"],'kw','date'),
 ("Abbigliamento maschile franco",["Casacca con cintura","Brache di lino","Gambali di cuoio","Mantello con cappuccio","Nobili con camisia glizina e zanche"],'kw','ex'),
 ("Carlo Magno",["Camicia e brache di lino","Tunica stretta","Corpetto di pelle","Mantello gallico","Nelle cerimonie: clamide e diadema d'oro"],'kw','ex'),
 ("Abbigliamento del papa",["Camice","Dalmatica minore e maggiore","Pianeta","Pallio"],'kw','ex'),
 ("Abbigliamento femminile franco",["Due tuniche sovrapposte","Palla con fibula","Stola con cintura","Clavi, patagi e orbiculi","Velo per le spose"],'kw','ex')],widths=[345]*5,gap=18,x0=60,rootw=600),
 ['come','società','impero','abbigliamento maschile','casacca','carlo magno camicia','camicia','abbigliamento del papa','camice','abbigliamento femminile','due tuniche'])
MAPS[3]=("Com'erano la corte carolingia e i costumi di rappresentanza?",mk(3,"Corte carolingia e costume di rappresentanza",[
 ("Equipaggiamento militare",["Elmo di ferro","Brunìa in pelle con scaglie metalliche","Scudo con umbone","Lancia","Calzari in pelle"],'kw','ex'),
 ("Abiti di corte",["#Dignitario","Cappa porpora","Tunica ricamata","Corona","#Donna nobile","Tunica in broccato","Tunica inferiore in seta","Velo leggero","Corona"],'kw','ex'),
 ("Abbigliamento religioso",["Monaca: due tuniche e mantello","Badessa: vesti eleganti e veli","Vedova: tunica semplicissima di penitenza"],'kw','ex')],rootw=1200,gap=30,widths=[580]*3,y_root=130,h_root=110,y_head=310,y_list=460),
 ['come','equipaggiamento militare','elmo di ferro','abiti di corte','dignitario','abbigliamento religioso','monaca'])
MAPS[4]=("Com'era il costume della dinastia ottoniana nel X secolo?",mk(4,"Dinastia ottoniana e costume del X secolo",[
 ("Società",["Ducato di Sassonia","Rinascita culturale X-XI secolo","Crescita del ruolo dei vescovi","Sviluppo dei commerci"],'kw','date'),
 ("Abbigliamento del X secolo",["Pallio molto diffuso","Mantelli foderati di pelliccia","Tuniche lunghe","Differenze tra Occidente e Costantinopoli nelle maniche"],'kw','ex'),
 ("Costume religioso",["Dalmatica","Casula (pianeta)","Scapolare con cappuccio","Manipolo"],'kw','ex'),
 ("Costumi imperiali",["#Ottone II","Clamide porpora","Tunica in seta","Corona","#Ottone III","Clamide verde","Tunica porpora e oro","Scettro","#Donne di corte","Tunica violetta","Sopravveste ricamata","Palla","Velo lungo"],'kw','ex')],rootw=1100,widths=[430]*4,gap=26,y_root=120,h_root=110,y_head=270,y_list=410),
 ['come','società','ducato','abbigliamento del decimo','pallio','costume religioso','dalmatica','costumi imperiali','ottone secondo'])
MAPS[5]=("Che influenza ha il Medioevo sulla moda di oggi?",mk(5,"Moda contemporanea e influenze medievali",[
 ("Influenze strutturali",["#Armature medievali","Ispirano i miniabiti metallici di Paco Rabanne","#Penulae","Modello per capi dai tagli geometrici essenziali"],'kw','ex'),
 ("Reinterpretazioni moderne",["Forme svasate","Tagli asimmetrici","#Colori storici:","giallo","verde","rosso","lilla"],'kw','cons')],rootw=1100,widths=[820,820],gap=60,x0=140,y_root=150,h_root=130,y_head=360,y_list=520),
 ['come','influenze strutturali','armature','reinterpretazioni moderne','forme svasate'])
def mapf():
    cols=[("I Longobardi","kw"),("I Carolingi","kw"),("Corte carolingia e costume di rappresentanza","kw"),("Dinastia ottoniana e costume del X secolo","kw"),("Moda contemporanea e influenze medievali","kw")]
    nodes=[dict(id='root',txt="Il costume alto medievale",x=560,y=250,w=800,h=130,col='root',fs=52)]
    x=60
    for i,(t,c) in enumerate(cols):
        nodes.append(dict(id=f'h{i}',txt=t,x=x,y=560,w=340,h=190,col=c,parent='root',fs=36)); x+=340+25
    return nodes
MAPF=("La mappa della lezione",mapf(),['la mappa','i longobardi','i carolingi','corte carolingia','dinastia ottoniana','moda contemporanea'])
