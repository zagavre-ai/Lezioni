import subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
CUT=(910.86,911.50)   # pausa 1,24 s accorciata a 0,6 s
x,sr=sf.read('prof/den48.wav')
a=int(CUT[0]*sr); b=int(CUT[1]*sr); f=int(0.015*sr)
fo=np.linspace(1,0,f); fi=np.linspace(0,1,f)
y=np.concatenate([x[:a-f],x[a-f:a]*fo,x[b:b+f]*fi,x[b+f:]])
# fotogrammi: video 30 fps: gli stessi tagli
m=pyln.Meter(sr); L=m.integrated_loudness(y); g=-16-L
y=y*10**(g/20)
pk=np.abs(y).max(); print('LUFS prima',L,'gain',g,'picco',20*np.log10(pk))
sf.write('prof/pre48.wav',y.astype(np.float32),sr,subtype='FLOAT')
print('durata',len(y)/sr)
