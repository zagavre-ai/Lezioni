from ap import *
def sym(kind,cx,cy,fill='white',out=NAVY):
    return (lambda d,im: (tri(d,cx,cy,44,fill,out) if kind=='m' else circ(d,cx,cy,40,fill,out)))
def ap1():
    A=Ap('AP1','La notazione di parentela','AP1')
    # legenda
    def leg(d,im):
        tri(d,200,320,44);label(d,(270,296),'individuo di sesso maschile',font(FM,38),anchor='la')
        circ(d,200,430,40);label(d,(270,406),'individuo di sesso femminile',font(FM,38),anchor='la')
    A.scene("il triangolo indica",[L_(leg)],"una linea unisce")
    # scena matrimonio+discendenza
    def mat(d,im):
        tri(d,700,330);circ(d,1220,330)
        ln(d,(750,322),(1176,322));ln(d,(750,340),(1176,340))
        label(d,(960,252),'matrimonio',font(FB,40),bg='#FFF3BF')
    def disc(d,im):
        ln(d,(960,340),(960,500));ln(d,(780,500),(1140,500));ln(d,(780,500),(780,560));ln(d,(1140,500),(1140,560))
        tri(d,780,610);circ(d,1140,610)
        label(d,(990,400),'discendenza',font(FB,40),anchor='la',bg='#DCEEFB')
    A.scene("una linea unisce",[L_(mat)],"quando due individui")
    A.items.append((L_(disc),A.lead+A.V.t("una linea verso il basso")-0.3,A.lead+A.V.t("quando due individui")-0.3,0.45))
    # collateralita
    def col(d,im):
        tri(d,960,230);ln(d,(960,270),(960,300));ln(d,(600,300),(1320,300));ln(d,(600,300),(600,350));ln(d,(1320,300),(1320,350))
        tri(d,600,400);tri(d,1320,400)
        ln(d,(600,450),(600,560));ln(d,(1320,450),(1320,560))
        circ(d,600,610);tri(d,1320,610)
        label(d,(960,238),'antenato comune',font(FM,34),anchor='ma',bg='#F4F7FB')
        label(d,(960,402),'fratelli',font(FM,34),bg='#F4F7FB')
        ln(d,(655,610),(1270,610),col='#C2410C',dash=True,w=6)
        label(d,(960,540),'collateralità',font(FB,40),col=BLU,bg='#FFF3BF')
        label(d,(960,636),'cugini',font(FM,34),bg='#F4F7FB')
    A.scene("quando due individui",[L_(col)],"e il matrimonio crea")
    # affinita
    def aff(d,im):
        tri(d,1130,240);circ(d,1470,240);ln(d,(1180,232),(1425,232));ln(d,(1180,248),(1425,248))
        ln(d,(1300,248),(1300,340));ln(d,(1130+0,340),(1650,340)) ;ln(d,(1130,340),(1130,380));ln(d,(1650,340),(1650,380))
        circ(d,1130,430);tri(d,1650,430)
        tri(d,560,430);ln(d,(610,422),(1075,422));ln(d,(610,440),(1075,440))
        label(d,(840,356),'matrimonio',font(FB,38),bg='#FFF3BF')
        ln(d,(560,490),(560,600),col='#6D28D9',dash=True,w=6);ln(d,(560,600),(1650,600),col='#6D28D9',dash=True,w=6);ln(d,(1650,600),(1650,490),col='#6D28D9',dash=True,w=6)
        label(d,(1100,612),'cognato',font(FB,36),col=BLU,bg='#EBE3F7')
        ln(d,(600,395),(1080,265),col='#6D28D9',dash=True,w=6)
        label(d,(760,300),'suoceri',font(FB,36),col=BLU,bg='#EBE3F7')
        label(d,(1100,690),'affinità',font(FB,44),col=BLU,bg='#FFF3BF')
    A.scene("e il matrimonio crea",[L_(aff)],"per misurare")
    # grado
    def gr(d,im):
        for i in range(8):
            x=330+i*180;ok=i<6
            circ(d,x,430,48,fill='#DDF3E4' if ok else '#EEF0F4',out='#15803D' if ok else '#B8BFCC')
            label(d,(x,404),('%d°'%(i+1)),font(FB,40),col=BLU if ok else '#8A93A6')
            if i<7: ln(d,(x+48,430),(x+132,430),col='#15803D' if i<5 else '#B8BFCC',w=5)
        label(d,(330,520),'grado',font(FB,44),anchor='la')
        label(d,(960,610),'la legge italiana riconosce la parentela fino al sesto grado',font(FM,38),bg='#FFF3BF')
        label(d,(960,690),'ci rientrano anche i cugini secondi',font(FM,38))
    A.scene("per misurare",[L_(gr)],None)
    return A.build()
