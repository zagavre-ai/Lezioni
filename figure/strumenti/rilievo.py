import sys, json; sys.path.insert(0,'/home/user/Lezioni/figure/strumenti')
from lib import *
n=int(sys.argv[1]); fills=[tuple(map(int,f.split(','))) for f in sys.argv[2:]]
W='/tmp/claude-0/s/959506273160/scratchpad/l12/'
im=load(W+f'o{n}.png')
cl=detect_text(im,fills)
json.dump([[int(v) for v in c] for c in cl], open(W+f'cl{n}.json','w'))
overlay(im,cl,W+f'ov{n}.png',3)
print(';'.join(f'{i}:{[int(v) for v in c[:4]]}' for i,c in enumerate(cl)))
