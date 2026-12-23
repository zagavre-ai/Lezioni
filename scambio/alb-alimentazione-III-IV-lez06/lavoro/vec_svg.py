# Schemi del docente ridisegnati in vettoriale (stesse parole). Ogni schema = SVG 1290x700.
FONT="font-family:Figtree,sans-serif"
def wrapsvg(body,w=1290,h=700): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def T(x,y,t,s=30,w=400,fill='#0B1530',anchor='start',fam='Fig'):
    return f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" style="font-family:Figtree">{t}</text>'
def L(x1,y1,x2,y2,c='#0B1530',w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def codice():
    b='<defs><radialGradient id="g" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#E8B48A"/><stop offset="1" stop-color="#B9703A"/></radialGradient></defs>'
    b+='<ellipse cx="645" cy="350" rx="215" ry="285" fill="url(#g)" stroke="#8a4a1f" stroke-width="3"/>'
    # riquadri codice
    b+='<rect x="480" y="320" width="330" height="58" rx="6" fill="#F7E4D0" stroke="#0B1530" stroke-width="3"/>'+T(645,362,'0 IT 045 TO 001',36,700,anchor='middle',fam='FigB')
    b+='<rect x="520" y="398" width="250" height="52" rx="6" fill="#F7E4D0" stroke="#0B1530" stroke-width="3"/>'+T(645,436,'ENTRO GG/MM',32,700,anchor='middle',fam='FigB')
    # callout
    b+=T(10,70,'Tipologia di',27,700,'#2060AF','start','FigB')+T(10,102,'allevamento:',27,700,'#2060AF','start','FigB')
    for i,t in enumerate(['0 = biologico','1 = all’aperto','2 = a terra','3 = in gabbia']): b+=T(10,148+i*34,t,28)
    b+=L(150,190,478,340)
    b+=T(380,40,'Stato di produzione:',27,700,'#2060AF','start','FigB')+T(380,72,'IT = Italia',27)+L(520,86,560,322)
    b+=T(760,40,'Codice Istat del',27,700,'#2060AF','start','FigB')+T(760,72,'comune di produzione',27,700,'#2060AF','start','FigB')+L(790,86,690,322)
    b+=T(930,150,'Provincia',27,700,'#2060AF','start','FigB')+T(930,182,'di produzione',27,700,'#2060AF','start','FigB')+L(930,170,745,325)
    b+=T(960,250,'Allevamento',27,700,'#2060AF','start','FigB')+T(960,282,'di deposizione',27,700,'#2060AF','start','FigB')+L(960,285,785,330)
    b+=T(900,430,'Termine minimo',27,700,'#2060AF','start','FigB')+T(900,462,'di conservazione',27,700,'#2060AF','start','FigB')+T(900,494,'o in alternativa',27,700,'#2060AF','start','FigB')+T(900,526,'data di scadenza',27,700,'#2060AF','start','FigB')+L(895,440,772,426)
    return wrapsvg(b)
def bicchiere(x,y,label,eggy,arrow,tilt=0):
    b=f'<path d="M{x} {y} L{x+30} {y+380} Q{x+130} {y+410} {x+230} {y+380} L{x+260} {y} Z" fill="#DCEEFB" stroke="#2060AF" stroke-width="4" opacity="0.9"/>'
    b+=f'<path d="M{x+6} {y+50} L{x+32} {y+380} Q{x+130} {y+408} {x+228} {y+380} L{x+254} {y+50} Z" fill="#9FCBEF" opacity="0.55"/>'
    b+=f'<ellipse cx="{x+130}" cy="{eggy}" rx="52" ry="68" fill="#C9833F" stroke="#8a4a1f" stroke-width="3" transform="rotate({tilt} {x+130} {eggy})"/>'
    if arrow=='down': b+=f'<path d="M{x+130} {y+60} v70 m-26 -26 l26 26 l26 -26" stroke="#1D4ED8" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    if arrow=='up': b+=f'<path d="M{x+130} {y+150} v-70 m-26 26 l26 -26 l26 26" stroke="#1D4ED8" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=T(x+130,y+470,label,40,700,'#0B1530','middle','FigB')
    return b
def salina():
    b=bicchiere(60,80,'Fresco',360,'down')+bicchiere(515,80,'Stantio',260,None,0)+bicchiere(970,80,'Vecchio',165,'up',-12)
    return wrapsvg(b,1290,700)
def box(x,y,w,h,t,bold=False,s=28,fill='#fff',stroke='#0B1530',lines=None):
    b=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
    ls=lines or [t]
    for i,l in enumerate(ls): b+=T(x+w/2,y+h/2+ (i-(len(ls)-1)/2)*s*1.25+s*0.35,l,s,700 if bold else 500,'#0B1530','middle','FigB' if bold else 'FigS')
    return b
def arrow(x1,y1,x2,y2,label=None,lx=0,ly=0,rot=0):
    import math
    b=L(x1,y1,x2,y2,'#0B1530',4)
    a=math.atan2(y2-y1,x2-x1); 
    b+=f'<path d="M{x2} {y2} l{-16*math.cos(a-0.45)} {-16*math.sin(a-0.45)} M{x2} {y2} l{-16*math.cos(a+0.45)} {-16*math.sin(a+0.45)}" stroke="#0B1530" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if label:
        b+=f'<text x="{lx}" y="{ly}" font-size="24" font-weight="500" fill="#0B1530" text-anchor="middle" transform="rotate({rot} {lx} {ly})" style="font-family:Figtree">{label}</text>'
    return b
def lab(x,y,lines,anchor='start',s=23):
    return ''.join(T(x,y+k*(s+5),l,s,500,'#0B1530',anchor,'FigS') for k,l in enumerate(lines))
def latte():
    b=box(480,40,200,76,'',True,28,'#DCEEFB','#2060AF',['LATTE','INTERO'])
    b+=arrow(480,78,330,78)+lab(235,50,['risanamento','e trattamento','termico'],'middle',22)
    b+=arrow(235,128,235,250)
    b+=box(20,250,400,310,'',False,26,'#fff','#2060AF')
    b+=T(40,292,'LATTE:',28,700,'#0B1530','start','FigB')
    for i,t in enumerate(['pastorizzato','fresco pastorizzato','fresco pastorizzato di alta qualità','UHT','sterilizzato','vari tipi di latte modificato']): b+=T(50,334+i*38,'• '+t,23,500,'#0B1530','start','FigS')
    b+=arrow(560,116,560,300)+lab(548,190,['fermentazione','del lattosio'],'end',22)
    b+=box(485,300,150,66,'Yogurt',False,28,'#fff','#2060AF')
    b+=arrow(640,116,830,300)+lab(712,170,['coagulazione','della caseina'],'end',22)
    b+=box(740,300,200,66,'Formaggio',False,28,'#fff','#2060AF')
    b+=arrow(840,366,840,560)+lab(855,430,['coagulazione','proteine','del siero'],'start',22)
    b+=box(740,560,200,70,'Ricotta',True,28,'#fff','#2060AF')
    b+=arrow(680,78,1010,78)+T(845,60,'centrifugazione',22,500,'#0B1530','middle','FigS')
    b+=box(1010,40,200,76,'Panna',True,28,'#fff','#2060AF')
    b+=arrow(1060,116,1060,300)+lab(1050,190,['zangolatura'],'end',22)
    b+=box(985,300,150,66,'Burro',False,28,'#fff','#2060AF')
    b+=arrow(1185,116,1185,560)+lab(1172,450,['coagulazione','acida'],'end',22)
    b+=box(1075,560,200,70,'Mascarpone',True,28,'#fff','#2060AF')
    return wrapsvg(b,1290,700)
if __name__=='__main__':
    import sys; sys.path.insert(0,'.')
    import slide
    for n,f in (('codice',codice),('salina',salina),('latte',latte)):
        svg=f()
        open(f'vec/{n}.svg','w').write(svg)
        h=f'<html><head><style>{slide.CSS}</style></head><body style="background:#fff">{svg}</body></html>'
        slide.shot(h,f'vec/{n}.png')
