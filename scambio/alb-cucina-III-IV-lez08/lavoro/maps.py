from lib import *
LEG=[('#FFDCC6','#C2410C','concetto centrale'),('#DCEEFB','#1D4ED8','date e sequenze'),('#FFF3BF','#A16207','parole chiave'),('#DDF3E4','#15803D','esempi e opere'),('#EBDDF7','#7E22CE','conseguenze')]
def ul(items): return '<ul>'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def box(c,html,x,y,w,h,cue,cc=''): return dict(c=c,html=html,x=x,y=y,w=w,h=h,cue=cue,cc=cc)
def top_layout(root,cols,cw=420,gap=40,x0=60):
    """root=(testo,cue); cols=[(head,cue_h,body_html,cue_b,colH,colB,body_h)]"""
    n=len(cols); cws=cw if isinstance(cw,list) else [cw]*n; xs=[];xx=x0
    for w_ in cws: xs.append(xx); xx+=w_+gap
    if isinstance(cw,list): x0=(1920-(sum(cws)+gap*(n-1)))//2; xs=[x0+ (xs[i]-60) for i in range(n)]
    rw=900; rx=(1920-rw)//2; nodes=[box('c pes',root[0],rx,150,rw,110,root[1])]; lines=[]
    bus=300
    for i,(h,ch,b,cb,colH,colB,bh) in enumerate(cols):
        hn=box(colH,'<div class="h" style="text-align:center">'+h+'</div>',xs[i],326,cws[i],98,ch); bn=box(colB,b,xs[i],452,cws[i],bh,cb)
        nodes+= [hn,bn]
        cx=xs[i]+cws[i]//2
        lines.append((f'{rx+rw//2},260 {rx+rw//2},{bus} {cx},{bus} {cx},330',len(nodes)-2))
        lines.append((f'{cx},424 {cx},452',len(nodes)-1))
    return nodes,lines
def mapscene(R_,name,voice,q,nodes,lines,page,out=None):
    out=out or f'{SC}/{name}.mp4'; lead=0.8; V=vdur(voice); idx=0; T=[]
    for nd in nodes:
        t,idx=cue(voice,nd['cue'],idx); T.append(t+lead)
    last=T[-1]; end=lead+V; dur=end+4.2+0.4
    def st(t):
        ns=[];
        for i,nd in enumerate(nodes):
            nxt=T[i+1] if i+1<len(T) else end
            p=ease((t-T[i]+0.25)/0.45); hl=T[i]-0.1<=t<nxt+0.1 and t<end
            d=dict(nd); d.pop('cue'); d['p']=round(p,2); d['hl']=bool(hl); ns.append(d)
        ls=[dict(pts=pts,p=round(ease((t-T[k]+0.45)/0.4),2)) for pts,k in lines]
        return dict(type='map',q=q,leg=LEG,nodes=ns,lines=ls,foot=FOOT+str(page))
    au=[(f'{VOX}/{voice}.wav',lead,1.0)] if os.path.exists(f'{VOX}/{voice}.wav') else []
    return make(R_,name,dur,st,'white',au,out),dur
