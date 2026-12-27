from figlib import *
def b():
    f=Fig(); f.step('Angolo retto con vertice in <b>A</b>','Si traccia un angolo retto con vertice in A.')
    f.line((0,0),(0,58),INK); f.line((0,0),(23,0),INK); f.pt('A',0,0,-30,-10)
    f.step('Curva','Poi una curva.'); f.curve([(23,0),(24,30),(22,58)],BLU)
    return f.build()
FIGS=[dict(slug='demo',title='x',build=b,voice='X')]
