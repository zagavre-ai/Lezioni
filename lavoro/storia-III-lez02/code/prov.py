import json,subprocess,os
t=json.load(open('/home/claude/w/testi_voci.json'))
n=0
for x in t:
    if os.path.exists(f'/home/claude/w/vox/{x["nome"]}.wav'):continue
    out=f'/home/claude/w/vox_prov/{x["nome"]}.wav'
    if os.path.exists(out):continue
    d=max(1.0,len(x['testo'])/14.0)
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anoisesrc=d={d:.2f}:c=pink:a=0.02:r=48000','-ac','2',out]);n+=1
print('nuove provvisorie',n)
