import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
B='/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08/'
m=json.load(open(B+'cards/meta.json'))
FPS=30
WIN=[(27254,33270,0,8),(37364,43650,8,len(m))]  # frame inizio, fine(escl.), indici carte
F='/home/user/Lezioni/kit/caratteri/Figtree-Bold.ttf'
def foot(n):
    im=Image.new('RGB',(160,34),'white');d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F,20);x=0;txt=f'Pagina {n}'
    w=sum(d.textlength(c,font=f)+2.2 for c in txt)-2.2
    x=148-w
    for c in txt:
        d.text((x,6),c,font=f,fill=(32,96,175));x+=d.textlength(c,font=f)+2.2
    return im
def render(k,win):
    f0,f1,a,b=win
    cards=[(m[i][0],Image.open(B+m[i][1]).convert('RGB'),m[i][2]) for i in range(a,b)]
    st=[]
    for i,(t,im,pg) in enumerate(cards):
        fr=0 if isinstance(t,str) else round(t*FPS)-f0
        st.append(fr)
    # la prima carta (intro) parte a 0; le altre al loro tempo
    pn=[('pannello',(1350,624))]
    p1=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1350x624','-r','30','-i','-','-c:v','ffv1','-threads','1',B+f'build/panel{k}.mkv'],stdin=subprocess.PIPE)
    p2=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','160x34','-r','30','-i','-','-c:v','ffv1','-threads','1',B+f'build/foot{k}.mkv'],stdin=subprocess.PIPE)
    n=f1-f0
    BY={};FB={}
    FD=6  # frame di dissolvenza
    for fr in range(n):
        # carta corrente
        idx=max(i for i,s in enumerate(st) if s<=fr+FD//2) if True else 0
        # dissolvenza centrata sull'istante di cambio
        cur=0
        for i,s in enumerate(st):
            if fr>=s-FD//2:cur=i
        if cur+1<len(st) and False:pass
        nxt=cur+1
        a_im=cards[cur][1]
        if nxt<len(st) and fr>=st[nxt]-FD//2:
            pass
        # calcolo: se vicino al cambio verso 'cur' (cioè fr in [s-3,s+3)) mescola prev->cur
        mix=None
        s=st[cur]
        if cur>0 and fr<s+FD//2:
            al=(fr-(s-FD//2)+0.5)/FD
            mix=Image.blend(cards[cur-1][1],cards[cur][1],min(1,max(0,al)))
        im=mix if mix else cards[cur][1]
        if cur==0 and fr<0:pass
        p1.stdin.write(BY.setdefault(id(im),im.tobytes()) if mix is None else im.tobytes())
        pg=cards[cur][2] if not(mix and (fr-(s-FD//2))<FD/2) else cards[cur-1][2]
        p2.stdin.write(FB.setdefault(pg,foot(pg).tobytes()))
    p1.stdin.close();p2.stdin.close();p1.wait();p2.wait()
for k,w in enumerate(WIN):
    render(k,w);print('ok',k)
