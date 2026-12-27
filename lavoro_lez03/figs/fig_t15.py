from figx_t131415 import *
LAB_DAV='centro dietro DF'   # come scritto dalla prof sulla sagoma del DAVANTI (probabile refuso: vedi rapporto)
UA=21.0
AB=25.2; BC=8.4; E_Y=53.0; HEM0=58.0; C_Y=AB-BC
def dati(back):
    if back:
        return dict(BD=10.4, dx=1,
          waist=[(-18.2,-1.0),(-9.2,0.1),(-7.4,0.2),(0,0)], dart=((-9.2,0.1),(-7.4,0.2),(-10.8,12.3)),
          side=[(-18.2,-1.0),(-21.3,10.7),(-22.8,18.0),(-25.0,52.1)],
          hem=[(-25.0,52.1),(-11.6,53.4),(0,E_Y)], hem0=[(-25.3,57.9),(-12.5,58.2),(0,58.0)],
          ccurve=[(0,C_Y),(1.0,C_Y+2.5),(3.3,C_Y+5.4),(6.8,C_Y+7.6),(10.4,AB)],
          lab=dict(A=(14,-12),B=(-34,12),C=(14,8),D=(12,12),E=(-34,34),F=(12,12)),
          title='dietro', gonna='Gonna 6', txt=(-11.9,21.2), dfx=2.2, dfname='centro dietro DF',
          step_say=dict(D="Dal punto B si traccia una retta perpendicolare ad AB, lunga un quinto della semicirconferenza bacino, più un centimetro di vestibilità. La semicirconferenza bacino è quarantasette centimetri: un quinto più un centimetro fa dieci virgola quattro centimetri. Si fissa il punto D."),
          dchip='Larghezza cavallo <b>BD</b>: perpendicolare ad AB, lunga 1/5 della semicirconferenza bacino (47 cm) + 1 cm di vestibilità = 10,4 cm', dlab='10,4 cm')
    return dict(BD=5.2, dx=-1,
          waist=[(0,0),(8.5,-0.2),(10.5,-0.4),(18.5,-1.6)], dart=((8.5,-0.2),(10.5,-0.4),(11.6,9.4)),
          side=[(18.5,-1.6),(24.7,10.5),(26.1,18.7),(29.6,51.6)],
          hem=[(-5.2,E_Y),(0,E_Y),(13.3,53.5),(29.6,51.6)], hem0=[(0,58.0),(13.3,58.3),(29.9,57.0)],
          ccurve=[(0,C_Y),(-0.5,C_Y+2.5),(-1.7,C_Y+5.4),(-3.4,C_Y+7.6),(-5.2,AB)],
          lab=dict(A=(-32,-12),B=(12,12),C=(14,-4),D=(-32,12),E=(12,30),F=(-32,12)),
          title='davanti', gonna='Gonna 6', txt=(14.5,21.0), dfx=2.2, dfname=LAB_DAV,
          step_say=dict(D="Dal punto B si traccia una retta perpendicolare ad AB, lunga un decimo della semicirconferenza bacino, più zero virgola cinque centimetri di vestibilità. La semicirconferenza bacino è quarantasette centimetri: un decimo più zero virgola cinque fa cinque virgola due centimetri. Si fissa il punto D."),
          dchip='Larghezza cavallo <b>BD</b>: perpendicolare ad AB, lunga 1/10 della semicirconferenza bacino (47 cm) + 0,5 cm di vestibilità = 5,2 cm', dlab='5,2 cm')
