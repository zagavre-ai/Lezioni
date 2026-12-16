import subprocess,re,sys
src,dst=sys.argv[1],sys.argv[2]
def meas(f):
    a=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',a)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',a)[-1])
I,P=meas(src); g=-16-I; lim=0.84
for it in range(8):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'volume={g}dB,alimiter=limit={lim:.3f}:attack=5:release=80:level=disabled','-ar','48000','-c:a','pcm_s16le',dst],check=True)
    i,p=meas(dst); print(it,round(g,2),round(lim,3),i,p,flush=True)
    ok_l=abs(i+16)<0.4; ok_p=p<-2.3
    if ok_l and ok_p: break
    if not ok_p: lim*=10**(-(p+2.6)/20)
    g+=(-16-i)
