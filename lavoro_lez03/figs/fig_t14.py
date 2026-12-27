from figx_t131415 import *
R=10.8; L=58.0; AD=R+L      # raggio vita 10,8; BD = 58; AD = 68,8
def tracciato():
    f=XFig('Il tracciato della ruota intera')
    f.step('Linea di base: una <b>retta orizzontale</b> con il punto <b>A</b> nel mezzo',
      'Si traccia una retta orizzontale. Il punto A si fissa nel punto di mezzo di questa retta.')
    f.line((-AD,0),(AD,0)); f.pt('A',0,0,-10,-16); f.line((0,-16),(0,-16.01),'#FFFFFF',1)
    f.step('Raggio = circonferenza vita 68 cm ÷ 6,28 = 10,8 cm',
      'Il raggio si calcola dividendo la circonferenza vita per sei virgola ventotto. Per la taglia quarantadue il raggio è dieci virgola otto centimetri.')
    f.hdim(0,R,-9,'10,8 cm',-1,gap=3)
    f.step('Semicirconferenza vita <b>BC</b>: compasso in A con apertura 10,8 cm, arco che incontra la retta in B e in C',
      'Si punta il compasso in A con apertura uguale al raggio e si traccia una semicirconferenza, che incontra la retta nei punti B e C. Questo arco è la vita.')
    f.arc(0,0,R,0,180); f.line((-R,0),(R,0),RED,3,'12 8'); f.pt('B',-R,0,-10,-16); f.pt('C',R,0,-10,-16)
    f.step('Lunghezza gonna <b>BD</b>: da B si fissa il punto D a 58 cm',
      'Partendo dal punto B, si fissa il punto D a una distanza di cinquantotto centimetri, sulla retta.')
    f.pt('D',-AD,0,-12,-16); f.hdim(-AD,-R,5,'58 cm',1,gap=4)
    f.step('Fondo <b>DE</b>: compasso in A con apertura AD, arco che incontra la retta in E',
      'Si punta il compasso in A con apertura AD e si traccia un arco di cerchio che incontra la retta orizzontale nel punto E. Questo arco è il fondo della gonna.')
    f.arc(0,0,AD,0,180); f.pt('E',AD,0,-12,-16)
    f.step('Definizione del drittofilo <b>DF</b>: da A una perpendicolare al segmento DE',
      'Dal punto A si traccia una retta perpendicolare al segmento DE. Questa linea è il centro davanti e dietro, con il suo drittofilo, indicato con DF.')
    f.line((0,0),(0,AD),RED,3,'12 8')
    return f.build()
def sagoma():
    f=XFig('La sagoma della ruota intera')
    pts=arcpts(0,0,AD,180,0)[::-1][::-1]   # da D (sinistra) a E (destra) passando sotto
    pts=arcpts(0,0,AD,180,0)
    f.step('La <b>sagoma</b> è la parte tra l’arco della vita e l’arco del fondo',
      'La sagoma si ricava dal tracciato. È la parte compresa tra l’arco della vita e l’arco del fondo, colorata di azzurro.')
    out=arcpts(0,0,AD,180,0); inn=arcpts(0,0,R,0,180)
    f.poly(out+inn,INK,3,True,BLUE_FILL)
    f.step('Il nome del modello sulla sagoma: <b>Gonna 5.1</b>','Sulla sagoma si scrive il nome del modello: Gonna cinque punto uno.')
    f.rtext(AD*0.55,AD*0.1,'Gonna 5.1',0,30)
    f.step('Il centro davanti e dietro, <b>DF</b>, segnato sulla sagoma',
      'Sulla sagoma si riporta la linea del centro davanti e dietro, con la scritta DF. Serve a posizionare la sagoma sul tessuto.')
    f.line((0,R),(0,AD),'#5A6B8C',3)
    f.rtext(11.2,(R+AD)/2+6,'centro davanti',90,30); f.rtext(4.6,(R+AD)/2+6,'e dietro DF',90,30)
    return f.build()
def ruota():
    f=XFig('Le sagome su una ruota virtuale')
    Ro=73.2; Ri=60.5; gy=4.9
    f.step('Una <b>ruota virtuale</b>: due cerchi e le linee che partono dal centro',
      'Immaginiamo una ruota virtuale, con due cerchi e tante linee che partono dal centro.')
    f.circle(0,0,Ro,INK,2); f.circle(0,0,Ri,INK,2)
    for k in range(16):
        a=math.radians(22.5*k); f.line((0,0),(Ro*math.cos(a),Ro*math.sin(a)),INK,2)
        f.circle(Ro*math.cos(a),Ro*math.sin(a),1.2,INK,2,'','#FFFFFF')
    f.step('La linea orizzontale passa per il centro della ruota','Una linea orizzontale passa per il centro della ruota.')
    f.line((-Ro,0),(Ro,0),INK,3)
    f.step('La prima sagoma sopra la linea: una metà di ruota con la vita al centro',
      'Sopra la linea mettiamo la prima sagoma. È una metà della ruota, con l’arco della vita rivolto verso il centro.')
    ao=math.degrees(math.asin(gy/AD)); ai=math.degrees(math.asin(gy/R))
    top=arcpts(0,0,AD,180+ao,360-ao)+arcpts(0,0,R,360-ai,180+ai)
    f.poly(top,INK,3,True,BLUE_FILL)
    f.step('La seconda sagoma sotto la linea: l’altra metà di ruota',
      'Sotto la linea mettiamo la seconda sagoma, che è l’altra metà della ruota. Insieme, davanti e dietro formano un cerchio perfetto: per questo si chiama ruota intera.')
    bot=arcpts(0,0,AD,ao,180-ao)+arcpts(0,0,R,180-ai,ai)
    f.poly(bot,INK,3,True,BLUE_FILL)
    f.step('Schizzo del davanti e del dietro della gonna a 4/4 di ruota o ruota intera, posizionati su una ruota virtuale',
      'Questo è lo schizzo del davanti e del dietro della gonna a quattro quarti di ruota, posizionati su una ruota virtuale.')
    return f.build()
FIGS=[dict(slug='T14_tracciato',title='Il tracciato della gonna a ruota intera',build=tracciato,voice='FIG_14_TRACCIATO'),
      dict(slug='T14_sagoma',title='La sagoma della gonna a ruota intera',build=sagoma,voice='FIG_14_SAGOMA'),
      dict(slug='T14_ruota',title='Davanti e dietro su una ruota virtuale (ruota intera)',build=ruota,voice='FIG_14_RUOTA')]
