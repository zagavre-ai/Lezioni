import numpy as np,subprocess,json
W='/tmp/claude-0/s/954032300264/scratchpad/lez5/'
raw=subprocess.run(['ffmpeg','-v','error','-i',W+'L5.wav','-f','s16le','-'],capture_output=True).stdout
a=np.frombuffer(raw,dtype=np.int16).astype(float)/32768
n=800 # 50 ms
fr=a[:len(a)//n*n].reshape(-1,n); db=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
fl=np.percentile(db,5); th=fl+9
print('floor',fl,'th',th)
quiet=db<th; runs=[];i=0
while i<len(quiet):
    if quiet[i]:
        j=i
        while j<len(quiet) and quiet[j]: j+=1
        if (j-i)*0.05>=1.0: runs.append([round(i*0.05,2),round(j*0.05,2)])
        i=j
    else: i+=1
json.dump(runs,open(W+'b/sil.json','w'))
d=[r[1]-r[0] for r in runs];print(len(runs),sum(1 for x in d if x>1.2),sum(1 for x in d if x>2.5),round(sum(d),1),max(d))
