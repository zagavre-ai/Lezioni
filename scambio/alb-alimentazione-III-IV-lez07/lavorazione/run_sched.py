import sys; sys.path.insert(0,'/tmp/w/prod')
from seg_scheda import *
for k in range(1,6): print(titolo(k)); print(quiz(k)); print(pillola(k)[0])
print(ripasso()[0]); print(glossario()[0]); print(compiti_intro()); print(verifica_scheda())
