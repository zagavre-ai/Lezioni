import json,subprocess,os,re,sys
B='/tmp/claude-0/w/build'
P=json.load(open(B+'/piano.json'))
out=sys.argv[1]
open(B+'/v.txt','w').write(''.join(f"file '{pref}.mp4'\n" for n,pref,d,*_ in P['scene']))
open(B+'/a.txt','w').write(''.join(f"file '{pref}.wav'\n" for n,pref,d,*_ in P['scene']))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'/v.txt','-c','copy',B+'/video_noaudio.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'/a.txt','-c','copy',B+'/audio_tutto.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'/audio_tutto.wav','-af','pan=stereo|c0=c0|c1=c0','-c:a','pcm_s16le',B+'/audio_st.wav'],check=True)
m=subprocess.run(['ffmpeg','-v','info','-i',B+'/audio_st.wav','-af','loudnorm=I=-16:TP=-2.0:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(m[m.rfind('{'):m.rfind('}')+1]);print('prima',j['input_i'],j['input_tp'])
af=f"loudnorm=I=-16:TP=-2.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.5:level=false:attack=3:release=40,aresample=48000"
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'/video_noaudio.mp4','-i',B+'/audio_st.wav','-map','0:v','-map','1:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out],check=True)
print('FATTO',out,os.path.getsize(out)//1048576,'MB')
