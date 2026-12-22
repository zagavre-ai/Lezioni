import sys,os,json,subprocess
sys.path.insert(0,'/home/user/w/b')
from make_pieces import *
from slides_def import PG
import numeri_it
FORCE=set(sys.argv[1:])
def need(p,k): return k in FORCE or 'ALL' in FORCE or not os.path.exists(p)
ARG=["Le radici storiche","L'ambito economico","L'ambito politico e culturale","Luci e ombre e crisi ambientale","Pace, incertezza e futuro"]
TIT=[(["Le radici storiche","della globalizzazione"],108,"Marx ed Engels · Quattro fattori · Internet"),
 (["L'ambito","economico"],128,"Commercio · Produzione · Finanza"),
 (["L'ambito politico","e culturale"],108,"ONU e ONG · McDonaldizzazione · Glocalizzazione"),
 (["Luci e ombre","e crisi ambientale"],108,"Disuguaglianze · Gas serra · Agenda 2030"),
 (["Pace, incertezza","e tendenze future"],108,"Vita liquida · Complottismo · Deglobalizzazione")]
AP={1:("Dalle radici ai quattro fattori",[("1848","Marx ed Engels: la borghesia sfrutta il mercato mondiale e crea un'interdipendenza universale.","Già nel milleottocentoquarantotto"),("Fine dei due blocchi","Stati Uniti e Unione Sovietica: la divisione del mondo finisce.","la fine del mondo diviso in due blocchi"),("Terza rivoluzione industriale","Elettronica e informatica.","la terza rivoluzione industriale"),("1995: il WTO","Nasce l'Organizzazione Mondiale del Commercio (World Trade Organization).","la nascita, nel millenovecentonovantacinque"),("Trasporti e telecomunicazioni","Telefonia mobile, internet e satelliti accorciano le distanze.","l'evoluzione dei trasporti e delle telecomunicazioni")]),
2:("Commercio, produzione, finanza",[("Commercio","Cadono le barriere doganali; l'e-commerce offre scelta illimitata, ma omologa i consumi.","Nel commercio cadono"),("Produzione","Multinazionali e catene globali del valore: ogni fase in un luogo diverso.","Nella produzione dominano"),("Delocalizzazione","Dove il lavoro costa meno, le tasse sono più leggere e la logistica è favorevole.","Con la delocalizzazione le fasi"),("Finanza","Borse e mercati virtuali: la speculazione guadagna sulle variazioni di prezzo.","Poi c'è la finanza"),("Bolla speculativa","Quando scoppia i prezzi crollano: Wall Street 1929, crisi del 2008.","Può nascere una bolla")]),
3:("Politica e cultura",[("Spazio pubblico transnazionale","Salute, pace, migranti, povertà e diritti umani superano i singoli Stati.","In politica nasce uno spazio"),("ONU e agenzie","ONU, cioè Organizzazione delle Nazioni Unite (1945). OMS: sanità. FAO: alimentazione e agricoltura. UNICEF: infanzia. UNESCO: educazione, scienza e cultura.","prima fra tutte l'ONU"),("ONG","Organizzazioni non governative: enti privati come Greenpeace, Amnesty International, Emergency.","Accanto operano le ONG"),("McDonaldizzazione e glocalizzazione","Ritzer: standardizzare. Robertson: il globale si mescola al locale.","In cultura, George Ritzer"),("Policentrismo culturale","Manga e anime, K-pop, serie europee.","E oggi c'è un nuovo policentrismo")]),
4:("Luci, ombre e ambiente",[("Luci","Redditi globali in crescita e mercati emergenti: Cina, India, Brasile.","Le luci:"),("Ombre","Divario tra ricchi e poveri, precarietà, sfruttamento, caporalato.","Le ombre:"),("Crisi ambientale","Risorse in esaurimento e gas serra: riscaldamento globale.","C'è poi la crisi ambientale"),("Le risposte","Fridays for Future, Summit della Terra (1992), Agenda 2030, Green Economy.","Le risposte:"),("Sharing mobility","Auto, bici, scooter e monopattini condivisi.","la Green Economy e la sharing mobility")]),
5:("Pace e incertezza",[("Commercio e pace?","Bastiat: dove non passano le merci, passeranno gli eserciti.","Il commercio garantisce la pace"),("Arma di ricatto","Russia e Ucraina: la minaccia sulle forniture di gas e grano.","Ma l'interdipendenza è diventata"),("Nuove guerre","Droni, intelligenza artificiale, cyberattacchi, troll farm.","E i conflitti hanno nuove forme"),("Vita liquida","Bauman: strutture, lavoro, legami e identità perdono consistenza.","Il cittadino prova smarrimento"),("Deglobalizzazione","Sovranismo, protezionismo, reshoring, friendshoring: dall'efficienza alla resilienza.","E avanza la deglobalizzazione")])}
GL=[("Globalizzazione","Insieme di processi storico-sociali che accorciano le distanze."),("Interdipendenza","I paesi dipendono gli uni dagli altri."),("Delocalizzazione","Spostare parte della produzione in paesi più vantaggiosi."),("Catene globali del valore","La produzione divisa in fasi, in luoghi diversi."),("Bolla speculativa","Aumento ingiustificato del prezzo di un titolo, che può finire in un crollo."),("ONG","Organizzazione non governativa: ente privato di aiuto umanitario."),("Glocalizzazione","Il globale che si mescola al locale."),("Vita liquida","Società in cui tutto perde consistenza."),("Reshoring","Riportare la produzione in patria."),("Friendshoring","Spostare la produzione in paesi alleati.")]
GLP=["Globalizzazione:","Interdipendenza:","Delocalizzazione:","Catene globali del valore:","Bolla speculativa:","ONG, cioè","Glocalizzazione:","Vita liquida:","Reshoring:","Friendshoring:"]
CO=["Definisci il concetto di globalizzazione e ricostruisci le sue radici storiche e i fattori chiave che ne hanno favorito lo sviluppo nel XX secolo, illustrando poi le principali trasformazioni in ambito economico e finanziario (liberalizzazione degli scambi, imprese multinazionali, catene globali del valore, delocalizzazione e rischi legati alla speculazione finanziaria).",
"Analizza le dimensioni politica e culturale della globalizzazione, distinguendo tra organizzazioni internazionali intergovernative e Organizzazioni Non Governative (ONG), e spiegando i concetti di McDonaldizzazione del mondo (George Ritzer), glocalizzazione (Roland Robertson) e nuovo policentrismo culturale.",
"Esamina le \u201cluci e ombre\u201d della globalizzazione in ambito economico e sociale e descrivi le principali sfide legate alla crisi ambientale, indicando le risposte offerte dall'attivismo giovanile, dalle conferenze internazionali e dai programmi di sviluppo sostenibile come l'Agenda 2030 e la Green Economy.",
"Illustra i fattori di precarietà della pace e le nuove forme di conflitto nel mondo contemporaneo, analizzando infine il senso di incertezza del cittadino nella \u201cvita liquida\u201d teorizzata da Zygmunt Bauman, il fenomeno del complottismo e le recenti spinte verso la deglobalizzazione (sovranismo, reshoring, friendshoring e resilienza locale).",
"Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."]
SEQ=[]   # (nome pezzo, file mp4, durata)
def add(n,f): SEQ.append((n,f,dur(f)))
def blue(n,spec,fps,parts):
    f=OUT+f'K_{n}.mp4'
    if need(f,n):
        tmp=OUT+f'K_{n}_v.mp4'; rf.render_many([(spec,tmp,fps)]); mux(tmp,parts,spec['dur'],f); os.remove(tmp)
    add(n,f)
