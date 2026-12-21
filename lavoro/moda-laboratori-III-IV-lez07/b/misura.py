import subprocess,re,sys
def mv(f,hp):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af',f'highpass=f={hp},volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'mean_volume: (-?[\d.]+) dB',r)[0])
def timbro(f): return round(mv(f,4000)-mv(f,100),1)
def lufs(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,'timbro',timbro(f),'dB','LUFS/picco',lufs(f))
