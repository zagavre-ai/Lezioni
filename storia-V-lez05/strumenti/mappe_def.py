# Mappe del docente (Storia V lez. 5), stesse parole e stessa struttura. cat: C centrale, D date/sequenze, K parola chiave, E esempi/opere, L conseguenze
# nodo: (id, cx, cy, w, h, testo, cat, bold)   arco: (id, [punti], etichetta, (lx,ly))   passi: lista di liste di id (nodi e archi) nell'ordine della voce
MAPPE = {}

def M(nome, titolo, nodi, archi, passi, legenda=True):
    MAPPE[nome] = dict(titolo=titolo, nodi=nodi, archi=archi, passi=passi)

# colonne 390/960/1530 ; box 500x100
M('febbraio', 'Come avviene la Rivoluzione di febbraio?',
  [('n0', 675, 360, 760, 100, 'LE DIFFICOLTÀ DELLA GUERRA', 'C', True),
   ('n1', 675, 560, 560, 100, 'rivoluzione (marzo 1917)', 'D', True),
   ('n2', 390, 790, 500, 100, 'il governo provvisorio', 'K', False),
   ('n3', 960, 790, 440, 100, 'i soviet', 'K', False),
   ('n4', 1530, 790, 500, 100, 'il rientro di Lenin', 'K', False),
   ('n5', 390, 985, 500, 100, 'proseguire la guerra', 'K', False),
   ('n6', 960, 985, 440, 100, 'pace immediata', 'K', False),
   ('n7', 1530, 985, 500, 130, 'la possibilità di una rivoluzione socialista', 'L', False)],
  [('a01', [(675, 410), (675, 510)], 'causano una', (675, 460)),
   ('a12', [(675, 610), (675, 715), (390, 715), (390, 740)], 'dalla quale nascono', (675, 662)),
   ('a13', [(675, 715), (960, 715), (960, 740)], None, None),
   ('a14', [(955, 560), (1530, 560), (1530, 740)], 'che provoca', (1240, 560)),
   ('a25', [(390, 840), (390, 935)], 'che intende', (390, 888)),
   ('a36', [(960, 840), (960, 935)], 'che vogliono una', (960, 888)),
   ('a47', [(1530, 840), (1530, 920)], 'che sostiene', (1530, 880))],
  [['n0'], ['a01', 'n1'], ['a12', 'n2'], ['a25', 'n5'], ['a13', 'n3'], ['a36', 'n6'], ['a14', 'n4'], ['a47', 'n7']])

M('ottobre', 'Come si svolge la Rivoluzione di ottobre?',
  [('n0', 600, 360, 700, 100, 'LA RIVOLUZIONE DI OTTOBRE', 'C', True),
   ('n1', 600, 580, 640, 100, 'un governo bolscevico', 'D', True),
   ('n2', 330, 840, 500, 110, 'la pace immediata', 'K', False),
   ('n3', 960, 840, 560, 140, 'la distribuzione della terra ai contadini', 'K', False),
   ('n4', 1560, 840, 500, 110, 'caratteri autoritari', 'L', False)],
  [('a01', [(600, 410), (600, 530)], 'porta a', (600, 470)),
   ('a12', [(600, 630), (600, 725), (330, 725), (330, 785)], 'che decide', (600, 678)),
   ('a13', [(600, 725), (960, 725), (960, 770)], None, None),
   ('a14', [(920, 580), (1560, 580), (1560, 785)], 'che assume', (1240, 580))],
  [['n0'], ['a01', 'n1'], ['a12', 'n2'], ['a13', 'n3'], ['a14', 'n4']])

M('guerra_civile', 'Come si svolge la guerra civile russa?',
  [('n0', 780, 340, 780, 100, 'LA GUERRA CIVILE (1918-1920)', 'C', True),
   ('n1', 390, 650, 500, 100, 'le armate bianche', 'K', False),
   ('n2', 960, 650, 440, 100, "l'Armata rossa", 'K', False),
   ('n3', 1530, 650, 520, 100, 'il comunismo di guerra', 'K', True),
   ('n4', 390, 880, 500, 100, 'generali zaristi', 'E', False),
   ('n5', 960, 880, 440, 100, 'Trockij', 'E', False),
   ('n6', 1530, 880, 520, 140, 'risultati economici disastrosi', 'L', False)],
  [('a01', [(780, 390), (780, 500), (390, 500), (390, 600)], 'vede scontrarsi', (780, 445)),
   ('a02', [(780, 500), (960, 500), (960, 600)], None, None),
   ('a03', [(1170, 340), (1530, 340), (1530, 600)], 'viene affrontata con', (1530, 470)),
   ('a14', [(390, 700), (390, 830)], 'guidate da', (390, 765)),
   ('a25', [(960, 700), (960, 830)], 'guidata da', (960, 765)),
   ('a36', [(1530, 700), (1530, 810)], 'con', (1530, 755))],
  [['n0'], ['a01', 'n1'], ['a14', 'n4'], ['a02', 'n2'], ['a25', 'n5'], ['a03', 'n3'], ['a36', 'n6']])

M('nep', 'Qual è la politica di Lenin dopo la fine della guerra civile?',
  [('n0', 640, 360, 1040, 100, 'IL FALLIMENTO DEL COMUNISMO DI GUERRA', 'C', True),
   ('n1', 640, 580, 600, 100, 'la Nuova politica economica', 'D', True),
   ('n2', 360, 850, 560, 190, 'consente ai contadini di vendere parte del prodotto', 'K', False),
   ('n3', 990, 850, 560, 190, 'autorizza imprese private di piccole dimensioni', 'K', False),
   ('n4', 1580, 850, 500, 110, 'risultati positivi', 'L', False)],
  [('a01', [(640, 410), (640, 530)], 'viene affrontato con', (640, 470)),
   ('a12', [(640, 630), (640, 715), (360, 715), (360, 755)], 'che', (640, 672)),
   ('a13', [(640, 715), (990, 715), (990, 755)], None, None),
   ('a14', [(940, 580), (1580, 580), (1580, 795)], 'che raggiunge', (1260, 580))],
  [['n0'], ['a01', 'n1'], ['a12', 'n2'], ['a13', 'n3'], ['a14', 'n4']])
