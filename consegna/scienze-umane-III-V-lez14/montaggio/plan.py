import sys,time
from scenes import *
M1=Mappa1(); M2=Mappa2()
ALL1={k for k in M1['boxes']}|{'e:%s>%s'%(a,b) for a,b,_ in M1['edges']}
ALL2={k for k in M2['boxes']}|{'e:%s>%s'%(a,b) for a,b,_ in M2['edges']}
def glossario_img(rows,k,title='Glossario'):
    im=lib2.T(); d=ImageDraw.Draw(im); lib2.label(d,(160,100),'GLOSSARIO',YEL,32)
    d.text((160,150),title,font=F('BricolageGrotesque-ExtraBold',72),fill=WHITE); d.rounded_rectangle((160,242,280,250),4,fill=YEL)
    y=300; ft=F('Figtree-Bold',44); fd=F('Figtree-Medium',38)
    for i,(t,df) in enumerate(rows[:k]):
        cur=(i==k-1); col=WHITE if cur else (170,188,225)
        ls=wrap_runs(d,[(df,fd,col)],1500); h=52+len(ls)*50
        if cur: d.rounded_rectangle((136,y-14,1790,y+h-6),18,outline=YEL,width=5); d.ellipse((150,y+14,166,y+30),fill=YEL)
        d.text((190,y),t,font=ft,fill=YEL if cur else (225,215,140)); draw_lines(d,190,y+52,ls,50); y+=h+22
    return im
