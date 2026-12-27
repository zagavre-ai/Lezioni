from common import *
OR=(239,125,37); LG=(182,217,185); DG=(112,189,133); GL=(58,102,68); GR=(38,38,38); TX=(64,64,64)
lines=['Per la realizzazione delle interfodere del cappotto a doppio petto con revers a lancia si prevede l’utilizzo di un tipo di','interfodera molto leggera da inserire sul davanti, sul fianchetto davanti, sulla paramontura davanti, sul sottocollet-','to e sul sopracolletto mediante apposite sagome.',
'Per il davanti, il fianchetto e la paramontura davanti si utilizzano le sagome al netto alle quali vanno aggiunti 0,5','cm di cucitura lungo tutto il perimetro e 5 cm al fondo per l’orlo.',
'Per il sottocolletto e il sopracolletto si utilizzano le sagome al netto alle quali si aggiungono 0,5 cm di cucitura. Si','mantiene il sottocolletto in sbieco e il sopracolletto in diritto filo sul centro dietro.',
"I fondi del dietro e delle maniche devono essere sostenuti per evitare l'effetto “ondeggiante”. Tali rinforzi devono","essere più alti dell’orlo per evitare sovrapposizioni (tessuto e rinforzo) che produrrebbero l'effetto “lucido” durante",'lo stiro, per cui per il dietro si applicano delle strisce termoadesive, pronte in commercio, alte 7 cm, mentre per le','maniche delle strisce termoadesive alte 5 cm.']
text=[T((450,4,790,30),'SAGOME DELLE INTERFODERE',OR,w=800,tol=90,wfit=1.05),
      T((14,1158,1244,1424),lines,TX,w=400,tol=90,block=True,wfit=1.05)]
CFGS=[dict(n=24,src=M%24,out=OUT%24,text=text,min_size=0,
 fills=[dict(name='verde',rgb=LG,eps=1.4,minarea=250,cut_white=5,grow_under=4),dict(name='verde_scuro',rgb=DG,eps=1.2,minarea=250,ring=17,wscale=0.9,near=1,near_d=60)],
 lines=[dict(name='bordo',rgb=GL,tol=60,tmin=0.3,hair=True,sat=(20,160),notred=25,minlen=8,mincomp=30,spur=16,eps=1.8,sm=5,dots=False,perpath_minlen=14),
        dict(name='grigio',rgb=GR,tol=50,tmin=0.2,hair=True,sat=(0,25),notred=25,inside=3,minlen=3,mincomp=8,spur=6,eps=1.4,dots=False),
        dict(name='arancio',rgb=OR,hue=(0,2,100),tol=60,tmin=0.3,hair=True,only_white=True,minlen=1,mincomp=6,dots=True,spur=3)])]
