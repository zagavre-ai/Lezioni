import subprocess,json,numpy as np
def pcm(args):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error']+args+['-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,dtype='<f4')
def bande(x):
    n=len(x)//4096;E4=E1=0
    for k in range(0,n*4096,4096):
        s=np.abs(np.fft.rfft(x[k:k+4096]*np.hanning(4096)))**2;f=np.fft.rfftfreq(4096,1/48000)
        E4+=s[f>4000].sum();E1+=s[f>100].sum()
    return 10*np.log10(E4/E1)
o=pcm(['-i','/tmp/w/work/orig48.wav'])
print('originale',round(bande(o),2))
T=json.load(open('out/timeline_Parte1.json'));acc=[]
for n,t,l in T:
    if n.startswith('D'):
        acc.append(pcm(['-ss',str(t+0.4),'-t',str(l-0.8),'-i','out/Ideazione_Lez14_Parte1_1080p.mp4','-vn']))
f=np.concatenate(acc);print('finale',round(bande(f),2))
