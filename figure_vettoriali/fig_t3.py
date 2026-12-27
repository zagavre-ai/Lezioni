from figlib import *
from gonnafasi import *
FIGS=[dict(slug='T3_fase1',title='Fase 1: mappa di trasformazione',build=lambda:fase1(True,3),voice='FIG_3_FASE1'),
      dict(slug='T3_fase2',title='Fase 2: chiusura totale della ripresa e rotazione',build=lambda:fase2(True,3),voice='FIG_3_FASE2'),
      dict(slug='T3_fase3',title='Fase 3: sagoma ottenuta dalla trasformazione',build=lambda:fase3(True,3,'Gonna 1b'),voice='FIG_3_FASE3')]