def mappa(back):
    d=dati(back); BD=d['BD']; m=d['dx']; L=d['lab']; nm='dietro' if back else 'davanti'
    f=XFig('La mappa del '+nm)
    xm=30 if back else -14     # margine bianco per dimensioni e scritte
    # --- 1 base
    f.step('La <b>base</b>: il tracciato della gonna con piccola svasatura e ripresa (scheda operativa 1a)',
      'Si parte dal tracciato della gonna con piccola svasatura e ripresa, la scheda operativa uno a. Su questa base si fanno le trasformazioni per il '+nm+' della gonna pantalone.')
    f.poly(d['waist']); a,b,ap=d['dart']
    f.poly([a,ap,b]); f.line(((a[0]+b[0])/2,(a[1]+b[1])/2),ap,RED,3,'10 7')
    f.curve(d['side']); sb=d['side'][-1]; f.line(sb,(d['hem0'][0][0] if back else d['hem0'][-1][0],d['hem0'][0][1] if back else d['hem0'][-1][1]),RED,3,'12 8')
    f.curve(d['hem0'],RED,3,'12 8'); f.line((0,0),(0,HEM0),RED,3,'12 8'); f.pt('A',0,0,*L['A'])
    f.line((xm,0),(xm,0.01),'#FFFFFF',1); f.line((-xm if back else -xm,0),(-xm,0.01),'#FFFFFF',1)
    # --- 2 E
    f.step('Lunghezza <b>AE</b>: dalla linea del fondo base si sale di 5 cm e si fissa il punto <b>E</b>',
      'Lunghezza, AE. Dalla linea del fondo della base si sale di cinque centimetri, e si fissa il punto E.')
    f.pt('E',0,E_Y,*L['E']); f.vdim(m*0+(17 if back else -12),E_Y,HEM0,'5 cm',1 if back else -1)
    if back: f.curve(d['hem'])
    else: f.curve(d['hem'][1:])
    # --- 3 B
    f.step('Livello inforcatura <b>AB</b>: da A si scende di UA × 1,2 (UA, cioè unità antropometrica, = 21 cm) = 25,2 cm',
      'Livello inforcatura, AB. Dal punto A si scende di una misura uguale a U A per uno virgola due. U A significa unità antropometrica, ed è ventuno centimetri. Si arriva a venticinque virgola due centimetri e si fissa il punto B.')
    f.pt('B',0,AB,*L['B']); f.vdim(17 if back else -12,0,AB,'25,2 cm',1 if back else -1)
    # --- 4 C
    f.step('Linea del cavallo <b>BC</b>: da B si sale di 1/3 di AB = 8,4 cm',
      'Linea del cavallo, BC. Dal punto B si sale di un terzo della lunghezza del segmento AB, cioè otto virgola quattro centimetri, e si individua il punto C.')
    f.line((0,0),(0,C_Y)); f.pt('C',0,C_Y,*L['C']); f.vdim(25 if back else -18,C_Y,AB,'8,4 cm',1 if back else -1)
    # --- 5 D
    f.step(d['dchip'],d['step_say']['D'])
    f.line((0,AB),(m*-1*-BD if False else (BD if back else -BD),AB),RED,3,'12 8'); f.pt('D',(BD if back else -BD),AB,*L['D'])
    f.hdim(0,(BD if back else -BD),AB+5,d['dlab'],after=True)
    # --- 6 curva CD
    f.step('Si unisce <b>C</b> con <b>D</b> con una linea curva adeguata','Si unisce il punto C con il punto D con una linea curva adeguata.')
    f.curve(d['ccurve'])
    # --- 7 EF, DF
    xe=(BD if back else -BD)
    f.step('Da <b>E</b> il segmento <b>EF</b>, parallelo e uguale a BD; infine si unisce <b>D</b> con <b>F</b>',
      'Dal punto E si traccia il segmento E F, parallelo e uguale a B D. Infine si unisce D con F. La mappa è completa.')
    f.pt('F',xe,E_Y,*L['F']); f.line((0,E_Y),(xe,E_Y)); f.line((xe,AB),(xe,E_Y))
    return f.build()
def sagoma(back):
    d=dati(back); nm='dietro' if back else 'davanti'; xe=d['BD'] if back else -d['BD']
    f=XFig('La sagoma del '+nm)
    if back: bottom=crpts(d['hem'][::-1]) ; left=crpts(d['side'][::-1])  # non usato
    # contorno chiuso: A -> vita -> fianco -> fondo -> F -> D -> curva CD -> C -> A
    waist=d['waist'] if not back else d['waist']
    if back:
        pts=[(0,0)]+[(-7.4,0.2),d['dart'][2],(-9.2,0.1)]+crpts(d['side'])[0:1]+crpts(d['side'])[1:]+crpts(d['hem'])[1:]+[(xe,E_Y),(xe,AB)]+crpts(d['ccurve'][::-1])[1:]
    else:
        pts=[(0,0),(8.5,-0.2),d['dart'][2],(10.5,-0.4)]+crpts(d['side'])+crpts(d['hem'][::-1])[1:]+[(-5.2,E_Y),(-5.2,AB)]+crpts(d['ccurve'][::-1])[1:]
        pts=[(0,0),(8.5,-0.2),d['dart'][2],(10.5,-0.4)]+crpts(d['side'])+crpts(d['hem'][1:][::-1])[1:]+[(0,E_Y),(-5.2,E_Y),(-5.2,AB)]+crpts(d['ccurve'][::-1])[1:]
    f.step('La <b>sagoma del '+nm+'</b> si ricava dalla mappa: contorno pieno, con la ripresa aperta',
      'La sagoma del '+nm+' si ricava dalla mappa. Si prende solo il contorno pieno, e la ripresa resta aperta.')
    f.poly(pts,INK,3,True,BLUE_FILL)
    f.step('Il nome del modello: <b>Gonna 6</b>','Sulla sagoma si scrive il nome del modello: Gonna sei.')
    f.rtext(d['txt'][0],d['txt'][1],'Gonna 6',0,30)
    f.step('Il drittofilo <b>DF</b>: la linea del centro, da C fino al fondo','Si riporta la linea del centro, dal punto C fino al fondo. È il drittofilo, indicato con DF, che serve per posizionare la sagoma sul tessuto.')
    f.line((0,C_Y),(0,E_Y),'#5A6B8C',3)
    f.rtext(d['dfx']*(1 if back else 1)+ (0 if back else 0),(C_Y+E_Y)/2,d['dfname'],90,30)
    return f.build()
FIGS=[dict(slug='T15_dietro',title='La mappa del dietro della gonna pantalone',build=lambda:mappa(True),voice='FIG_15_DIETRO'),
      dict(slug='T15_sagoma_dietro',title='La sagoma del dietro della gonna pantalone',build=lambda:sagoma(True),voice='FIG_15_SAGOMA_DIETRO'),
      dict(slug='T15_davanti',title='La mappa del davanti della gonna pantalone',build=lambda:mappa(False),voice='FIG_15_DAVANTI'),
      dict(slug='T15_sagoma_davanti',title='La sagoma del davanti della gonna pantalone',build=lambda:sagoma(False),voice='FIG_15_SAGOMA_DAVANTI')]
