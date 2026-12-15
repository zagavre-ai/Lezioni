# da lanciare quando COMPITI.wav è in vox/: trova l'inizio di ogni compito e della riga finale nella voce
import json,subprocess,sys,re
V='/tmp/claude-0/s/025261202947/scratchpad/wt_voci/scambio/moda-tecnologie-III-lez05/vox/COMPITI.wav'
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-ar','16000','-ac','1','/tmp/claude-0/s/025261202947/scratchpad/chk/comp.wav'],check=True)
subprocess.run([sys.executable,'/home/user/Lezioni/kit/tools/trascrivi.py','/tmp/claude-0/s/025261202947/scratchpad/chk/comp.wav','/tmp/claude-0/s/025261202947/scratchpad/chk/comp'],check=True)
d=json.load(open('/tmp/claude-0/s/025261202947/scratchpad/chk/comp.json'))
W=[(t,w) for s in d for t,w in s['parole']]
# ricostruisce il testo con la posizione di ogni parola
txt='';pos=[]
for t,w in W: pos.append((len(txt),t)); txt+=w.lower()
txt=re.sub(r'[^a-zàèéìòù0-9]','',txt) if False else txt
keys=['qualisonoletecnologie','inchemodosiottengono','qualiprincipaliverifiche','qualirequisitinormativi','qualilimitimassimi','svolgiicompiti']
flat='';idx=[]
for t,w in W:
    for ch in w.lower():
        if ch.isalnum(): flat+=ch; idx.append(t)
out=[];last=0
for k in keys:
    i=flat.find(k,last)
    if i<0: raise SystemExit('non trovo '+k)
    out.append(round(idx[i],2)); last=i+1
json.dump(out,open('/tmp/claude-0/s/025261202947/scratchpad/lez05/build/compiti_tempi.json','w')); print(out)
