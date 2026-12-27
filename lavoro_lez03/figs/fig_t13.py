from figx_t131415 import *
R=10.8; AB=21.6; L=58.0; AD=AB+L          # raggio vita, AB = 2 x raggio, lunghezza gonna, AD
def tracciato():
    f=XFig('Il tracciato della mezza ruota')
    f.step('Angolo retto con origine in <b>A</b>: due semirette perpendicolari',
      'Si parte dal punto A. Da A si tracciano due semirette perpendicolari: una scende in verticale e una va verso destra.')
    f.line((0,0),(0,AD)); f.line((0,0),(AD,0)); f.pt('A',0,0,-34,-12); f.line((-25,0),(-25,0.01),'#FFFFFF',1)
    f.step('Livello vita <b>AB</b>: da A si scende di 21,6 cm (raggio 10,8 cm × 2)',
      'Il raggio della vita è dieci virgola otto centimetri. Dal punto A si scende sulla verticale di due volte il raggio, cioè ventuno virgola sei centimetri, e si fissa il punto B.')
    f.pt('B',0,AB,-34,10); f.vdim(-7,0,AB,'21,6 cm')
    f.step('Semicirconferenza vita <b>BC</b>: compasso in A con apertura AB, arco fino all’orizzontale',
      'Si punta il compasso in A con apertura AB e si traccia un arco di cerchio, fino a incontrare l’orizzontale nel punto C. Questo arco è la vita.')
    f.arc(0,0,AB,0,90); f.pt('C',AB,0,-4,-14)
    f.step('Lunghezza gonna <b>BD</b>: da B si scende di 58 cm',
      'Dal punto B si scende di cinquantotto centimetri sulla verticale, e si fissa il punto D. Questa è la lunghezza della gonna.')
    f.pt('D',0,AD,-34,14); f.vdim(-7,AB,AD,'58 cm')
    f.step('Fondo <b>DE</b>: compasso in A con apertura AD, arco fino all’orizzontale',
      'Si punta di nuovo il compasso in A, questa volta con apertura AD, e si traccia un secondo arco fino all’orizzontale. Dove la incontra c’è il punto E. Questo arco è il fondo della gonna.')
    f.arc(0,0,AD,0,90); f.pt('E',AD,0,-4,-14)
    f.step('Si uniscono <b>B</b> e <b>C</b> con una retta e si trova il punto medio <b>F</b>',
      'Si uniscono B e C con una retta, e si trova il punto medio F.')
    for a,b in(((0,0),(0,AB)),((0,0),(AB,0)),((0,AB),(AB,0))): f.line(a,b,RED,3,'12 8')
    m=AB/2; f.pt('F',m,m,-10,46)
    f.step('Da <b>A</b>, passando per <b>F</b>, una linea fino al fondo: centro davanti e dietro, drittofilo DF',
      'Si traccia una linea che parte da A, passa per F e arriva fino al fondo. Questa linea è il centro davanti e dietro, con il suo drittofilo, indicato con DF.')
    g=AD/math.sqrt(2); f.line((0,0),(g,g),RED,3,'12 8')
    return f.build()
def sagoma():
    f=XFig('La sagoma della mezza ruota')
    outer=arcpts(0,0,AD,0,90); inner=arcpts(0,0,AB,90,0)
    f.step('La <b>sagoma</b> si ricava dal tracciato: è la parte tra l’arco della vita e l’arco del fondo',
      'La sagoma si ricava dal tracciato. È la parte compresa tra l’arco della vita e l’arco del fondo, ed è colorata di azzurro.')
    f.poly(outer+inner,INK,3,True,BLUE_FILL)
    f.step('Il nome del modello sulla sagoma: <b>Gonna 5</b>','Sulla sagoma si scrive il nome del modello: Gonna cinque.')
    f.rtext(AD*0.55,AD*0.1,'Gonna 5',0,30)
    f.step('Il centro davanti e dietro, <b>DF</b>, segnato sulla sagoma',
      'Sulla sagoma si riporta la linea del centro davanti e dietro, con la scritta DF. Questo drittofilo serve a posizionare la sagoma sul tessuto.')
    a=AB*math.cos(math.pi/4); b=AD*math.cos(math.pi/4)
    f.line((a,a),(b,b),'#5A6B8C',3)
    f.rtext((a+b)/2+3.2,(a+b)/2-3.2,'centro davanti e dietro DF*',45,30)
    f.step('* il DF è considerato come DF di posizionamento sul tessuto e non di costruzione del tracciato',
      'Attenzione: il drittofilo DF è quello di posizionamento sul tessuto. Non serve per costruire il tracciato.')
    return f.build()
def ruota():
    f=XFig('Le sagome su una ruota virtuale')
    Ro=88.4; Ri=72.9; sx=3.4; sy=4.0
    f.step('Una <b>ruota virtuale</b>: due cerchi e le linee che partono dal centro',
      'Immaginiamo una ruota virtuale, con due cerchi e tante linee che partono dal centro.')
    f.circle(0,0,Ro,INK,2); f.circle(0,0,Ri,INK,2)
    for k in range(16):
        a=math.radians(22.5*k); f.line((0,0),(Ro*math.cos(a),Ro*math.sin(a)),INK,2)
        f.circle(Ro*math.cos(a),Ro*math.sin(a),1.4,INK,2,'','#FFFFFF')
    f.step('La linea orizzontale passa per il centro della ruota','Una linea orizzontale passa per il centro della ruota.')
    f.line((-Ro,0),(Ro,0),INK,3)
    f.step('Il <b>dietro</b> a sinistra: un quarto di ruota con l’arco della vita',
      'Sotto la linea mettiamo il dietro, a sinistra. È un quarto di ruota, con l’arco della vita rivolto verso il centro.')
    left=arcpts(-sx,sy,AD,90,180)+arcpts(-sx,sy,AB,180,90)
    f.poly(left,INK,3,True,BLUE_FILL)
    f.step('Il <b>davanti</b> a destra: l’altro quarto di ruota',
      'A destra mettiamo il davanti, che è l’altro quarto di ruota. Insieme, davanti e dietro, coprono esattamente la metà della ruota: per questo si chiama mezza ruota.')
    right=arcpts(sx,sy,AD,0,90)+arcpts(sx,sy,AB,90,0)
    f.poly(right,INK,3,True,BLUE_FILL)
    f.step('Schizzo del davanti e del dietro della gonna a 2/4 di ruota o mezzaruota, posizionati su una ruota virtuale',
      'Questo è lo schizzo del davanti e del dietro della gonna a due quarti di ruota, posizionati su una ruota virtuale.')
    return f.build()
FIGS=[dict(slug='T13_tracciato',title='Il tracciato della gonna a mezzaruota',build=tracciato,voice='FIG_13_TRACCIATO'),
      dict(slug='T13_sagoma',title='La sagoma della gonna a mezzaruota',build=sagoma,voice='FIG_13_SAGOMA'),
      dict(slug='T13_ruota',title='Davanti e dietro su una ruota virtuale (mezzaruota)',build=ruota,voice='FIG_13_RUOTA')]
