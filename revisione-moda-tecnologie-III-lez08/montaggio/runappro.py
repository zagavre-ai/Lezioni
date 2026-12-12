import sys;sys.path.insert(0,'/home/user/work/build')
from appro import *
ARG=['Classificare e denominare i tessuti','Tessuti con effetti minuti','Tessuti rigati e scozzesi','Tessuti traforati','Tessuti a pelo','Tessuti a coste, operati e jacquard','Leggeri, increspati, rustici ed elasticizzati']
with R() as r:
    for k in range(1,8):
        print(build_appro(r,k,f'L8_A{k}',f'{VOX}/../img/IMG_L8_A{k}.png',ARG[k-1],f'{OUT}/pz/appro{k}.mp4'),flush=True)
