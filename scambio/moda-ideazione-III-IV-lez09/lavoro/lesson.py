import json,os,sys,subprocess,html
sys.path.insert(0,'/work/build')
import lesson_data as L, voices as V, scenes as SC, pages
from engine import *
P=pages.PAGE
LEAD=0.9
OUT='/work/clips'; os.makedirs(OUT,exist_ok=True)
SND='/home/user/Lezioni/kit/suoni'
H=html.escape
def vsc(spec_fn,name,vname,lead=LEAD,coda=1.2,**kw):
    pass
JOBS=[]   # (html,dur,events,out,opts)
CLIPS={}  # nome -> dict(video, dur, voice, lead, jingle)
def add(name,res,voice=None,lead=0.0,jingle=None,jt=0.0,jvol=1.0):
    h,dur,ev=res
    out=f'{OUT}/{name}.mp4'
    JOBS.append((h,dur,ev,out,{'pre':0.8,'post':1.3}))
    CLIPS[name]=dict(video=out,dur=dur,voice=voice,lead=lead,jingle=jingle,jt=jt,jvol=jvol)
def vtimes(vn,phr,lead=LEAD): return [t+lead for t in V.anchors(vn,phr)]
def build():
    # ---- titoli e quiz ----
    for n,a in enumerate(L.ARG,1):
        add(f'T{n}',SC.title_card(n,H(a[1])),jingle='titolo.wav')
        add(f'Q{n}',SC.quiz_card(n),jingle='quiz.wav',jt=0.5)
    # ---- copertina ----
    d=V.dur('INTRO_COVER')
    its=[LEAD+0.35*d*(i/6)+d*0.30 for i in range(6)]
    its=[LEAD+d*(0.45+0.08*i) for i in range(6)]
    add('COVER',SC.cover('a',LEAD+d+2.0,its),voice='INTRO_COVER',lead=LEAD)
    # intro prof: argomenti in sequenza con la sua voce (tempi dalla trascrizione)
    # frasi: 7.8 'Longobardi'(~9.7) 'Carolingi'(~11.2) 'ottoniana'(~13.0)
    ip=json.load(open('/work/build/intro_times.json')) if os.path.exists('/work/build/intro_times.json') else None
    # ---- inserti ----
    INS={1:('IMG_ORO_LONGOBARDO',"I Longobardi: nomi, luoghi e arte",
        ["<b>Langobardia</b> → Lombardia","<b>Romania</b> → Romagna","<b>568</b>: i Longobardi entrano in Italia con il re Alboino","Circa <b>40.000</b> persone: guerrieri, donne, bambini e bestiame","Capitale: <b>Pavia</b>","<b>Oreficeria</b>: oro, argento, pietre e paste vitree"],
        ['langobardia','romania','cinquecentosessantotto','quarantamila','pavia','oreficeria']),
     2:('IMG_EXERCITALIS',"Il guerriero longobardo: l'exercitalis",
        ["<b>Elmo</b> con guanciali, nasale e guardanuca","<b>Pennacchio</b> decorativo","<b>Corazza</b> di lamelle metalliche sopra una doppia tunica","<b>Scudo</b> rotondo di legno con umbone metallico","<b>Scramasax</b>: coltello a un solo taglio, di grandi dimensioni","<b>Brache</b> aderenti e speroni"],
        ['elmo','pennacchio','corazza','scudo','scramasax','brache']),
     3:('IMG_CARLOMAGNO',"Carlo Magno veste come il popolo",
        ["Caccia sotto la pioggia a <b>Cividale del Friuli</b>","Vesti di seta dei nobili rovinate; <b>pelliccione di castoro</b> intatto","Lusso: <b>30, 60 o 100 talenti</b> contro un solo soldo","<b>Legge suntuaria</b>: valore delle stoffe per ogni rango sociale","<b>Camicia e brache di lino</b>, tunica con fascia di seta e oro","<b>Sago veneto</b>: mantello di lana gallico"],
        ['aneddoto','robusto','talenti','suntuaria','camicia','sago']),
     4:('IMG_CORTE',"Com'era vestita la corte carolingia",
        ["<b>Dignitario</b>: cappa di lana porpora con borchia preziosa","Tunica <b>giallo oro</b> ricamata sui bordi","Calze <b>tibialia</b> con corregge incrociate","<b>Corona</b> con oro e rubini","<b>Dama nobile</b>: tunica in broccato di seta a losanghe giallo oro","<b>Velo</b> di seta leggerissimo fermato da una corona pesante"],
        ['dignitario','giallo','tibialia','cintura','dama','velo']),
     5:('IMG_SETA',"La seta di Costantinopoli",
        ["<b>Seta</b> importata da Costantinopoli","<b>Mitata</b>: alloggi per un massimo di 3 mesi","Pena: <b>rasatura della barba</b> o fustigazione","Sete <b>porpora</b> riservate alla corte bizantina","<b>Italia</b>: maniche strette e lisce","<b>Costantinopoli</b>: maniche ampie e vaporose"],
        ['costantinopoli','mitata','rasatura','porpora','in italia','a costantinopoli']),
     6:('IMG_FIGURINO_MODERNO',"Dal Medioevo alla moda di oggi",
        ["<b>Fregi di Cividale del Friuli</b>: sei sante martiri con le penulae","Linee essenziali e <b>drappeggi puri</b>","Miniabiti metallici di <b>Paco Rabanne</b>","<b>Figurini</b> e cartelle colori: giallo, verde, rosso, lilla","Tagli <b>svasati e asimmetrici</b>"],
        ['fregi','pulizia','rabanne','figurini','svasati'])}
    for n,(img,tit,co,anc) in INS.items():
        vn=f'IN{n}'; d=V.dur(vn); a=vtimes(vn,anc)
        add(f'IN{n}',SC.insert(n,img,H(tit),co,a,vn,P[vn],LEAD+d+1.5),voice=vn,lead=LEAD)
    # ---- pillole ----
    PIL={1:("I Longobardi",["Entrano in Italia nel <b>568</b> con il re Alboino","La capitale è <b>Pavia</b>","Teodolinda e papa Gregorio Magno portano alla conversione al cattolicesimo","Il regno finisce con <b>Carlo Magno</b>","L'arte unisce elementi barbarici e latini: nodi, intrecci e nastri"],["entrano","la capitale","teodolinda","il regno","larte"]),
     2:("L'abbigliamento dei Longobardi",["<b>Uomo</b>: tunica, brache con tibialia (fasce per le gambe), mantello con fibula","<b>Donna</b>: subucula di lino, crocina di pelliccia, velo se sposata","Uomini: nuca rasata e barba lunga. Fanciulle: capelli sciolti con un nastro","<b>Exercitalis</b>: elmo, corazza di lamelle, scudo con umbone, scramasax","Le lamelle ispirano i miniabiti di <b>Paco Rabanne</b>"],["luomo","la donna","gli uomini","il guerriero","le lamelle"]),
     3:("Carlo Magno e i Franchi",["Natale dell'anno <b>800</b>: il papa Leone III incorona Carlo Magno imperatore","Una <b>legge suntuaria</b> limita il lusso delle stoffe","Carlo Magno veste con semplicità: camicia e brache di lino, <b>sago veneto</b>","I nobili usano il <b>glizzum</b>, un lino trasparente","Il papa indossa camice, dalmatica, pianeta e <b>pallio</b>"],["nella notte","una legge","carlo magno veste","i nobili","il papa"]),
     4:("Soldato, corte e donne",["<b>Soldato</b>: elmo di ferro, brunìa, scudo con umbone, lancia","<b>Dignitario</b>: cappa di lana porpora, tunica giallo oro, corona","<b>Dama nobile</b>: tunica di broccato di seta, velo leggerissimo","Monaca, vedova, sapienza, badessa: il costume femminile resta stabile, con lunghi mantelli e tuniche sovrapposte"],["il soldato","il dignitario","la dama","monaca"]),
     5:("Gli Ottoni",["Dopo l'<b>incastellamento</b>, i duchi di Sassonia danno vita alla dinastia degli Ottoni","<b>Rinascita ottoniana</b>: crescono i vescovi e i commerci","Il <b>pallio</b> è il capo comune a laici ed ecclesiastici","Maniche strette in Italia, ampie a Costantinopoli","La seta arriva da Costantinopoli: i commercianti risiedono nei <b>mitata</b>","Ottone II: clamide di seta porpora. Ottone III: clamide verde, scettro con globo"],["dopo","è la","il pallio","in italia","la seta","ottone secondo"]),
     6:("Dal Medioevo alla moda di oggi",["<b>Fregi di Cividale del Friuli</b>: sei sante martiri con le penulae","Linee essenziali e drappeggi puri ispirano i designer","Le armature a lamelle tornano nei miniabiti di <b>Paco Rabanne</b>","Figurini e cartelle colori: giallo, verde, rosso, lilla","Tagli <b>svasati</b> e asimmetrici"],["i fregi","linee","le armature","figurini","i tagli"])}
    for n,(tit,lines,anc) in PIL.items():
        vn=f'R{n}'; d=V.dur(vn); a=vtimes(vn,anc,lead=1.2)
        add(vn,SC.pill(n,H(tit),lines,a,vn,P[vn],1.2+d+1.5),voice=vn,lead=1.2,jingle='repaso.wav',jvol=0.45)
    # ---- mappe ----
    from maps_data import MAPS
    for n,(title,nodes,anc) in MAPS.items():
        vn=f'M{n}'; d=V.dur(vn); a=vtimes(vn,anc); dur=LEAD+d+4.0
        add(vn,SC.mapscene(vn,H(title),nodes,a,P[vn],dur,coda=4.0),voice=vn,lead=LEAD)
    # ---- glossario ----
    GL=[("Exercitalis","il guerriero longobardo."),("Scramasax","coltello a un solo taglio, di grandi dimensioni, appeso alla cintura."),("Fibula","il fermaglio che chiude il mantello sulla spalla."),("Tibialia","fasce che coprono le gambe."),("Hosis e tubrugos","calzature di stile romano e calze di lana."),("Subucula","camicia di lino ampia, ricamata e plissettata."),("Crocina","sopravveste di pelliccia per i climi freddi."),("Legge suntuaria","definisce il valore delle stoffe consentite a ciascun rango sociale."),("Glizzum","lino trasparente per la camicia intima dei nobili franchi."),("Brunìa","corazza di pelle rivestita di scaglie metalliche."),("Pallio","il capo comune a laici ed ecclesiastici nel X secolo."),("Mitata","alloggi dove i commercianti di seta potevano restare al massimo 3 mesi.")]
    ga=vtimes('GL',['exercitalis','scramasax','fibula','tibialia','hosis','subucula','crocina','legge suntuaria','glizzum','brunia','pallio','mitata'])
    add('GL',SC.gloss(GL,ga,P['GL'],LEAD+V.dur('GL')+1.5),voice='GL',lead=LEAD)
    # ---- ripasso finale ----
    RB=[("I Longobardi","Entrano in Italia nel 568 con il re Alboino; capitale Pavia; arte con elementi barbarici e latini."),("L'abbigliamento longobardo","Tunica, brache, subucula e crocina; l'exercitalis ha elmo, corazza a lamelle, scudo con umbone e scramasax."),("Carlo Magno e i Carolingi","Imperatore nell'anno 800; veste con semplicità; legge suntuaria; abiti della Chiesa: dalmatica, pianeta, pallio."),("Soldato, corte e donne","Soldato con brunìa; dignitario con cappa porpora; dama con tunica di broccato."),("Gli Ottoni","Rinascita culturale nel X secolo, commerci in crescita, seta da Costantinopoli."),("Dal Medioevo alla moda di oggi","Armature a lamelle, penulae, tagli svasati e asimmetrici; giallo, verde, rosso, lilla.")]
    ra=vtimes('RF',['i longobardi','nel costume','con i carolingi','alla corte','con gli ottoni','infine'])
    add('RF',SC.ripasso(RB,ra,P['RF'],LEAD+V.dur('RF')+1.5),voice='RF',lead=LEAD,jingle='repaso.wav',jvol=0.4)
    # ---- verifica e compiti ----
    add('VER',SC.block_card('VER','VERIFICA DI SBARRAMENTO','Verifica finale',"7 domande · per superarla serve almeno l'80%",4.6),jingle='quiz.wav',jt=0.5)
    add('CINTRO',SC.block_card('CINTRO','DA SVOLGERE A CASA','Compiti',"Le domande del docente, una alla volta",3.5),jingle='titolo.wav')
    QS=["Quali erano le caratteristiche principali dell'abbigliamento longobardo (sia maschile che femminile) e in che modo l'equipaggiamento militare dell'exercitalis ha ispirato la moda contemporanea?","Quali differenze sociali e suntuarie emergevano nell'abbigliamento durante l'impero di Carlo Magno tra la nobiltà (che tendeva a ostentare tessuti orientali) e la vita sobria del sovrano?","Come si componeva l'abbigliamento femminile e maschile della popolazione franca, e quali acconciature o segni distintivi caratterizzavano i nobili e le donne sposate?","Quali elementi strutturali e simbolici definivano l'abbigliamento di corte dei sovrani della dinastia ottoniana (come Ottone II e Ottone III) nei codici e nelle testimonianze visive dell'epoca?","In che modo la tradizione bizantina continuò a sopravvivere e a influenzare l'estetica e la produzione tessile e artistica nell'Alto Medioevo, come evidenziato nei fregi di Cividale del Friuli?","Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."]
    ca=vtimes('COMPITI',['quali erano','quali differenze','come si componeva','quali elementi','in che modo','svolgi'])
    add('COMPITI',SC.compiti([H(q) for q in QS],ca,P['COMPITI'],LEAD+V.dur('COMPITI')+2.0),voice='COMPITI',lead=LEAD)
    # mappa finale
    from maps_data import MAPF
    title,nodes,anc=MAPF; a=vtimes('MF',anc); add('MF',SC.mapscene('MF',H(title),nodes,a,P['MF'],LEAD+V.dur('MF')+4.0,coda=4.0),voice='MF',lead=LEAD)
if __name__=='__main__':
    build()
    only=sys.argv[1:]
    jobs=[j for j in JOBS if not only or os.path.basename(j[3])[:-4] in only]
    json.dump(CLIPS,open(f'{OUT}/clips.json','w'),indent=1)
    render_many(jobs,procs=int(os.environ.get('PROCS','2')))
    print('render ok')
