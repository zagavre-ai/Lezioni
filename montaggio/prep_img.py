# Ritaglia e ingrandisce (Lanczos + nitidezza leggera) le opere delle slide del docente (pdfimages -all)
from PIL import Image, ImageFilter
S='/tmp/claude-0/s/935009257754/scratchpad/w/img/';O='/tmp/claude-0/s/935009257754/scratchpad/w/build/img/'
C={ # chiave: (file, (l,t,r,b))
'hufe_full':('p-001',(25,28,1010,692)),'hufe_zoom':('p-001',(330,225,800,500)),
'pad_full':('p-005',(0,0,796,640)),'pad_ext':('p-005',(20,10,790,345)),'pad_plan':('p-005',(15,410,370,600)),'pad_int':('p-005',(385,362,790,615)),
'tug_full':('p-008',(0,0,782,826)),'tug_ext':('p-008',(24,10,745,322)),'tug_liv':('p-008',(24,340,364,592)),'tug_pl':('p-008',(469,405,769,810)),
'sav_ext':('p-011',(0,0,815,462)),'sav_axo':('p-011',(95,470,425,720)),'sav_full':('p-011',(0,0,815,727)),
'sav_liv':('p-013',(40,20,400,240)),'sav_ter':('p-013',(415,20,760,240)),'sav_rot':('p-013',(40,258,400,478)),'sav_ramp':('p-013',(415,258,760,478)),'sav_pl':('p-013',(160,500,770,680)),'sav2_full':('p-013',(0,0,797,690)),
'robie_ext':('p-016',(20,0,632,262)),'robie_pl':('p-016',(20,295,300,767)),'robie_int':('p-016',(330,280,632,500)),'robie_win':('p-016',(335,535,632,767)),'robie_full':('p-016',(0,0,632,767)),
'fall_main':('p-020',(8,0,597,530)),'fall_low':('p-020',(8,565,243,786)),'fall_int':('p-020',(258,568,597,780)),'fall_full':('p-020',(0,0,597,786)),
'mair_pl':('p-022',(0,0,340,320)),'mair_int':('p-022',(343,18,742,222)),'mair_ext':('p-022',(147,247,742,522)),'mair_full':('p-022',(0,0,742,522)),
}
for k,(f,box) in C.items():
    im=Image.open(S+f+'.jpg').convert('RGB').crop(box)
    s=max(2.0,min(4.0,1500/im.width))
    im=im.filter(ImageFilter.GaussianBlur(0.4)).resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(radius=2.2,percent=70,threshold=3))
    im.save(O+k+'.png');print(k,im.size)
