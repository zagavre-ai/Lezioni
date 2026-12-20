from dark import *
def cards_dark(name,voice,kicker,title,items,cols=1,anchors=None,head_sentences=1,fs=36,start_y=330,gap=16,widths=None,lead=2.2,jingle=None):
    """items: [(titolo_bold, testo)] letti in ordine dalle frasi della voce (dopo head_sentences)"""
    V=Voice(voice);S_=sentences(V.text)[head_sentences:]
    assert len(S_)==len(items),(len(S_),len(items))
    la,d=newlayer();logo_layer(la)
    dtext(d,(100,150),kicker,font(FB,28),'#F5C84B',sp=7);dtext(d,(100,196),title,font(BRI,96),'white')
    L0=down(la)
    n=len(items);rows=(n+cols-1)//cols;cw=(1720-(cols-1)*24)//cols
    f=font(FM,fs);fb=font(FB,fs);hs=[]
    for t,b in items:
        lines=wrap([(t+' ',True),(b,False)],cw-100,fb,f);hs.append(len(lines)*int(fs*1.32)+34)
    rowh=[max(hs[r*cols:(r+1)*cols]) for r in range(rows)]
    off=[];on=[]
    y=start_y
    for r in range(rows):
        for c in range(cols):
            i=r*cols+c
            if i>=n: break
            x=100+c*(cw+24);t,b=items[i];h=rowh[r]
            for hl in (0,1):
                im,dd=newlayer()
                if hl:
                    rr(dd,(x,y,x+cw,y+h),20,fill=(255,255,255,42),outline=GIA,width=6);dd.ellipse(((x+22)*S,(y+h/2-11)*S,(x+44)*S,(y+h/2+11)*S),fill=GIA)
                else: rr(dd,(x,y,x+cw,y+h),20,fill=(255,255,255,16),outline=(255,255,255,50),width=2)
                lines=wrap([(t+' ',True),(b,False)],cw-100,fb,f);yy=y+17
                for ln in lines:
                    cx=x+70
                    for w_,bd in ln:
                        ff=fb if bd else f;dtext(dd,(cx,yy),w_,ff,'white' if hl else '#C9D6EE');cx+=tw(w_+' ',ff)
                    yy+=int(fs*1.32)
                (on if hl else off).append(down(im))
        y+=rowh[r]+gap
    assert y<1040,y
    cues=[V.t(' '.join(s.split()[:3])) for s in S_]
    t_in=[lead+c-0.1 for c in cues];t_out=t_in[1:]+[lead+V.dur+0.4];D=lead+V.dur+1.0
    def fn(t):
        act=[i for i in range(n) if t_in[i]<=t<t_out[i]];key=[round(ease((t-(0.9+0.12*i))/0.4)*10) for i in range(n)]+[tuple(act),int(t*10)]
        def mk():
            im=bgframe(t).convert('RGBA');im.alpha_composite(L0)
            for i in range(n):
                a=ease((t-(0.9+0.12*i))/0.4)
                if a<=0: continue
                L=on[i] if i in act else off[i]
                if a<1: L=L.copy();L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
                im.alpha_composite(L)
            return im.convert('RGB')
        return tuple(key),mk
    r=render(name,D,fn);r['audio']=[(V.wav,lead,1.0)]+([(SUO+jingle,0.2,1.0)] if jingle else []);r['voice']=V;return r
def glossario():
    G=[("Parentela:","vincolo naturale o giuridico che unisce due o più persone in una società."),("Affinità:","la parentela stabilita attraverso il matrimonio."),("Esogamia:","l’obbligo di sposarsi fuori dal proprio gruppo."),("Endogamia:","la consuetudine di sposarsi dentro il proprio gruppo."),("Poliginia:","un uomo con più mogli."),("Poliandria:","una donna con più mariti."),("Dote:","l’insieme dei beni che la sposa porta con sé per contribuire alle spese della nuova famiglia."),("Genere:","l’insieme dei ruoli sociali e dei modelli di comportamento attribuiti a uomini e donne.")]
    return cards_dark('GLOSS','GLOSS','LESSICO','GLOSSARIO',G,cols=2,fs=38,start_y=340,jingle='repaso.wav')
