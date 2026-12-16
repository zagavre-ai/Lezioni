import sys,glob
from lesson import *
import make_prof as MP
PART=int(sys.argv[1]); R_=R()
BL={b['nome']:b for b in json.load(open('blocks.json'))}
clips=[];pg=[0]
def P(): pg[0]+=1; return pg[0]
def add(f,d=None,label=''): clips.append(dict(f=f,label=label)); 
def prof(n): 
    for k,(a,b) in enumerate(BL[n]['subs']): 
        f=f'{ROOT}/prof/{n}_{k}.mp4'; clips.append(dict(f=f,label=f'prof {n}.{k}',t0=a,t1=b))
def sigla(final=False):
    src=f'{KIT}/../sigle/Sigla_finale_5s_con_avviso_diritti.mp4' if final else '/home/user/Lezioni/scambio/caputi/sigle/Sigla_Laboratori_enogastronomici_cucina_15s.mp4'
    out=f'{SC}/{"sigla_fin" if final else "sigla"}.mp4'
    if not os.path.exists(out):
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f'scale=1920:1080:flags=lanczos,fps=30,fade=t=in:d=0.3,fade=t=out:st={d-0.3:.2f}:d=0.3,format=yuv420p','-af',f'aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={d-0.3:.2f}:d=0.3','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-sc_threshold','0','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
    clips.append(dict(f=out,label='sigla finale' if final else 'sigla'))
def lst(v,theme,label,title,items,jingle=None,**k):
    f,d=tline(R_,v,v,theme,label,title,items,P(),jingle=jingle,**k); clips.append(dict(f=f,label=v))
def titolo(n): lst(f'T{n}','blue','ARGOMENTO '+str(n),ARG[n],[],jingle='titolo',tail=1.6)
def quizzes(n):
    for i,q in enumerate(QZ[str(n)]):
        f,d=quiz(R_,f'Q{n}_{i+1}',f'Q{n}_{i+1}',LAB[n],q['domanda'],q['opzioni'],q['giusta'],q['spiegazione'],P(),i+1); clips.append(dict(f=f,label=f'quiz {n}.{i+1}'))
def pill(n,items): lst(f'P{n}','blue','RIPASSO','Pillola di ripasso',items,jingle='repaso')
def ins(v): f,d=insert(R_,v,P()); clips.append(dict(f=f,label=v))
PILL={1:[("Il marketing studia","Il <b>marketing</b> studia i bisogni del cliente per costruire l'offerta"),("Le quattro P","Le <b>4P</b>: product, price, place, promotion"),("Le quattro C","Le <b>4C</b> mettono al centro il cliente"),("Il piano di marketing","Il <b>piano di marketing</b>: dall'analisi alla valutazione dei risultati"),("Il target","Il <b>target</b>: capacità di spesa e stile di vita")],
2:[("Ogni regime","Ogni <b>regime alimentare</b> ha regole precise, per la sicurezza del cliente"),("I clienti si distinguono","Clienti: <b>potenziali, casuali, saltuari, fidelizzati</b>"),("Il portafoglio clienti","Portafoglio: <b>fedeli, attivi, dormienti, persi</b>"),("La promozione può","Promozione <b>tradizionale</b> o <b>digitale</b>"),("Lo storytelling","Lo <b>storytelling</b> racconta la filosofia del locale")],
3:[("Il menù è un documento","Il menù è un <b>documento giuridico</b>: il cliente stipula un contratto"),("Serve anche per comunicare","Serve anche per <b>comunicare, vendere e lavorare</b>"),("Esistono molte carte","Molte <b>carte</b>: dai vini ai formaggi"),("Esistono molte tipologie","Molte <b>tipologie</b>: dall'à la carte alla degustazione")],
4:[("Un cliente consulta","Il cliente consulta la carta per circa <b>5 minuti</b>"),("L'area di maggior","Area di maggior consultazione: <b>in alto a destra</b>"),("I sei aspetti","<b>6 aspetti</b>: grafico, psicologico, gastronomico, nutrizionale, economico, marketing"),("Per legge","Per legge: <b>prezzi, costi aggiuntivi, surgelati, allergeni</b>")]}
def argomento(n,seq):
    titolo(n)
    for kind,v in seq:
        if kind=='prof': prof(v)
        elif kind=='ins': ins(v)
        elif kind=='map':
            P_=MAPS[v]; clips.append(dict(f=P_[0],label=v)); P()
    pill(n,PILL[n]); quizzes(n)