def compiti_img(cards,k):
    im=lib2.T(); d=ImageDraw.Draw(im); lib2.label(d,(160,60),'DA SVOLGERE',YEL,30)
    d.text((160,100),'Compiti',font=F('BricolageGrotesque-ExtraBold',64),fill=WHITE)
    y=200; f=F('Figtree-SemiBold',34)
    for i,t in enumerate(cards[:k]):
        cur=(i==k-1); col=WHITE if cur else (170,188,225)
        ls=wrap_runs(d,[(t,f,col)],1560); h=len(ls)*44+30
        if cur: d.rounded_rectangle((136,y-8,1800,y+h-4),18,outline=YEL,width=5); d.ellipse((150,y+h//2-8,166,y+h//2+8),fill=YEL)
        draw_lines(d,190,y+6,ls,44); y+=h+14
    return im
def intro_card(txt,sub=None):
    im=lib2.T(); d=ImageDraw.Draw(im); d.text((160,380),txt,font=F('BricolageGrotesque-ExtraBold',170),fill=WHITE)
    d.rounded_rectangle((164,610,420,622),6,fill=YEL)
    if sub: d.text((164,650),sub,font=F('Figtree-SemiBold',44),fill=LIGHT)
    return im
def still(name,img,D,voices=(),jingles=(),trans=True):
    return render_overlay(name,[(png(img,name),D)],D,voices=voices,jingles=jingles,trans=trans)
def build():
    C=[]  # (nome_timeline, file)
    add=lambda n,f: C.append((n,f))
    # 1 sigla
    o=OUT+'sigla.mp4'
    if not os.path.exists(o): sh(['ffmpeg','-v','error','-y','-i',B+'../w/sigla.mp4','-vf','scale=1920:1080,fps=30,format=yuv420p','-af','aformat=sample_rates=48000:channel_layouts=stereo']+ENC[:-0 or None]+[o])
    add('S0',o)
    # 2 copertina con benvenuto
    p,d,real=voice('BENVENUTO'); D=LEAD+d+0.8
    add('C1',render_overlay('cover_%s'%tag('BENVENUTO'),[(png(lib2.cover(TITLE,ARGS),'cover'),D)],D,voices=[(p,LEAD)]))
    # 3 intro del prof sopra la copertina
    cp=png(lib2.cover(TITLE,ARGS,prof=True),'cover_prof')
    add('D0',prof_clip('D0',0.9,16.6,cover_png=cp))
    # 4 slide degli argomenti
    f=lambda k: lib2.bullets('Gli argomenti','IN QUESTA LEZIONE',['1 · '+ARGS[0],'2 · '+ARGS[1],'3 · '+ARGS[2],'4 · '+ARGS[3]],k,fs=50,lh=68,y0=360)
    add('G0',scene_items('ARG','ARGOMENTI',[1,2,2,2,2],f,first_is_intro=True))
    def tit(n):
        D=3.5; return render_overlay('tit%d'%n,[(png(lib2.titolo_card(n,ARGS[n-1]),'tit%d'%n),D)],D,jingles=[(KIT+'suoni/titolo.wav',0.3,-4)],trans=False)
    def quiz(n):
        D=3.7; return render_overlay("quiz%d"%n,[(png(lib2.quiz_card(n,ARGS[n-1],5),'quiz%d'%n),D)],D,jingles=[(KIT+'suoni/quiz.wav',0.5,-3)],trans=False)
    # ---- argomento 1
    add('T1',tit(1)); add('D1',prof_clip('D1',18.0,214.1))
    add('A1a',approf(1,'A1_APPROF',"Dalla contraddizione apparente alla merce culturale",[(1,"1947 · Max Horkheimer e Theodor Adorno · Dialettica dell'Illuminismo"),(3,"Industria: produzione seriale, standardizzata, meccanica · Cultura: unica, originale, legata all'autore"),(1,"Con la civiltà industriale cade la separazione tra tecnica e arte"),(1,"Riproduzione e diffusione più rapide, efficienti, accessibili"),(2,"Effetto diretto e indiretto: città, economia di mercato, tempo libero"),(1,"La cultura diventa una merce per un pubblico sempre più vasto")]))
    add('M1',mappa('MAP1','A1_MAPPA',M1,[("Che cos'è l'industria culturale?",{'c'},'c'),("L'industria culturale è il complesso dei soggetti e delle attività economiche che si occupano della produzione e della distribuzione di beni e servizi culturali.",{'a','e:c>a'},'a'),("Ha come presupposti",set(),None),("le innovazioni tecnologiche,",{'b','e:c>b'},'b'),("lo sviluppo della civiltà urbana e del tempo libero,",{'d','e:c>d'},'d'),("e l'affermazione dell'economia di mercato.",{'e','e:c>e'},'e')],None))
    add('P1',pillola('A1_PILLOLA',"L'industria culturale e le sue origini",[(1,"1947: nasce l'espressione «industria culturale»"),(1,"Max Horkheimer e Theodor Adorno · Dialettica dell'Illuminismo"),(1,"Insieme delle attività economiche che producono e distribuiscono beni culturali"),(2,"Contraddizione solo apparente: la tecnologia al servizio della conoscenza"),(2,"Radici nel XIX secolo: stampa popolare, fotografia, cinema, musica riprodotta")]))
    add('Q1',quiz(1))
    # ---- argomento 2
    add('T2',tit(2)); add('D2a',prof_clip('D2a',217.2,399.4))
    add('A2a',approf(2,'A2_APPROF1',"Il giornale, il romanzo a puntate, il fumetto",[(2,"The Sun · New York · 1833 · Benjamin Henry Day · un penny"),(1,"Cronaca locale e delitti per gli strati popolari"),(3,"Feuilleton: il romanzo d'appendice a puntate, come le serie televisive di oggi"),(1,"Fine Ottocento: nasce il fumetto"),(2,"New York World · 1895 · Joseph Pulitzer · Richard Outcault · The Yellow Kid · i balloons")]))
    add('D2b',prof_clip('D2b',400.9,535.4))
    add('A2b',approf(2,'A2_APPROF2',"Catturare la luce, catturare il suono",[(2,"Catturare la luce e il suono: la tecnologia cambia la cultura"),(2,"Fotografia: Louis Daguerre · dagherrotipo · William Fox Talbot · il ritratto per tutti"),(1,"Fonografo di Thomas Edison (cilindro) · grammofono di Emile Berliner (disco di gommalacca)"),(1,"Nasce l'industria discografica: le etichette (label)"),(2,"Musica a portata di mano: accesso democratico, ma rischio di banalizzare il gusto")]))
    add('D2c',prof_clip('D2c',535.8,676.6))
    add('P2',pillola('A2_PILLOLA',"Dalla stampa popolare al cinema e alla musica",[(2,"Ottocento: stampa popolare · The Sun (1833) a un penny"),(1,"Feuilleton: il romanzo a puntate, antenato delle serie TV (televisione)"),(1,"Fumetto: The Yellow Kid e i balloons"),(1,"Fonografo e grammofono: la musica registrata"),(1,"Fratelli Lumière e nickelodeon: il cinema, intrattenimento di massa")]))
    add('Q2',quiz(2))
    # ---- argomento 3
    add('T3',tit(3)); add('D3a',prof_clip('D3a',678.7,967.8))
    add('A3a',approf(3,'A3_APPROF1',"Massa, pubblico, mass media",[(1,"Novecento: la società di massa"),(3,"Herbert Blumer · massa: aggregato eterogeneo, passivo · pubblico: elabora un'opinione"),(1,"Mass media: mezzi tecnologici oltre il faccia a faccia (radio, televisione)"),(2,"Marshall McLuhan: «villaggio globale» · eventi remoti in tempo reale"),(2,"Televisione: servizio pubblico (BBC, British Broadcasting Corporation; RAI, Radiotelevisione italiana, 1954) · impresa privata con pubblicità")]))
    add('D3b',prof_clip('D3b',970.6,1149.7))
    add('A3b',approf(3,'A3_APPROF2',"La guerra dei mondi e le teorie degli effetti",[(3,"1938 · Orson Welles · La guerra dei mondi · falso notiziario · panico"),(2,"Bullet theory (teoria della pallottola) · Walter Lippmann e Harold Lasswell · individui isolati e impotenti"),(3,"Usi e gratificazioni: i media soddisfano bisogni, come evasione, relax, interazione sociale, identità"),(1,"Edgar Morin: la cultura di massa va compresa dall'interno, spirito del tempo")]))
    add('D3c',prof_clip('D3c',1151.0,1271.1))
    add('M3',mappa('MAP3','A3_MAPPA',M2,[("Come si sviluppano la società e la cultura di massa?",{'c'},'c'),("La società di massa è caratterizzata da due aspetti.",set(),None),("Il primo:",set(),None),("l'accesso delle masse popolari alla sfera dei consumi e alle forme di partecipazione politica e culturale.",{'a','e:c>a'},'a'),("Deriva dal miglioramento delle condizioni di vita,",{'x','e:a>x'},'x'),("dall'aumento della scolarizzazione",{'y','e:a>y'},'y'),("e dall'uso dei mezzi di informazione e della propaganda.",{'z','e:a>z'},'z'),("Il secondo:",set(),None),("la civiltà dei mass media,",{'m','e:c>m'},'m'),("in cui acquistano grande rilevanza i mezzi di comunicazione di massa e, oggi, i nuovi media.",{'n','e:m>n'},'n')],None))
    add('P3',pillola('A3_PILLOLA',"Il Novecento: la cultura di massa e le teorie",[(1,"Bullet theory (teoria della pallottola): i media colpiscono individui isolati e indifesi"),(2,"Scuola di Francoforte: sistema di controllo sociale, prodotti mediocri"),(1,"1964 · Umberto Eco: apocalittici e integrati"),(1,"Apocalittici: distruzione del sapere aristocratico"),(1,"Integrati: democratizzazione e allargamento della base sociale della cultura")]))
    add('Q3',quiz(3))
    # ---- argomento 4
    add('T4',tit(4)); add('D4',prof_clip('D4',1274.5,1709.9))
    add('A4a',approf(4,'A4_APPROF',"I nuovi media e il prosumer",[(3,"Nuovi media: digitalizzazione · multimedialità · interattività"),(2,"Prosumer = producer + consumer · video su YouTube, commenti, Wikipedia"),(2,"Vantaggi: democratizzazione · Rischi: contenuti non verificati, information overload"),(2,"Fruizione on demand: streaming e download"),(1,"Rischio: binge watching")]))
    add('P4',pillola('A4_PILLOLA',"L'era digitale e i nuovi media",[(1,"Tecnologie digitali e rete planetaria"),(2,"Digitalizzazione · multimedialità · interattività"),(1,"Prosumer: fruisce dei contenuti e li crea"),(1,"On demand: da consumi standardizzati a scelte personalizzate"),(1,"Scrittura digitale: neologismi, emoticon, emoji, ipertesti")]))
    add('Q4',quiz(4))
    # ---- fine
    G=[("Industria culturale","L'insieme delle attività economiche che producono e distribuiscono in modo industrializzato beni culturali."),("Feuilleton","Il romanzo d'appendice, pubblicato a puntate sui quotidiani."),("Balloons","Le nuvolette che racchiudono le battute dei personaggi dei fumetti."),("Nickelodeon","Le prime sale cinematografiche economiche americane."),("Mass media","I mezzi di comunicazione tecnologici che superano i limiti del faccia a faccia."),("Bullet theory (teoria della pallottola)","I media colpiscono individui isolati e indifesi."),("Apocalittici e integrati","La distinzione di Umberto Eco tra chi vede nella cultura di massa una distruzione del sapere e chi una democratizzazione."),("Prosumer","L'utente digitale che fruisce dei contenuti e al tempo stesso li crea."),("On demand","La fruizione su richiesta, con streaming e download."),("Binge watching","La visione consecutiva e senza sosta di prodotti audiovisivi."),("Ipertesto","Un testo digitale non lineare, in cui si naviga seguendo i link.")]
    # glossario in due pagine: stati calcolati su 11 passi
    p,d,real=voice('GLOSSARIO'); tms,_=sent_times('GLOSSARIO',[1]+[2]*11,LEAD); D=LEAD+d+TAIL
    def gb(k):
        if k<=4: return glossario_img(G[:4],k)
        if k<=8: return glossario_img(G[4:8],k-4)
        return glossario_img(G[8:],k-8)
    cn='GLO_%s'%tag('GLOSSARIO'); st=states_from(tms[1:],gb,D,cn)
    add('G1',render_overlay(cn,st,D,voices=[(p,LEAD)]))
    RIP=[("1 · "+ARGS[0],"Nasce nel 1947 con Horkheimer e Adorno: unione solo apparente tra industria e cultura"),("2 · "+ARGS[1],"Stampa popolare, fumetto, fotografia, musica registrata e cinema trasformano produzione e fruizione"),("3 · "+ARGS[2],"Cultura di massa; bullet theory, Scuola di Francoforte, apocalittici e integrati"),("4 · "+ARGS[3],"Nuovi media multimediali e interattivi, prosumer, fruizione on demand")]
    def rb(k):
        im=lib2.T(); d=ImageDraw.Draw(im); lib2.label(d,(160,100),'RIPASSO FINALE',YEL,32); d.text((160,150),'Argomento per argomento',font=F('BricolageGrotesque-ExtraBold',72),fill=WHITE); d.rounded_rectangle((160,242,280,250),4,fill=YEL)
        y=320
        for i,(t,s) in enumerate(RIP[:k]):
            cur=(i==k-1); col=WHITE if cur else (170,188,225); h=70+len(wrap_runs(d,[(s,F('Figtree-Medium',40),col)],1480))*54
            if cur: d.rounded_rectangle((136,y-14,1790,y+h),18,outline=YEL,width=5)
            d.text((170,y),t,font=F('Figtree-Bold',44),fill=YEL if cur else (225,215,140)); draw_lines(d,170,y+62,wrap_runs(d,[(s,F('Figtree-Medium',40),col)],1480),54); y+=h+30
        return im
    add('R1',scene_items('RIP','RIPASSO',[1,2,2,2,2],rb,first_is_intro=True))
    # mappa finale
    p,d,real=voice('MAPPA_FINALE'); S=SENT(VT['MAPPA_FINALE']); assert len(S)==3,len(S)
    ch=[len(s)+1 for s in S]; tot=sum(ch); t0=LEAD; da=d*ch[0]/tot; db=d*ch[1]/tot; dc=d*ch[2]/tot
    st=[(png(mapimg(M1,ALL1,None).convert('RGB'),'MF0'),t0+da)]
    for i,c in enumerate(['a','b','d','e']): st.append((png(mapimg(M1,ALL1,c).convert('RGB'),'MF1%s'%c),db/4))
    for i,c in enumerate(['a','m']): st.append((png(mapimg(M2,ALL2,c).convert('RGB'),'MF2%s'%c),dc/2))
    st.append((png(mapimg(M2,ALL2,None).convert('RGB'),'MF2z'),TAIL)); D=sum(x for _,x in st)
    add('M9',render_overlay('MF_%s'%tag('MAPPA_FINALE'),[(a,b) for a,b in st],D,voices=[(p,LEAD)]) if False else render_white('MF_%s'%tag('MAPPA_FINALE'),st,D,p))
    # verifica
    p,d,real=voice('VERIFICA'); D=3.9+d+0.9
    vi=lib2.T(); dd=ImageDraw.Draw(vi); dd.text((160,320),'VERIFICA',font=F('BricolageGrotesque-ExtraBold',200),fill=YEL); dd.text((166,560),'FINALE',font=F('BricolageGrotesque-ExtraBold',100),fill=WHITE); dd.text((166,700),"10 domande · per continuare serve almeno l'80%",font=F('Figtree-SemiBold',44),fill=LIGHT)
    add('V1',render_overlay('verifica_%s'%tag('VERIFICA'),[(png(vi,'verifica'),D)],D,voices=[(p,3.9)],jingles=[(KIT+'suoni/quiz.wav',0.5,-3)],trans=False))
    # sigla finale, compiti
    add('F0',KIT+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
    add('K0',still('compiti_intro',intro_card('Compiti'),3.5,jingles=[(KIT+'suoni/titolo.wav',0.3,-4)],trans=False))
    comp=json.load(open('/home/user/Lezioni/consegna/scienze-umane-III-V-lez14/compiti.json'))['esercizi']
    cards=[e['testo'] for e in comp]+["Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."]
    p,d,real=voice('COMPITI'); S=SENT(VT['COMPITI']); print('compiti frasi',len(S))
    sizes=[1,1,1,1,2]; assert sum(sizes)==len(S),len(S)
    tms,_=sent_times('COMPITI',sizes,LEAD); D=LEAD+d+TAIL; cn='COMPITI_%s'%tag('COMPITI')
    st=states_from(tms[1:] if False else tms,lambda k: compiti_img(cards,k),D,cn)
    add('K1',render_overlay(cn,st,D,voices=[(p,LEAD)]))
    return C
def render_white(name,st,D,p):
    o=OUT+name+'.mp4'
    if os.path.exists(o): return o
    lst=B+'png/%s.txt'%name; concat_list(st,lst)
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',KIT+'suoni/trans.wav','-i',p]
    items=[(1,0,-8,'trans'),(2,LEAD,gain_for(p),'voce')]
    fg='[0:v]fps=30,fade=t=in:d=0.3,fade=t=out:st=%.3f:d=0.3,tpad=stop_mode=clone:stop_duration=0.6,format=yuv420p[v];'%(D-0.3)+audio_graph(items,D,0)
    sh(cmd+['-filter_complex',fg,'-map','[v]','-map','[aout]',]+tailopt(D)+ENC+[o]); return o
if __name__=='__main__':
    t=time.time(); C=build(); print('clip',len(C),round(time.time()-t))
    t0=0; TL=[]
    for n,f in C:
        d=dur(f); TL.append([n,round(t0,3),round(d,3)]); t0+=d
    json.dump(TL,open(B+'timeline_raw.json','w')); json.dump(C,open(B+'clips.json','w'))
    print('totale',round(t0/60,1),'min')
