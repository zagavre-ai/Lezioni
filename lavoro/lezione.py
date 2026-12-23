# Specifica della lezione moda-ideazione-III-IV-lez07 (Il costume romano)
S='/tmp/claude-0/s/241257590435/scratchpad'
TAG='moda-ideazione-III-IV-lez07'
MATERIA='Ideazione, progettazione e industrializzazione dei prodotti di moda'
TITOLO='Il costume romano'
VIDEO=f'{S}/lez/Lezione 7/Lezione 7 - Il cotume romano.mp4'
PDF=f'{S}/lez/Lezione 7/Lezione 7 - Il costume romano.pdf'
SIGLA='/home/user/Lezioni/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'
SIGLA_FIN='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
SUONI='/home/user/Lezioni/kit/suoni'
W=f'{S}/w'            # lavoro
VOX=f'/home/user/Lezioni/lavoro/vox'   # voci Kore (da ramo voci-)
IMGD=f'/home/user/Lezioni/lavoro/img'  # acquerelli (da ramo voci-)
# argomenti: titolo, parole chiave (max 5), pezzi della prof [(da,a)] in secondi originali, approfondimenti dopo ogni pezzo
ARG=[
 dict(n=1,titolo='La civiltà romana e le fibre dei vestiti',kw=['Regia, repubblica, impero','Patrizi e plebei','Indumenta e amictus','Lana, lino, cotone, seta, bisso','Seta e porpora'],
      pezzi=[(0.85,409.85),(409.85,728.75)],ins=['A1','A2'],map='M1',rip='R1'),
 dict(n=2,titolo="L'abbigliamento maschile",kw=['Tunica','Clavi','Toga','Mantelli','Calcei'],
      pezzi=[(728.75,953.41),(953.41,1142.83)],ins=['A3',None],map='M2',rip='R2'),
 dict(n=3,titolo="L'abbigliamento femminile e la cosmesi",kw=['Stola e cingulum','Palla','Capsae','Mundus Muliebris','Calamistrum'],
      pezzi=[(1142.83,1363.44)],ins=['A4'],map='M3',rip='R3'),
 dict(n=4,titolo="Il costume nelle opere d'arte",kw=['Augusto sommo sacerdote','Toga sinus','Augusto di Prima Porta','Nobildonna di Pompei','Diploide'],
      pezzi=[(1363.44,1647.66)],ins=['A5'],map='M5',rip='R4'),
 dict(n=5,titolo='Il costume nei dettagli',kw=['Lunghezza della tunica','Tipi di toga','Lorica','Bulla','Gioielli'],
      pezzi=[(1647.66,1866.54),(1866.54,2085.46),(2085.46,2414.32)],ins=['A6','A7','A8'],map='M4',rip='R5'),
 dict(n=6,titolo='Il togato di età repubblicana',kw=['Catone il Censore','Toga virilis','Toga sinus','Umbo e sinus'],
      pezzi=[(2414.32,2669.1)],ins=['A9'],map=None,rip='R6'),
]
PARTI=[[1,2,3,4,5],[6]]
# pause della prof >1,2 s tra due frasi, accorciate a 0,6 s (inizio, fine del silenzio)
PAUSE=[(894.24,896.01),(1064.71,1065.96),(1130.91,1132.58),(1220.48,1221.99),(2555.71,2557.0)]
# immagini del PDF della prof per pagina (indice pptx)
IMG_PAG={12:[2],13:[3],14:[4],15:[5,6],16:[7,8,9],17:[10,11,12],19:[13,14],21:[15,16,17],22:[18,19,20],23:[21],24:[22],25:[23,24]}
