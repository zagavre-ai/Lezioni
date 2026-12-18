import sys
from build import *
for k in range(1,11):
    docente(k,1 if k<=6 else 2);print('D',k,flush=True)
