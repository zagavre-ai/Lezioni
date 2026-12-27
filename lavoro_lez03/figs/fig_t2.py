from figlib import *
from gonnafasi import *
FIGS=[dict(slug='T2_fase1',title='Fase 1: mappa di trasformazione',build=lambda:fase1(False,2),voice='FIG_2_FASE1'),
      dict(slug='T2_fase2',title='Fase 2: chiusura parziale della ripresa e rotazione',build=lambda:fase2(False,2),voice='FIG_2_FASE2'),
      dict(slug='T2_fase3',title='Fase 3: sagoma ottenuta dalla trasformazione',build=lambda:fase3(False,2,'Gonna 1a'),voice='FIG_2_FASE3')]
