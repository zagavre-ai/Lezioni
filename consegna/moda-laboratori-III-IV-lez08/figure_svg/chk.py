import sys,os,json;sys.path.insert(0,'/home/user/lez08/build/vec')
from figs1 import *; from figs2 import *; import tabs
os.makedirs('check',exist_ok=True)
C=[ ('prop_a',tabs.prop_a,'s10_4.png',(0,0,680,476)),('prop_b',tabs.prop_b,'s10_5.png',(0,0,690,190)),('stat',tabs.stat,'s12_4.png',(0,0,701,478)),
 ('calib',tabs.calib,'s14_4.png',(0,0,857,176)),('vest',tabs.vest,'s20_4.png',(0,0,578,138)),('dirette',tabs.dirette,'s06_6.png',(0,0,580,206)),
 ('indir',tabs.indir,'s08_4.jpg',(0,0,3322/4.6,1248/4.6)),('vest34',tabs.vest34,'s17_3.png',(0,0,455,237)),('vest2',tabs.vest2,'s16_4.jpg',(1740,220,2110,630)),
 ('gradi',tabs.gradi,'s17_4.png',(0,0,686,305)),('strips_s16',strips_s16,'s16_4.jpg',(40,20,1400,1000)),('s17_5',s17_5,'s17_5.jpg',(148,150,2512,1230)),
 ('s18_ex1',lambda:s18_4(1,False),'s18_4.jpg',(20,10,1380,1380)),('s18_ex2',lambda:s18_4(2,False),'s18_4.jpg',(1690,10,1386,1370)),
 ('body_front',body_front,'s06_4.png',(0,0,166,472)),('body_back',body_back,'s06_5.png',(0,0,227,480)),('antrop',antrop,'s03_4.png',(-55,0,780,592)),
 ('s15_4',s15_4,'s15_4.png',(0,0,440,300)),('s22_3',lambda:s22(3),'s22_3.png',(0,0,392,493)),('s22_4',lambda:s22(4),'s22_4.png',(0,0,392,493)),
 ('s25_4',s25_4,'s25_4.png',(0,0,467,288)),('s26_4',s26_4,'s26_4.png',(0,0,705,272)),('s30_4',s30_4,'s30_4.png',(0,0,849,198))]
man=[]
for n,f,orig,(x,y,w,h) in C:
    F=f(); open(f'check/{n}.svg','w').write(F.svg(f'{x} {y} {w} {h}').replace(f'width="{F.w}"',f'width="{w}"',1).replace(f'height="{F.h}"',f'height="{h}"',1))
    man.append({**({'escala_originale':4.6} if n=='indir' else {}),'nome':n,'svg':f'check/{n}.svg','originale':'/home/user/lez08/lav/img/'+orig,'regione_originale':[x,y,w,h],'scala_svg':'1 unità svg = 1 pixel dell originale'})
json.dump(man,open('check/manifest.json','w'),indent=1)
print(len(man),'componenti')
