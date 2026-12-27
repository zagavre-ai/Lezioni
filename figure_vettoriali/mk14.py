import sys,json; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *; from run11 import run,cmp
n='s14'; G=json.load(open('/home/user/w/vec/s14_G.json'))
ids={3:'2,5',7:'2,5',8:'3',9:'7',10:'3',11:'7',12:'7',14:'7',15:('start','btt'),16:'4',17:'4',18:'4',19:'4',20:('DF','btt'),21:('DF','btt'),22:'2',23:'2',24:'10',25:'10'}
r=rot_item(n,lambda x,y:(x>=225)&(x<=295)&(y>=430)&(y<=456)); r['t']='start'
kw=dict(two=True,dark_thr2=216,dark_thr3=140,mid_col='#a8a8a8',dark_col='#3d3d3d',gauss=1.0,speckle=12,halo=0)
if len(sys.argv)>1: kw['adapt_x']=(0,int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]))
else: kw['mid_xmax']=600
run(n,ids,dark=[('Dietro',(40,28,150,70))],extra=[r],G=G,**kw)
cmp(n,(560,0,1172,700),0.9)
