import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
from common import *
import json
sc=json.load(open(B+'/scenes.json'))
lst=B+'/final_list.txt'
open(lst,'w').write(''.join(f"file '{s['mkv']}'\n" for s in sc))
t=0; TL=[]
for s in sc:
    if s.get('tl'): TL.append([s['tl'],round(t,3),round(s['dur'],3)])
    s['t0']=t; t+=s['dur']
json.dump(TL,open(B+'/timeline_Parte1.json','w'))
json.dump(sc,open(B+'/scenes_t.json','w'),indent=1)
print('durata attesa',t/60)
vid=B+'/Scienze_umane_Lez10_Parte1_1080p.mp4'
ff(['-f','concat','-safe','0','-i',lst,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',vid])
print(vid, dur(vid), os.path.getsize(vid)/1e6)
