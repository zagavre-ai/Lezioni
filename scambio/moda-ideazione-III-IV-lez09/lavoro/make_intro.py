import sys,json,os
sys.path.insert(0,'/work/build')
import make_prof as M, plan, scenes as SC
from engine import *
t0,t1,keeps,rem=plan.piece('intro',0,1)
dur=sum(b-a for a,b in keeps)
its=[9.1,9.5,10.05,10.5,12.2,12.7]
h,d,ev=SC.cover('b',dur,its)
M.make_mask()
M.tondo('intro',keeps); M.audio('intro')
render_many([(h,dur,ev,'/work/prof/intro_scena.mp4',{'pre':0.8,'post':1.3})],procs=1)
M.compose('intro',dur)
print('intro ok',dur)
