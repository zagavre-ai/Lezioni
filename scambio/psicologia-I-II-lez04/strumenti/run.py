import sys,os,json
import lezione_build
from build import *
from common import *
OUT=os.environ.get('OUTNAME','Psicologia_Lez4_Parte1_1080p.mp4')
outs=build_video()
mix,tl=audio_track()
mix=np.clip(mix,-1,1).astype(np.float32);mix.tofile(W+'/mix.raw')
r=sh(['ffmpeg','-v','info','-f','f32le','-ar','48000','-ac','1','-i',W+'/mix.raw','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-']).stderr
j=json.loads(r[r.rfind('{'):r.rfind('}')+1]);print('mix prima',j['input_i'],j['input_tp'])
af='loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'%(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset'])
sh(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i',W+'/mix.raw','-af',af+',aformat=sample_fmts=s16:sample_rates=48000','-ac','2',W+'/mix.wav'])
open(W+'/concat.txt','w').write('\n'.join("file '%s'"%o for o in outs))
sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/concat.txt','-c','copy',W+'/video_nosound.mp4'])
sh(['ffmpeg','-v','error','-y','-i',W+'/video_nosound.mp4','-i',W+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',W+'/'+OUT])
json.dump(tl,open(W+'/timeline_Parte1.json','w'))
print('fatto',OUT,sum(p.N for p in PIECES)/30,'s')
