import json,subprocess,os,sys
B='/work/build'; SND='/home/user/Lezioni/kit/suoni'
S=json.load(open(B+'/seq.json'))['SEQ']
def f(n,tipo):
    if tipo=='prof' and n!='INTRO': return f'{B}/pz/{n}_blk.mp4'
    return f'{B}/sc/{n}.mp4'
du=lambda p,sel='format': float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
vd=lambda p: float(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
files=[f(n,t) for n,d,t in S]; durs=[vd(p) for p in files]
lst=B+'/final_list.txt'; open(lst,'w').write(''.join(f"file '{p}'\n" for p in files))
out=sys.argv[1] if len(sys.argv)>1 else B+'/final_test.mp4'
# transizioni
ev=[];t=0
for i,(n,d,tipo) in enumerate(S):
    t+=durs[i]
    if i+1<len(S):
        nxt=S[i+1][2]
        if nxt=='prof' and tipo!='prof': ev.append(max(0,t-2.05))
        else: ev.append(t+0.05)
tot=sum(durs); print('durata',round(tot/60,2),'min','eventi trans',len(ev))
# 1) video
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-an','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-pix_fmt','yuv420p',B+'/v_only.mp4'],check=True)
# 2) audio: concat + trans
fl=''.join(f"[1:a]volume=0.5,adelay={int(e*1000)}|{int(e*1000)}[t{i}];" for i,e in enumerate(ev))
n=len(ev); 
split=f"[1:a]asplit={n}"+''.join(f"[s{i}]" for i in range(n))+";"
fl=''.join(f"[s{i}]volume=0.45,adelay={int(e*1000)}|{int(e*1000)}[t{i}];" for i,e in enumerate(ev))
fc=split+fl+"[0:a]"+''.join(f"[t{i}]" for i in range(n))+f"amix=inputs={n+1}:normalize=0,aresample=48000[A]"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',SND+'/trans.wav','-filter_complex','[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0[tt];'+fc.replace('[1:a]asplit','[tt]asplit'),'-map','[A]','-c:a','pcm_s16le',B+'/a_mix.wav'],check=True)
# 3) volume -16 LUFS (due passate, lineare)
m=subprocess.run(['ffmpeg','-v','info','-i',B+'/a_mix.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(m[m.rfind('{'):m.rfind('}')+1]); print('prima',j['input_i'],j['input_tp'])
af=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'/v_only.mp4','-i',B+'/a_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',f'{tot:.3f}',out],check=True)
# timeline
TL=[];t=0
nm={'COVER':'C0','INTRO':'D0'}
for i,(n,d,tipo) in enumerate(S):
    k=n
    if n.startswith('TIT'): k='T'+n[3:]
    elif n.startswith('A') and n[2] in 'ab': k='D'+n[1]+n[2]
    elif n.startswith('INS'): k='I'+n[3:]
    elif n.startswith('MAP') and n!='MAPF': k='M'+n[3:]
    elif n.startswith('PIL'): k='R'+n[3:]
    elif n in nm: k=nm[n]
    TL.append([k,round(t,3),round(durs[i],3)]); t+=durs[i]
json.dump(TL,open(out.rsplit('.',1)[0]+'_timeline.json','w'))
print('fatto',out)