MAPS=maps(R_,1)   # costruisce le mappe (pagine fisse)
if PART==1:
    sigla()
    # copertina animata con voce di benvenuto (senza tondo)
    items=[dict(html=f"<b>{i+1}.</b> {ARG[i+1]}",p=1) for i in range(4)]
    V=vdur('A0_BENVENUTO'); cimg=IMG('IMG_cover_menu')
    cw=vwords('A0_BENVENUTO')
    def cst(t,full=False):
        its=[]
        for i,k in enumerate(["primo","secondo","terzo","quarto"]):
            tt=0.5+V*(0.3+0.17*i)
            try: tt=cue('A0_BENVENUTO',["il marketing","la clientela","la storia","le regole"][i])[0]+0.5
            except Exception: pass
            its.append(dict(html=f"<b>{i+1}.</b> {ARG[i+1]}",p=1 if full else round(ease((t-tt)/0.5),2)))
        return dict(type='cover',title='Menù',items=its,p1=1 if full else round(ease((t-0.2)/0.8),2),img=cimg,foot=FOOT+str(1))
    cf=f'{SC}/cover.mp4'
    au=[(f'{VOX}/A0_BENVENUTO.wav',0.6,1.0)] if os.path.exists(f'{VOX}/A0_BENVENUTO.wav') else []
    make(R_,'cover',0.6+V+1.4,cst,'blue',au,cf); clips.append(dict(f=cf,label='copertina'))
    # intro della prof sopra la copertina
    cs=cst(0,True); cs['strip']=True; cs['img']=cimg; still=R_.png(cs)
    a,b=BL['intro']['subs'][0]; clips.append(dict(f=MP.build('intro_prof',a,b,still=still),label='intro prof',t0=a,t1=b))
    argomento(1,[('prof','p1a'),('ins','A1_APPROF'),('prof','p1b'),('ins','I1_PIANO'),('prof','p1c'),('ins','I2_TARGET'),('prof','p1d'),('ins','I3_FAMIGLIE'),('map','M1')])
    argomento(2,[('prof','p2a'),('ins','I4_DIETE'),('prof','p2b'),('ins','I5_PROMO'),('prof','p2c'),('ins','A2_APPROF'),('map','M2')])
