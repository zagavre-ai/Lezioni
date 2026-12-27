import sys; sys.path.insert(0,'.')
from lib import *
im = load('/tmp/claude-0/s/959506273160/scratchpad/l12/o16.png')
c = classes(im)
H,W = c['lum'].shape
print(W,H, np.percentile(c['lum'][~c['white']],[1,5,25,50]))
# scritte: zona y>=620
txtzone = np.zeros((H,W),bool); txtzone[615:,:]=True
ink = (~c['white']) & ~txtzone
print(ink.sum())
cl = clusters(((~c['white'])&txtzone))
print(cl)
