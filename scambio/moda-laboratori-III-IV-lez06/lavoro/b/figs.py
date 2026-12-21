import re,os
from PIL import Image,ImageFilter
P='/home/user/w/pptx'; O='/home/user/w/figs'; os.makedirs(O,exist_ok=True)
def prep():
    res={}
    for n in range(1,33):
        r=open(f'{P}/ppt/slides/_rels/slide{n}.xml.rels').read()
        ims=[i for i in re.findall(r'Target="\.\./media/([^"]+)"',r) if i!='image1.jpeg']
        if not ims: continue
        pics=[Image.open(f'{P}/ppt/media/{i}').convert('RGBA') for i in ims]
        bg=[]
        for im in pics:
            b=Image.new('RGB',im.size,'white'); b.paste(im,mask=im.split()[3]); bg.append(b)
        # layout migliore
        W,H=1440,830; best=None
        def fit(w,h): return min(W/w,H/h)
        # orizzontale
        h0=sum(i.width/i.height for i in bg); wtot=h0; s=fit(wtot,1); cand=[('h',s)]
        cand.append(('v',fit(1,sum(i.height/i.width for i in bg))))
        if len(bg)==4: cand.append(('g',fit(2,2)))
        mode=max(cand,key=lambda x:x[1])[0]
        gap=30; sc=2.0  # canvas a doppia densità
        cw,ch=int(W*sc),int(H*sc)
        if mode=='h':
            hh=min(ch,int((cw-gap*(len(bg)-1)*sc)/h0)); tiles=[i.resize((int(i.width*hh/i.height),hh),Image.LANCZOS) for i in bg]
            tw=sum(t.width for t in tiles)+int(gap*sc)*(len(tiles)-1); can=Image.new('RGB',(tw,hh),'white'); x=0
            for t in tiles: can.paste(t,(x,0)); x+=t.width+int(gap*sc)
        elif mode=='v':
            tot=sum(i.height/i.width for i in bg); ww=min(cw,int((ch-gap*(len(bg)-1)*sc)/tot)); tiles=[i.resize((ww,int(i.height*ww/i.width)),Image.LANCZOS) for i in bg]
            th=sum(t.height for t in tiles)+int(gap*sc)*(len(tiles)-1); can=Image.new('RGB',(ww,th),'white'); y=0
            for t in tiles: can.paste(t,(0,y)); y+=t.height+int(gap*sc)
        else:
            cwid=cw//2-int(gap*sc); tiles=[]
            for i in bg: ww=min(cwid,int((ch//2-gap*sc)*i.width/i.height)); tiles.append(i.resize((ww,int(i.height*ww/i.width)),Image.LANCZOS))
            can=Image.new('RGB',(cw,ch),'white')
            for k,t in enumerate(tiles): can.paste(t,((k%2)*(cw//2),(k//2)*(ch//2)))
        can=can.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
        fn=f'{O}/s{n:02d}.png'; can.save(fn)
        res[n]=(fn,[min(i.size) for i in pics],mode,can.size)
    return res
if __name__=='__main__':
    for k,v in prep().items(): print(k,v)
