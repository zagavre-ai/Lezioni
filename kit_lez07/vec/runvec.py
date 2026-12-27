import sys,json,time,os
sys.path.insert(0,'/home/user/w/vec')
import vec2
from vec2 import *
CARD=[(376,62,282,262)]
CFG={
 'image2.png':dict(photos=CARD),'image3.png':dict(photos=CARD),'image5.png':dict(photos=CARD),'image7.png':dict(photos=CARD),
 'image12.png':dict(photos=CARD),'image13.png':dict(photos=CARD),
 'image14.png':dict(photos=[(44,0,258,291)]),
 'image15.png':dict(photos=[(0,0,277,632)],words=[]),
 'image17.png':dict(extra_words=[dict(t='BS',x=18,y=259,w=18,h=14)]), 'image18.png':{}, 'image19.png':{},
 'image20.png':dict(photos=[(311,45,119,200),(311,262,119,203),(311,482,119,201)]),
 'image21.png':dict(photos=[(102,172,346,282)]),'image22.png':dict(photos=[(145,276,302,171)]),
 'image23.png':dict(photos=[(147,166,302,196)]),'image25.png':dict(photos=[(149,197,302,196)]),
 'image26.png':dict(photos=[(115,235,336,172)]),'image27.png':dict(photos=[(148,252,302,332)]),
 'image30.jpeg':{}, 'image32.png':dict(photos=[(8,4,668,171)]),'image33.png':{}, 'image34.jpeg':dict(photos=[(115,1170,265,240)]),
 'image37.png':{}, 'image38.png':{}, 'image39.jpeg':{}, 'image40.jpeg':{}, 'image41.jpeg':{}, 'image42.jpeg':{},
 'image44.png':{}, 'image45.png':{}, 'image46.png':{}, 'image48.jpeg':{},
}
if __name__=='__main__':
    names=sys.argv[1:] or list(CFG)
    for n in names:
        t=time.time(); cfg=dict(CFG[n]); b=n.split('.')[0]
        if os.path.exists(f'/home/user/w/vec/words/{b}.json'):
            from applyfix import final_words
            cfg.pop('extra_words',None); cfg['words']=final_words(b)
        svg,txt=vectorize(n,**cfg)
        base='/home/user/w/vec/svg/'+n.split('.')[0]; open(base+'.svg','w').write(svg)
        d=compare(n,base+'.svg',base)
        print(n,len(txt),'parole',len(svg)//1024,'KB diff',round(d,4),round(time.time()-t),'s',flush=True)
