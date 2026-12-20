import sys;sys.path.insert(0,'/home/user/w/lib')
from lib import *
TITOLO='NORME, ISTITUZIONI, DEVIANZE E CONTROLLO'
ARGS=['Le norme sociali','Le istituzioni, gli status e i ruoli','Le organizzazioni e la burocrazia','La devianza','Le teorie sulla devianza','Il controllo sociale e le istituzioni totali']
def cover(prof=True):
    im=frame_white('Scienze umane · Videolezione',None,1,None,prof=prof)
    d=ImageDraw.Draw(im);f=BR(86)
    lines=wrap([(w,False) for w in TITOLO.split()],lambda b:f,1290);y=205
    for ln in lines:
        d.text((80,y),' '.join(w for w,_ in ln),font=f,fill=NAVY);y+=100
    d.rounded_rectangle((80,y+10,165,y+16),3,fill=BLUE);y+=60
    shadow(im,(80,y,1380,y+400),r=22,blur=16,off=8,alpha=40);d=ImageDraw.Draw(im)
    d.rounded_rectangle((80,y,1380,y+400),22,fill=(246,249,253),outline=(227,231,238),width=2)
    d.rounded_rectangle((108,y+24,236,y+58),8,fill=(222,233,247));spaced(d,(122,y+28),'ARGOMENTI',FB(20),BLUE,3)
    for i,a in enumerate(ARGS):
        yy=y+84+i*50
        d.ellipse((112,yy+13,126,yy+27),fill=BLUE);d.text((144,yy),a,font=FM(36),fill=NAVY)
    return im
if __name__=='__main__':
    cover(True).convert('RGB').save('/home/user/w/work/cover_prof.png');cover(False).convert('RGB').save('/home/user/w/work/cover_noprof.png')
