import sys; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *
n=sys.argv[1]; S=4
src=f'/home/user/w/figs/{n}.png'
im=cv2.imread(src); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
G=blue_groups(up,S)
print(len(G))
a=im.copy(); a=cv2.resize(a,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC)
for i,g in enumerate(G):
    x,y,w,h=[int(v*1.5/S) for v in (g['x'],g['y'],g['w'],g['h'])]
    cv2.rectangle(a,(x-1,y-1),(x+w+1,y+h+1),(0,0,255),1); cv2.putText(a,str(i),(x,max(10,y-3)),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,255),1)
cv2.imwrite(f'/home/user/w/vec/{n}_a.png',a)
json.dump(G,open(f'/home/user/w/vec/{n}_G.json','w'))
print(a.shape)
