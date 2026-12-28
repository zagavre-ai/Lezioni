import sys,subprocess
sys.path.insert(0,'/tmp/claude-0/s/546421751065/scratchpad/work/tools')
import render
B=render.BASE
qi=int(sys.argv[1]); K0=float(sys.argv[2]); K1=float(sys.argv[3]); out=sys.argv[4]
cmd=['ffmpeg','-v','error','-y','-threads','2','-ss',str(K0),'-t',str(K1-K0),'-i',B+'orig.mp4',
 '-f','rawvideo','-pix_fmt','rgba','-s','%dx%d'%(render.RW,render.RH),'-r','30','-i','pipe:0',
 '-filter_complex','[0:v][1:v]overlay=%d:%d:format=auto:eof_action=pass[o]'%(render.OX,render.OY),'-map','[o]','-an',
 '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-f','mpegts',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
sl=render.render(qi,K0,K1,p.stdin)
p.stdin.close(); p.wait()
import json
json.dump([(s.n,round(s.t0,2),round(s.t1,2),s.info,[sc['img'].size for sc in s.screens]) for s in sl],open(out+'.json','w'),default=float)
print('done',qi,p.returncode)
