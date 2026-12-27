import sys,json; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *; from run11 import run,cmp
n='s09'; G=json.load(open('/home/user/w/vec/s09_G.json'))
ids={1:'2,5',2:'2,5',3:'5',4:'5',5:'5'}
bl=int(sys.argv[1]); C=float(sys.argv[2]); g=float(sys.argv[3]); sp=int(sys.argv[4])
run(n,ids,G=G,two=True,adaptive=(bl,C),mid_col='#b0b0b0',dark_thr3=110,gauss=g,speckle=sp,halo=0)