def anim_piece(n,fn,d,parts):
    f=OUT+f'K_{n}.mp4'
    if need(f,n):
        tmp=OUT+f'K_{n}_v.mp4'; fn(tmp); mux(tmp,parts,d,f); os.remove(tmp)
    add(n,f)
if __name__=='__main__':
    # sigla
    add('SIGLA','/home/user/w/sm/scambio/mazzotti/sigle/Sigla_Scienze_umane_15s.mp4')
    # copertina con voce di benvenuto (senza riquadro)
    v,vd=voce('COPERTINA'); d=0.6+vd+1.1
    f=OUT+'K_COVER.mp4'
    if need(f,'COVER'):
        tmp=OUT+'K_COVER_v.mp4'; sh(['ffmpeg','-y','-loglevel','error','-framerate','30','-loop','1','-i',SL+'cover_nobox.png','-t',f'{d:.3f}','-vf','zoompan=z=\'1+0.00025*on\':d=1:s=1920x1080:fps=30,format=yuv420p','-c:v','libx264','-crf','16','-preset','veryfast',tmp]); mux(tmp,[(v,0.6,0)],d,f); os.remove(tmp)
    add('COVER',f)
    add('INTRO',OUT+'P_INTRO.mp4')
    v,vd=voce('ARGOMENTI'); d=0.6+vd+1.1
    ph=["Primo","Secondo","Terzo","Quarto","Quinto"]
    tm=tempi('ARGOMENTI',[f"{p}:" for p in ph],vd,0.6)
    steps=[(f"{ARG[i]}","") for i in range(5)]
    anim_piece('ARGOMENTI',lambda o:anim.approf("Gli argomenti di oggi",[(a,"") for a,_ in steps],tm,d,o,1,kick="Gli argomenti"),d,[(v,0.6,0)])
    pgc=0
    for i in range(1,6):
        l,fs,ex=TIT[i-1]
        blue(f'T{i}',{"type":"title","num":f"{i:02d}","total":5,"lines":l,"ex":ex,"fs":fs,"lineY":720,"dur":3.4},15,[(SU+'titolo.wav',0.15,-6)])
        add(f'P{i}',OUT+f'P_T{i}.mp4')
        ttl,st=AP[i];v,vd=voce(f'A{i}_APPROF');d=0.5+vd+1.1
        tm=tempi(f'A{i}_APPROF',[x[2] for x in st],vd,0.5)
        anim_piece(f'AP{i}',lambda o:anim.approf(ttl,[(a,b) for a,b,_ in st],tm,d,o,PG[f'AP{i}']),d,[(v,0.5,0)])
        if i==1:
            v,vd=voce('M1');d=0.6+vd+4.0   # la mappa intera resta ferma 4 s
            ph=["LA GLOBALIZZAZIONE","un insieme","le trasformazioni","la fine della contrapposizione","la terza","l'evoluzione dei trasporti"]
            t=tempi('M1',["Che cos'è la globalizzazione","Ha come presupposti","le trasformazioni economiche","la fine della contrapposizione","la terza Rivoluzione","l'evoluzione dei trasporti"],vd,0.6)
            # c, d, p1..p4: il concetto centrale con la domanda, la definizione subito dopo, poi i presupposti
            ids=['c','d','p1','p2','p3','p4']
            t=[0.6,t[0]+4.0 if False else 0.6+vd*0.22]+t[2:]
            tt=[x for x in t]
            tm_={k:(tt[j],(tt[j+1] if j+1<len(tt) else 0.6+vd)) for j,k in enumerate(ids)}
            anim_piece('MAP1',lambda o:mappe.m1(tm_,d,o,PG['MAP1']),d,[(v,0.6,0),(SU+'repaso.wav',0.6+vd+0.1,-10)])
        v,vd=voce(f'R{i}');d=0.9+vd+1.0
        tx=TXT[f'R{i}'].replace('Ripasso. ','')
        fr=[s for s in re.split(r'(?<=[.!?])\s+',tx) if s]; ph=tempi(f'R{i}',[x for x in fr],vd,0.9)
        caps=[[ph[j],(ph[j+1] if j+1<len(ph) else 0.9+vd+0.3),fr[j]] for j in range(len(fr))]
        blue(f'R{i}',{"type":"repaso","kicker":"Pillola di scienze umane","big":"RIPASSO","topic":ARG[i-1],"caps":caps,"dur":d},15,[(SU+'repaso.wav',0.0,-8),(v,0.9,0)])
        blue(f'Q{i}',{"type":"quiz","act":f"Quiz {i}","tfs":64,"topic":ARG[i-1],"pts":"5 domande · per continuare almeno l'80%","dur":5.0},15,[(SU+'quiz.wav',0.5,-6)])
    # glossario
    v,vd=voce('GLOSSARIO');d=0.5+vd+1.1; t=tempi('GLOSSARIO',GLP,vd,0.5)
    anim_piece('GLOSS',lambda o:anim.glossario(GL,t,d,o,PG['GLOSS']),d,[(v,0.5,0)])
    v,vd=voce('RF');d=0.9+vd+1.5
    blue('RF',{"type":"final","kicker":"Scienze umane","l1":"RIEPILOGO","l2":"FINALE","items":[[a,''] for a in ARG],"sub":"Ripassiamo insieme ciò che abbiamo imparato.","dur":d},15,[(SU+'repaso.wav',0.0,-8),(v,0.9,0)])
    v,vd=voce('M2');d=0.6+vd+4.0
    t=tempi('M2',["Quali sono le principali dimensioni","La globalizzazione è economica","Quella economica","Quella politica","Quella culturale","Presenta vantaggi","E aspetti critici","perché agevola","perché genera"],vd,0.6)
    # nodi: c, e, po, cu, va, cr, e2, p2, c2, v2, k2
    ids=['c','e','po','cu','va','cr','e2','p2','c2','v2','k2']
    tt=[0.6,t[1],t[1]+(t[2]-t[1])*.35,t[1]+(t[2]-t[1])*.7,t[5],t[6],t[2],t[3],t[4],t[7],t[8]]
    order=sorted(range(len(ids)),key=lambda j:tt[j]); tm_={}
    for r,j in enumerate(order): tm_[ids[j]]=(tt[j],(tt[order[r+1]] if r+1<len(order) else 0.6+vd))
    anim_piece('MAP2',lambda o:mappe.m2(tm_,d,o,PG['MAP2']),d,[(v,0.6,0),(SU+'repaso.wav',0.6+vd+0.1,-10)])
    blue('VER',{"type":"quiz","act":"Verifica finale","kick":"Verifica di sbarramento","tfs":64,"topic":"La società globale e il suo futuro","pts":"10 domande · per continuare almeno l'80%","dur":5.0},15,[(SU+'quiz.wav',0.5,-6)])
    add('FIN','/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
    blue('CINTRO',{"type":"quiz","act":"Compiti","kick":"Compiti del docente","hint":"Leggi i compiti e svolgili qui sotto","tfs":84,"topic":"I compiti del docente","pts":"Svolgili e premi Consegna","dur":3.5},15,[(SU+'titolo.wav',0.1,-6)])
    v,vd=voce('COMPITI');v2,vd2=voce('COMPITI_FINE');d=0.6+vd+0.6+vd2+1.5
    t=tempi('COMPITI',["Compito uno","Compito due","Compito tre","Compito quattro"],vd,0.6)+[0.6+vd+0.6]
    anim_piece('COMPITI',lambda o:anim.compiti(CO,t,d,o,PG['COMPITI']),d,[(v,0.6,0),(v2,0.6+vd+0.6,0)])
    json.dump({'seq':SEQ,'placeholder':PLACEHOLDER},open(OUT+'seq.json','w'),indent=1)
    print('pezzi',len(SEQ),'placeholder',PLACEHOLDER)
