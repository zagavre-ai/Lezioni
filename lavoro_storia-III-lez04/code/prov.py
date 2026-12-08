import json,subprocess,os
t=json.load(open('/home/claude/w/testi_voci.json'))
V='/home/user/Lezioni/scambio/storia-III-lez04/vox'
os.makedirs('/home/claude/w/vox_prov',exist_ok=True)
n=0
for x in t:
    if os.path.exists(f'{V}/{x["nome"]}.wav'):continue
    out=f'/home/claude/w/vox_prov/{x["nome"]}.wav'
    if os.path.exists(out):continue
    d=max(1.2,len(x['testo'].split())/2.5)
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f"sine=f=180:d={d:.2f}:r=48000",'-af','volume=0.12,tremolo=f=4:d=0.6','-ac','1',out]);n+=1
print('nuove provvisorie',n)
