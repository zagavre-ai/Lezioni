from PIL import Image, ImageFilter
import os
S='/tmp/w/img/'; C='/home/user/Lezioni/storia-arte-V-lez08/'; O='/tmp/w/opere/'
def up(im, target=2000):
    im=im.convert('RGB')
    f=target/max(im.size)
    if f>1:
        im=im.filter(ImageFilter.MedianFilter(3)) if max(im.size)<1000 else im
        im=im.resize((round(im.width*f),round(im.height*f)),Image.LANCZOS)
        im=im.filter(ImageFilter.UnsharpMask(radius=2.2,percent=110,threshold=2))
    return im
# dalle slide del docente (ritagli)
sl={'urlo':('s-013.jpg',None),'bambina_malata':('s-011.jpg',(10,18,550,558)),'pubertà':('s-014.jpg',(10,25,458,647)),
 'potsdamer':('s-018.jpg',(13,10,526,694)),'grandi_cavalli':('s-020.jpg',(8,11,742,434)),
 'senecio':('s-025.jpg',(13,16,457,519)),'sposa_vento':('s-029.jpg',(109,13,732,526)),
 'schiele':('s-031.jpg',(14,10,413,632)),'abbraccio':('s-033.jpg',(8,14,680,401)),
 'almanacco':('s-009.jpg',(12,402,406,669))}
for k,(f,b) in sl.items():
    im=Image.open(S+f).convert('RGB')
    if b: im=im.crop(b)
    print(k,im.size,'->',end=' ')
    im=up(im); print(im.size); im.save(O+k+'.jpg',quality=95)
# da Commons
cm={'strada_berlino':'01_Kirchner_Strada_a_Berlino_1913.jpg','cinque_donne':'02_Kirchner_Cinque_donne_per_la_strada_1913.jpg',
 'piccoli_cavalli':'03_Marc_Piccoli_cavalli_gialli_1912.jpg','impressione3':'04_Kandinskij_Impressione_III_Concerto_1911.jpg',
 'improvvisazione28':'05_Kandinskij_Improvvisazione_28_1912.jpg','composizione7':'06_Kandinskij_Composizione_VII_1913.jpg',
 'macchina':'07_Klee_Macchina_per_cinguettare_1922.jpg','manifesto_kg':'08_Kirchner_Manifesto_KG_Brucke_Galerie_Arnold_1910.jpg'}
for k,f in cm.items():
    im=Image.open(C+f).convert('RGB'); print(k,im.size); im.save(O+k+'.jpg',quality=95)