def ripasso():
    R=[("Primo argomento · La parentela:","è un costrutto bioculturale, fondato su discendenza, collateralità e affinità; il grado ne misura la vicinanza."),
       ("Secondo argomento · Le forme della discendenza:","indifferenziata o unilineare, patrilinea o matrilinea; l’adozione mostra che la parentela è una costruzione sociale."),
       ("Terzo argomento · Il matrimonio:","universale e regolato dal tabù dell’incesto; monogamo o poligamo; è anche alleanza ed economia: ricchezza della sposa, servizio per la sposa e dote."),
       ("Quarto argomento · Il genere:","è un costrutto sociale; hijra, due spiriti e vergini giurate mostrano che il binarismo non è universale; gli stereotipi persistono.")]
    return cards_dark('RIP','RIP','RIPASSO FINALE','RIPASSO',R,cols=1,fs=38,start_y=330,jingle='repaso.wav')
def quizcard(n,argtitle):
    la,d=newlayer();logo_layer(la)
    dtext(d,(160,330),'PAUSA DEL VIDEO · QUIZ',font(FB,30),'#F5C84B',sp=7)
    dtext(d,(160,400),'Quiz',font(BRI,130),'white')
    ys=560
    for l in wrap_lines(argtitle,font(BRI,70),1400): dtext(d,(160,ys),l,font(BRI,70),'#F5C84B');ys+=84
    rr(d,(160,ys+30,1180,ys+110),16,fill=(255,255,255,30),outline=(255,255,255,60),width=2)
    dtext(d,(190,ys+46),'5 domande · serve almeno l’80% per continuare',font(FM,40),'white')
    L=down(la);layers=[(L,0.15,0.5)]
    def fn(t): return keyl(t,layers)+(int(t*30),),(lambda:compose(bgframe(t),layers,t))
    r=render('QUIZ%d'%n,5.6,fn);r['audio']=[(SUO+'quiz.wav',0.5,1.0)];return r
def verifica():
    V=Voice('VERIFICA');la,d=newlayer();logo_layer(la)
    dtext(d,(160,330),'VERIFICA DI SBARRAMENTO',font(FB,30),'#F5C84B',sp=7)
    dtext(d,(160,400),'Verifica finale',font(BRI,120),'white')
    rr(d,(160,580,1330,660),16,fill=(255,255,255,30),outline=(255,255,255,60),width=2)
    dtext(d,(190,596),'10 domande · serve almeno l’80% per continuare',font(FM,40),'white')
    L=down(la);layers=[(L,0.15,0.5)];lead=2.4;D=lead+V.dur+1.2
    def fn(t): return keyl(t,layers)+(int(t*30),),(lambda:compose(bgframe(t),layers,t))
    r=render('VERIFICA',D,fn);r['audio']=[(SUO+'quiz.wav',0.5,1.0),(V.wav,lead,1.0)];r['voice']=V;return r
def compiti_intro():
    return scheda('COMPITI_I','PER CASA','Compiti',None,'titolo.wav',3.6,0.3)
def compiti():
    V=Voice('COMPITI')
    C=json.load(open('/home/user/work/deliver/compiti.json'))['esercizi']
    anchors=["uno definisci","due analizza","tre illustra","quattro spiega","svolgi i compiti"]
    cu=[V.t(a) for a in anchors]
    lead=0.8;t_in=[lead+c-0.15 for c in cu];t_end=t_in[1:]+[lead+V.dur+0.6]
    L=[]
    f=font(FM,40)
    for i,c in enumerate(C):
        la,d=newlayer();logo_layer(la)
        dtext(d,(100,150),'COMPITI',font(FB,28),'#F5C84B',sp=7)
        dtext(d,(100,196),'Compito %d'%(i+1),font(BRI,84),'white')
        txt_=c['testo'].replace("'","’");lines=wrap_lines(txt_,f,1540);h=len(lines)*58+60
        rr(d,(100,360,1820,360+h),24,fill=(255,255,255,40),outline=GIA,width=7)
        yy=392
        for ln in lines: dtext(d,(150,yy),ln,f,'white');yy+=58
        L.append(down(la))
    la,d=newlayer();logo_layer(la);dtext(d,(100,150),'COMPITI',font(FB,28),'#F5C84B',sp=7)
    msg='Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.'
    ys=420
    for ln in wrap_lines(msg,font(BRI,64),1500): dtext(d,(160,ys),ln,font(BRI,64),'white');ys+=80
    rr(d,(160,ys+20,640,ys+30),5,fill=GIA);L.append(down(la))
    D=lead+V.dur+1.2
    def fn(t):
        idx=max([i for i in range(5) if t>=t_in[i]]+[-1]);
        if idx<0: return ('x',int(t*30)),(lambda:bgframe(t))
        a=ease((t-t_in[idx])/0.4)
        return (idx,round(a*10),int(t*30)),(lambda:compose(bgframe(t),[(L[idx],t_in[idx],0.4)],t))
    r=render('COMPITI',D,fn);r['audio']=[(V.wav,lead,1.0)];r['voice']=V;return r
