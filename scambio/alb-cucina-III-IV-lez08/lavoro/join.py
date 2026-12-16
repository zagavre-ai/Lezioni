import sys,json,os,subprocess,re
PART=int(sys.argv[1]); ROOT='/tmp/claude-0/s/954063192707/scratchpad'; KIT='/home/user/Lezioni/kit/suoni'
clips=json.load(open(f'{ROOT}/clips_p{PART}.json')); out=f'{ROOT}/out'; os.makedirs(out,exist_ok=True)
NAME=f'Laboratorio_servizi_enogastronomici_cucina_Lez8_Parte{PART}_1080p.mp4'
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
miss=[c['f'] for c in clips if not os.path.exists(c['f'])]
if miss: print('MANCANO',miss); sys.exit(1)
t=0; tl=[]; junc=[]
for c in clips:
    d=dur(c['f']); lab=c['label']; nm=os.path.basename(c['f'])[:-4]
    tl.append([nm if not lab.startswith('prof') else 'D_'+nm,round(t,3),round(d,3)])
    c['start']=t; c['dur']=d; t+=d
    if len(junc) or True: junc.append((c['start'],nm))
lst=f'{out}/concat_p{PART}.txt'; open(lst,'w').write(''.join(f"file '{c['f']}'\n" for c in clips))
json.dump(tl,open(f'{out}/timeline_Parte{PART}.json','w'))
# audio: concatenazione + trans.wav ai giunti (non davanti a schede con proprio jingle)
JING=('T','P','Q','G_','R_','VERIFICA','VER_','sigla','cover','SPIEGONE')
aw=f'{out}/a_p{PART}.wav'
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vn','-ac','2','-ar','48000',aw],check=True)
ins=['-i',aw]; fl=[]; k=1; mix='[0:a]'
for st,nm in junc[1:]:
    if nm.startswith(JING) or nm.startswith('D_'): continue
    ins+=['-i',f'{KIT}/trans.wav']; ms=int(max(0,st-0.15)*1000); fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=0.8[x{k}]'); mix+=f'[x{k}]'; k+=1
aw2=f'{out}/a2_p{PART}.wav'
if fl: subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fl)+f';{mix}amix=inputs={k}:normalize=0:duration=first[o]','-map','[o]',aw2],check=True)
else: aw2=aw
m=subprocess.run(['ffmpeg','-v','info','-i',aw2,'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(m[m.rfind('{'):m.rfind('}')+1]); print('misurato',j['input_i'],j['input_tp'])
af=f"loudnorm=I=-16:TP=-2.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.85:level=disabled,aresample=48000"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',aw2,'-map','0:v','-map','1:a','-af',af,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'{out}/{NAME}'],check=True)
print(NAME,round(dur(f'{out}/{NAME}')/60,2),'min',round(os.path.getsize(f'{out}/{NAME}')/1e6),'MB')
