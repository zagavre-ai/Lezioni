import sys,json,os,re,subprocess
sys.path.insert(0,'/home/user/work/build')
from engine import WORK,sh
import run
def assemble(outname):
    out,TLN=run.main()
    assert all(o for o in out),'scene mancanti'
    with open(f'{WORK}/v.txt','w') as f:
        for v,w in out: f.write(f"file '{v}'\n")
    with open(f'{WORK}/a.txt','w') as f:
        for v,w in out: f.write(f"file '{w}'\n")
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{WORK}/a.txt','-c','copy',f'{WORK}/all.wav'])
    r=sh(['ffmpeg','-v','info','-i',f'{WORK}/all.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-']).stderr
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    af=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.80:level=false"
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{WORK}/v.txt','-i',f'{WORK}/all.wav','-map','0:v','-map','1:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',outname])
    json.dump(TLN,open(outname.replace('.mp4','_timeline_raw.json'),'w'))
    return TLN
if __name__=='__main__': print(assemble(sys.argv[1])[-3:])
