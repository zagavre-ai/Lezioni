import sys,os,json
sys.path.insert(0,'/home/user/work/build')
from lib import *
PZ=OUT+'/pz';PC=json.load(open(W+'/mat/pieces.json'))
order=[('SIGLA','sigla'),('COP','cop')]
for k in range(1,8):
    order.append((f'T{k}',f'tit{k}'))
    for i,p in enumerate(PC):
        if p['arg']==k:
            order.append((f'P{k}.{p["part"]}',f'prof{i:02d}'))
            if p['insert_after']: order.append((f'A{k}',f'appro{k}'))
    order+= [(f'R{k}',f'pil{k}'),(f'Q{k}',f'quiz{k}')]
order+=[('GL','gl'),('RF','rfin'),('VER','ver'),('FIN','sigla_fin'),('CI','comp_intro'),('CP','compiti')]
t=0;TL=[];L=[]
for n,f in order:
    p=f'{PZ}/{f}.mp4';d=dur(p);TL.append([n,round(t,3),round(d,3)]);t+=d;L.append(f"file '{p}'")
open(OUT+'/concat.txt','w').write('\n'.join(L))
json.dump(TL,open(OUT+'/timeline_Parte1.json','w'))
print('durata',round(t/60,2),'min')
V=OUT+'/Tecnologie_Lez8_Parte1_1080p.mp4'
sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'/concat.txt','-c','copy','-movflags','+faststart',V])
print(V,dur(V),os.path.getsize(V)/1e6)