def ped(d,hi,cols):
    """albero: ego, genitori, nonni. hi: nodi evidenziati con colore"""
    X=470
    P={'FF':('m',420+X,260),'FM':('f',660+X,260),'MF':('m',1060+X,260),'MM':('f',1300+X,260),'F':('m',540+X,460),'M':('f',1180+X,460),'E':('m',860+X,660)}
    ln(d,(470+X,252),(610+X,252));ln(d,(470+X,268),(610+X,268));ln(d,(1110+X,252),(1250+X,252));ln(d,(1110+X,268),(1250+X,268))
    ln(d,(540+X,268),(540+X,330),w=4);ln(d,(1180+X,268),(1180+X,330),w=4)
    ln(d,(540+X,330),(540+X,410),w=4);ln(d,(1180+X,330),(1180+X,410),w=4)
    ln(d,(590+X,452),(1130+X,452));ln(d,(590+X,468),(1130+X,468))
    ln(d,(860+X,468),(860+X,610))
    for k,(sx,x,y) in P.items():
        c=hi.get(k)
        (tri if sx=='m' else circ)(d,x,y,44 if sx=='m' else 40,c or 'white',NAVY)
    for (a,b,col) in cols: ln(d,a,b,col=col,w=10)
def ap2():
    A=Ap('AP2','Quattro modi di seguire la discendenza','AP2')
    def T(d,s1,s2):
        label(d,(80,200),s1,font(FB,46),anchor='la')
        yy=262
        for l_ in lib.wrap([(s2,False)],760,font(FM,34),font(FM,34)): label(d,(80,yy),' '.join(w for w,b in l_),font(FM,34),anchor='la',col='#5F6B86');yy+=46
    def s_ind(d,im):
        ped(d,{k:'#DCEEFB' for k in 'FF FM MF MM F M E'.split()},[((540+470,330),(540+470,410),'#1D4ED8'),((1180+470,330),(1180+470,410),'#1D4ED8'),((860+470,610),(860+470,468),'#1D4ED8')])
        T(d,'indifferenziata','o cognatica: padre e madre, uguali diritti e doveri')
        label(d,(80,420),'Occidente · Kung del Kalahari',font(FM,34),anchor='la',bg='#F4F7FB')
    def s_pat(d,im):
        ped(d,{'FF':'#DCEEFB','F':'#DCEEFB','E':'#DCEEFB'},[((540+470,330),(540+470,410),'#1D4ED8')])
        T(d,'patrilinea','o agnatica: beni, diritti e status per via maschile')
        label(d,(80,420),'società tradizionale cinese',font(FM,34),anchor='la',bg='#F4F7FB')
    def s_mat(d,im):
        ped(d,{'MM':'#EBE3F7','M':'#EBE3F7','E':'#EBE3F7'},[((1180+470,330),(1180+470,410),'#6D28D9')])
        T(d,'matrilinea','o uterina: conta la linea materna')
        label(d,(80,420),'isole Trobriand · Bronisław Malinowski',font(FM,34),anchor='la',bg='#F4F7FB')
    def s_bil(d,im):
        ped(d,{'FF':'#DCEEFB','F':'#DCEEFB','MM':'#EBE3F7','M':'#EBE3F7','E':'#FFF3BF'},[((540+470,330),(540+470,410),'#1D4ED8'),((1180+470,330),(1180+470,410),'#6D28D9')])
        T(d,'bilineare o doppia','due linee con funzioni diverse')
        label(d,(80,420),'blu: beni materiali dal gruppo paterno',font(FM,34),anchor='la',bg='#DCEEFB')
        label(d,(80,490),'lilla: cariche religiose dal gruppo materno',font(FM,34),anchor='la',bg='#EBE3F7')
        label(d,(80,580),'aborigeni australiani · Yakö della Nigeria',font(FM,34),anchor='la',bg='#F4F7FB')
    ph=["quattro modi","nella discendenza indifferenziata","nella discendenza patrilinea","nella discendenza matrilinea","infine la discendenza bilineare"]
    A.scene("nella discendenza indifferenziata",[L_(s_ind)],"nella discendenza patrilinea")
    A.scene("nella discendenza patrilinea",[L_(s_pat)],"nella discendenza matrilinea")
    A.scene("nella discendenza matrilinea",[L_(s_mat)],"infine la discendenza bilineare")
    A.scene("infine la discendenza bilineare",[L_(s_bil)],None)
    return A.build()
def fam(d,x,title,col,bd):
    rr(d,(x,250,x+420,520),24,fill=col,outline=bd,width=5)
    label(d,(x+210,280),title,font(FB,40),anchor='ma')
    tri(d,x+120,420,40,'white');circ(d,x+300,420,36,'white')
