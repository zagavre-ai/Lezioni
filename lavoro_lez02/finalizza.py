# -*- coding: utf-8 -*-
import numpy as np, subprocess, re, json, sys
SR=48000
def lufs(x):
    r=subprocess.run(['ffmpeg','-v','info','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True)
    s=r.stderr.decode(); I=re.findall(r'I:\s+(-?[\d.]+) LUFS',s)[-1]; P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',s)[-1]; return float(I),float(P)
def main(out):
    bus=np.load('out/bus.npy'); I,P=lufs(bus); print('prima',I,P)
    g=10**((-16.0-I)/20); bus=bus*g
    # limitatore morbido solo se il picco supera -1.2 dBFS
    pk=np.abs(bus).max(); lim=10**(-1.3/20)
    if pk>lim: bus=np.tanh(bus/lim*0.9)/0.9*lim if False else bus*(lim/pk)
    I2,P2=lufs(bus); print('dopo',I2,P2)
    open('out/final.f32','wb').write(bus.astype(np.float32).tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-i','out/video_only.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','out/final.f32','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.78:attack=1.5:release=40:level=disabled','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out],check=True)
    json.dump({'LUFS':I2,'picco_dBFS':P2,'gain_dB':20*np.log10(g)},open('out/misure_audio.json','w'))
if __name__=='__main__': main(sys.argv[1])