H='pag';
def maps(R_,page0=1):
    P={}
    # MAPPA 1
    n,l=top_layout(("Marketing ristorativo e clientela","Al centro"),[
     ("Marketing ristorativo","Primo ramo",ul(["Studio dei bisogni del cliente","Progettazione dell'offerta","Promozione dei servizi","Fidelizzazione della clientela","Mantenimento di prezzi competitivi"]),"studio dei bisogni",'pag','men',470),
     ("Marketing mix","Secondo ramo",'<b>4P</b>'+ul(["Product","Price","Place","Promotion"])+'<b>4C</b>'+ul(["Customer","Cost","Convenience","Communication"]),"le quattro P",'pag','men',470),
     ("Marketing plan","Terzo ramo",ul(["Analisi situazione interna ed esterna","Definizione obiettivi","Analisi concorrenza","Analisi target","Piano operativo","Verifica risultati"]),"analisi della situazione",'pag','cel',470),
     ("Clientela","Quarto ramo",'<b>Per capacità di spesa</b><br>Bassa · Media · Medio-alta · Alta<br><b>Per stile di vita</b><br>Gourmet · Foodie · Business · Turista · Studente · Anziano · Cliente abituale<br><b>Esigenze speciali</b><br>Disabilità · Famiglie · Clienti con necessità specifiche',"per capacità di spesa",'pag','lil',580)])
    P['M1']=mapscene(R_,'M1','M1',"Come si collegano marketing ristorativo e clientela?",n,l,page0)
    # MAPPA 2
    n,l=top_layout(("Regimi alimentari e gestione della clientela","Al centro"),[
     ("Diete e regimi alimentari","Primo ramo",'<b>Dieta ordinaria</b> soggetti sani<br><b>Regolazione del peso</b> ipocalorica · ipercalorica<br><b>Patologie</b> iposodica · ipoproteica · basso residuo<br><b>Consistenza modificata</b> problemi di deglutizione<br><b>Diete speciali</b> gravidanza · infanzia · terza età<br><b>Patologie specifiche</b> diabete · celiachia · malattie epatiche',"dieta ordinaria",'pag','men',540),
     ("Gestione della clientela","Secondo ramo",'<b>Tipologie</b>'+ul(["Potenziali","Casuali","Saltuari","Fidelizzati"]),"tipologie",'pag','cel',300),
     ("Promozione","Terzo ramo",'<b>Tradizionale</b>'+ul(["pubblicità","sponsorizzazioni","merchandising","packaging"])+'<b>Digitale</b>'+ul(["sito web","Instagram","TikTok","Facebook"]),"tradizionale",'pag','men',470),
     ("Strumenti","Quarto ramo",ul(["Storytelling","Prenotazioni online","Guest satisfaction","Database clienti","Segmentazione"]),"storytelling",'pag','lil',320)],cw=[640,330,400,380])
    P['M2']=mapscene(R_,'M2','M2',"Come si gestiscono regimi alimentari e clientela?",n,l,page0+1)
    # MAPPA 3
    n,l=top_layout(("Menù: definizione, storia e tipologie","Al centro"),[
     ("Storia del menù","Primo ramo",ul(["Antichità → lettura orale delle portate","Rinascimento → prime carte stampate","Menù moderno → servizio alla russa","1908 → diffusione del menù in lingua italiana"]),"antichità",'pag','cel',470),
     ("Menù","Secondo ramo",'Documento che presenta l\'offerta gastronomica del locale.<br><b>Funzioni</b><br>Contratto giuridico · Comunicazione · Vendita · Pubblicità · Strumento operativo<br><b>Requisiti</b><br>Pulito · Leggibile · Conforme alle norme',"documento che presenta",'pag','men',480),
     ("Carte","Terzo ramo",ul(["Carta delle vivande","Carta dessert","Carta formaggi","Carta condimenti","Carta bevande","Carta del bar"]),"carta delle vivande",'pag','men',420),
     ("Tipologie di menù","Quarto ramo",ul(["À la carte","Grande carte","Del giorno","Table d'hôte","Fisso","Degustazione","Rotativo","Per banchetti","Dietetico"]),"à la carte",'pag','lil',470)],cw=[420,560,380,420])
    P['M3']=mapscene(R_,'M3','M3',"Che cos'è il menù?",n,l,page0+2)
    # MAPPA 5 (obblighi / elementi grafici) -- 2 colonne
    n,l=top_layout(("Progettazione del menù","Al centro"),[
     ("Obblighi","A sinistra",ul(["Prezzi chiari","Coperto/pane","Allergeni","Prodotti surgelati"]),"prezzi chiari",'cel','lil',300),
     ("Elementi grafici","A destra",ul(["Materiale","Colori","Carattere leggibile","Impaginazione ordinata"]),"materiale",'pag','men',300)],cw=560,gap=300,x0=320)
    P['M4']=map4(R_,page0+3)
    P['M5']=mapscene(R_,'M5','M5',"Quali sono gli obblighi e gli elementi grafici del menù?",n,l,page0+4)
    return P

def map4(R_,page):
    cw=520;xs=[60,700,1340]
    def hd(t): return '<div class="h" style="text-align:center">'+t+'</div>'
    N=[box('c pes','Progettazione del menù',660,470,600,90,"Al centro")]
    L=[]
    def add(i,top,head,body,colB,cuehead,cuebody,hh=70,bh=240):
        x=xs[i];cx=x+cw//2
        if top: hy=130;by=hy+hh+14
        else: hy=600;by=hy+hh+14
        N.append(box('pag',hd(head),x,hy,cw,hh,cuehead));hi=len(N)-1
        N.append(box(colB,body,x,by,cw,bh,cuebody));bi=len(N)-1
        if top:
            L.append((f"960,470 960,445 {cx},445 {cx},{by+bh}",hi)); L.append((f"{cx},{hy+hh} {cx},{by}",bi))
        else:
            L.append((f"960,560 960,585 {cx},585 {cx},{hy}",hi)); L.append((f"{cx},{hy+hh} {cx},{by}",bi))
    add(0,False,"Menù engineering",'Tecniche per:'+ul(["valorizzare i piatti","aumentare la redditività","orientare le scelte del cliente"]),'men',"Primo ramo","tecniche per",bh=270)
    add(1,False,"Psicologia visuale",ul(["Alto destra → piatti più redditizi","Alto sinistra → piatti ricercati","Basso sinistra → piatti meno consultati"]),'men',"Secondo ramo","alto a destra",bh=270)
    add(2,False,"6 aspetti della progettazione",ul(["Grafico","Psicologico","Gastronomico","Nutrizionale","Economico-gestionale","Marketing"]),'cel',"Terzo ramo","grafico",bh=270)
    add(0,True,"Norme di scrittura",ul(["Evitare abbreviazioni","Evitare articoli superflui","Nomi chiari e specifici","Indicare DOP e IGP"]),'lil',"Quarto ramo","evitare abbreviazioni",bh=240)
    add(1,True,"Variabili di stesura",ul(["Stagionalità","Attrezzature disponibili","Personale","Tipologia di servizio","Categoria del locale"]),'men',"Quinto ramo","stagionalità",bh=240)
    add(2,True,"Sequenza classica delle portate",'Antipasti · Primi · Piatti di mezzo · Carne/Pesce · Insalata · Formaggi · Dolci · Frutta','cel',"Sesto ramo","antipasti",hh=100,bh=210)
    return mapscene(R_,'M4','M4',"Come si progetta un menù?",N,L,page)