def ap3():
    A=Ap('AP3','Il matrimonio come scambio','AP3')
    def s1(d,im):
        fam(d,260,'gruppo A','#DCEEFB','#1D4ED8');fam(d,1240,'gruppo B','#DDF3E4','#15803D')
        ln(d,(680,360),(1240,360),col='#C2410C',dash=True,w=6)
        label(d,(960,296),'potenziali nemici',font(FB,38),col=BLU,bg='#FFDCC6')
    def s2(d,im):
        ln(d,(690,420),(1230,420),col='#15803D',w=10)
        d.polygon([(1230*S,400*S),(1262*S,420*S),(1230*S,440*S)],fill='#15803D');d.polygon([(690*S,400*S),(658*S,420*S),(690*S,440*S)],fill='#15803D')
        label(d,(960,450),'scambio delle donne',font(FB,38),bg='#FFF3BF')
        label(d,(960,560),'alleati: rete di solidarietà sociale ed economica',font(FB,38),bg='#DDF3E4')
    A.scene("secondo la teoria",[L_(s1)],None,stag=0.3)
    A.items.append((L_(s2),A.lead+A.V.t("lo scambio delle donne")-0.2,None,0.5))
    def rows(i,txt1,arrow_dir,col):
        def f(d,im):
            y=330+i*150
            label(d,(250,y-28),txt1,font(FB,40),anchor='la')
            if arrow_dir>0:
                ln(d,(900,y),(1400,y),col=col,w=10);d.polygon([(1400*S,(y-20)*S),(1432*S,y*S),(1400*S,(y+20)*S)],fill=col)
            else:
                ln(d,(950,y),(1450,y),col=col,w=10);d.polygon([(950*S,(y-20)*S),(918*S,y*S),(950*S,(y+20)*S)],fill=col)
        return L_(f)
    def hd(d,im):
        label(d,(270,230),'famiglia dello sposo',font(FM,36),anchor='la',col='#5F6B86');label(d,(1500,230),'famiglia della sposa',font(FM,36),anchor='la',col='#5F6B86')
    A.items.append((L_(hd),A.lead+A.V.t("dal punto di vista economico")-0.3,None,0.5))
    A.items.append((rows(0,'ricchezza della sposa',1,'#C2410C'),A.lead+A.V.t("la ricchezza della sposa")-0.2,None,0.5))
    A.items.append((rows(1,'servizio per la sposa',1,'#1D4ED8'),A.lead+A.V.t("il servizio per la sposa")-0.2,None,0.5))
    A.items.append((rows(2,'dote',-1,'#15803D'),A.lead+A.V.t("e la dote")-0.2,None,0.5))
    # fine: nascondi scena 1-2 prima delle transazioni
    A.items=[(L,a,(A.lead+A.V.t("dal punto di vista economico")-0.5) if (b is None and a<A.lead+A.V.t("dal punto di vista economico")-0.3) else b,f) for (L,a,b,f) in A.items]
    def s4(d,im):
        card(d,(260,250,900,520),'L’unione tra donne','presso i pastori Nuer',col='#DCEEFB',bd='#1D4ED8')
        card(d,(1020,250,1660,520),'Il matrimonio con il fantasma','una donna sposa lo spirito di un defunto',col='#EBE3F7',bd='#6D28D9')
    A.items=[(L,a,(A.lead+A.V.t("tra i modelli meno diffusi")-0.5) if (b is None and a>A.lead+A.V.t("dal punto di vista economico")-0.4) else b,f) for (L,a,b,f) in A.items]
    A.items.append((L_(s4),A.lead+A.V.t("tra i modelli meno diffusi")-0.2,None,0.5))
    return A.build()
def ap4():
    A=Ap('AP4','Maschio e femmina: dipende dalla cultura','AP4')
    def pop(i,name,desc,col,bd):
        def f(d,im):
            x=100+i*600
            card(d,(x,250,x+540,570),name,desc,col=col,bd=bd,ft=46,fb=34)
        return L_(f)
    A.items.append((pop(0,'Arapesh','uomini e donne miti e pacifici','#DDF3E4','#15803D'),A.lead+A.V.t("tra gli arapesh")-0.2,None,0.5))
    A.items.append((pop(1,'Mundugumor','entrambi i sessi aggressivi e competitivi','#FFDCC6','#C2410C'),A.lead+A.V.t("tra i mundugumor")-0.2,None,0.5))
    A.items.append((pop(2,'Ciambuli','ruoli invertiti: donne pragmatiche e dirette, uomini emotivi e attenti alla cura del corpo','#EBE3F7','#6D28D9'),A.lead+A.V.t("tra i ciambuli")-0.2,None,0.5))
    def top(d,im): label(d,(100,190+0),'Margaret Mead · Nuova Guinea',font(FM,34),anchor='la',col='#5F6B86')
    A.items.append((L_(top),A.lead+A.V.t("margaret mead")-0.3,None,0.5))
    def concl(d,im):
        rr(d,(100,620,1820,720),22,fill='white',outline=GIA,width=8)
        label(d,(960,648),'i tratti legati al genere non sono biologicamente predeterminati',font(FB,42),bg=None)
    A.items.append((L_(concl),A.lead+A.V.t("la conclusione")-0.2,None,0.5))
    return A.build()
if __name__=='__main__':
    import sys,json
    R={}
    for k in sys.argv[1:]: R[k]=globals()[k]()
    json.dump({k:{kk:vv for kk,vv in v.items() if kk!='voice'} for k,v in R.items()},open('/home/user/work/pieces/ap_%s.json'%'_'.join(sys.argv[1:]),'w'),default=str)