else:
    sigla()
    lst('SPIEGONE_P2','blue','RIPASSO DELLA PARTE PRECEDENTE','Prima di ripartire',[("Marketing ristorativo","<b>Marketing</b>: bisogni della clientela e offerta, con 4P e 4C"),("Il piano di marketing","Il <b>piano di marketing</b>: dall'analisi alla valutazione"),("Il target","<b>Target</b>: capacità di spesa e stile di vita; disabilità, bambini e famiglie"),("Poi i regimi","<b>Regimi alimentari</b>: dall'ordinaria alle patologie specifiche"),("Poi la gestione","<b>Clientela</b>: potenziali, casuali, saltuari, fidelizzati"),("Infine la promozione","<b>Promozione</b> tradizionale e digitale: storytelling, sito, social")],maxv=6,tail=2.0)
    argomento(3,[('prof','p3a'),('ins','A3_APPROF'),('prof','p3b'),('ins','I6_CARTE'),('prof','p3c'),('ins','I7_TIPI'),('prof','p3d'),('map','M3')])
    argomento(4,[('prof','p4a'),('ins','I8_SEQUENZA'),('prof','p4b'),('ins','A4_APPROF'),('prof','p4c'),('ins','I9_NORME'),('map','M4'),('map','M5')])
    gl=[("Marketing:","<b>Marketing</b>: studi di mercato per commercializzare un prodotto o un servizio"),("Target:","<b>Target</b>: il tipo di clientela, il potenziale acquirente"),("Marketing mix:","<b>Marketing mix</b>: le variabili della strategia, le 4P"),("Le quattro C:","<b>4C</b>: customer wants and needs, value, convenience, communication"),("Marketing plan:","<b>Marketing plan</b>: il piano di marketing, le azioni per gli obiettivi"),("Action plan:","<b>Action plan</b>: il piano d'azione dettagliato"),("Storytelling:","<b>Storytelling</b>: il racconto della filosofia del locale"),("Guest satisfaction:","<b>Guest satisfaction</b>: la soddisfazione del cliente"),("Target-group:","<b>Target-group</b>: il pubblico obiettivo di un'azione pubblicitaria"),("Family friendly:","<b>Family friendly</b>: amico delle famiglie"),("Menù engineering:","<b>Menù engineering</b>: tecniche per massimizzare i profitti"),("Dop:","<b>DOP</b>: denominazione di origine protetta"),("Igp:","<b>IGP</b>: indicazione geografica protetta")]
    lst('G_GLOSSARIO','blue','GLOSSARIO','Le parole della lezione',gl,jingle='repaso',maxv=6)
    lst('R_FINALE','blue','RIPASSO FINALE','Argomento per argomento',[("Primo argomento","<b>1</b> Il marketing studia i bisogni dei clienti: 4P, 4C e piano di marketing"),("Secondo argomento","<b>2</b> Regimi alimentari, portafoglio clienti e promozione"),("Terzo argomento","<b>3</b> Il menù: documento giuridico, di comunicazione e di vendita; carte e tipologie"),("Quarto argomento","<b>4</b> Progettare il menù: sei aspetti, posizione, norme di scrittura, obblighi di legge")],jingle='repaso')
    # mappa finale
    def box4():
        bx=[("Il marketing ristorativo e la clientela","Primo ramo",["Marketing ristorativo","Marketing mix","Marketing plan","Clientela"]),("Regimi alimentari, gestione della clientela e promozione","Secondo ramo",["Diete e regimi alimentari","Gestione della clientela","Promozione","Strumenti"]),("Il menù: storia, carte e tipologie","Terzo ramo",["Storia del menù","Menù","Carte","Tipologie di menù"]),("La progettazione del menù","Quarto ramo",["Menù engineering","Psicologia visuale","6 aspetti della progettazione","Norme di scrittura","Variabili di stesura","Sequenza classica delle portate","Obblighi","Elementi grafici"])]
        N=[box('c pes','Menù',760,150,400,110,"Al centro")];L=[];cw=420;xs=[60+i*460 for i in range(4)]
        for i,(h,cu,items) in enumerate(bx):
            N.append(box('pag' if i%2==0 else 'cel','<div class="h" style="text-align:center;margin-bottom:6px">'+h+'</div>'+ul(items),xs[i],330,cw,640 if i==3 else 520,cu)); cx=xs[i]+cw//2
            L.append((f'960,260 960,300 {cx},300 {cx},330',len(N)-1))
        return N,L
    N,L=box4(); f,d=mapscene(R_,'MF','MF',"Che cosa abbiamo imparato sul menù?",N,L,P()); clips.append(dict(f=f,label='mappa finale'))
    lst('VERIFICA_INTRO','blue','VERIFICA FINALE','Verifica finale',[("Rispondi alle otto","<b>8 domande</b>: per superare la verifica servono almeno <b>7 risposte giuste</b> (80%)")],jingle='repaso')
    import random
    for i,q in enumerate(VER):
        rr=random.Random(800+i); wr=q['sbagliate'][:]; rr.shuffle(wr); opts=[q['giusta']]+wr[:3]; idx=list(range(4)); rr.shuffle(idx); o2=[opts[j] for j in idx]; ok=idx.index(0)
        f,d=quiz(R_,f'VER_{i+1}',f'VER_{i+1}','','',[],0,'',0,0) if False else quiz(R_,f'VER_{i+1}',f'VER_{i+1}','Verifica',q['domanda'],o2,ok,'La risposta giusta è la '+'ABCD'[ok],P(),i+1,n=8,after=True,sm=True,tag='VERIFICA FINALE',think=4.0)
        clips.append(dict(f=f,label=f'verifica {i+1}'))
    lst('FINE_COMPITI','blue','FINE DELLA LEZIONE','Ci vediamo alla prossima',[("Hai completato","Hai completato la lezione"),("Questa lezione non ha","Questa lezione non ha compiti")],tail=1.5)
    sigla(final=True)
json.dump(clips,open(f'{ROOT}/clips_p{PART}.json','w'),indent=0)
tot=0
for c in clips:
    if os.path.exists(c['f']): tot+=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c['f']],capture_output=True,text=True).stdout or 0)
    else: print('MANCA',c['f'])
print('PART',PART,len(clips),'clip',round(tot/60,1),'min')
