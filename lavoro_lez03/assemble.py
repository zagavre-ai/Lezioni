import json,subprocess,sys,os
from lib import *
O=B+'out/'
PART={1:[0,1,2,3],2:[4,5,6]}
def enc(src,dst):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','17',dst],check=True)
def sigla(f,name):
    if not os.path.exists(O+name+'.mp4'): enc(f,O+name+'.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vn','-ar','48000','-ac','2','-t',f'{dur(O+name+".mp4"):.3f}',O+name+'.wav'],check=True)
def prof(k):
    """composito: slide + tondo + audio P{k}"""
    n=f'PROF{k}'
    if os.path.exists(O+n+'.mp4'): return n
    d=dur(f'{B}clip/slides{k}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}clip/slides{k}.mp4','-i',f'{B}clip/tondo{k}.mp4','-loop','1','-i',B+'mask.png','-loop','1','-i',B+'ring.png',
     '-filter_complex','[1:v][2:v]alphamerge[t];[0:v][t]overlay=1526:150[a];[a][3:v]overlay=1526:150:shortest=1,fade=t=in:st=0:d=0.15,fade=t=out:st=%.3f:d=0.3,format=yuv420p[o]'%(d-0.3),'-map','[o]','-t',f'{d:.3f}','-r','30','-an','-c:v','libx264','-preset','veryfast','-crf','17',O+n+'.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}clip/P{k}.wav','-t',f'{d:.3f}','-ar','48000','-ac','2','-af','apad','-t',f'{d:.3f}',O+n+'.wav'],check=True)
    return n
def pieces(part):
    L=[]
    if part==1:
        sigla(B+'clip/sigla.mp4','SIGLA'); L+=['SIGLA','cover']
    else:
        sigla(B+'clip/sigla.mp4','SIGLA'); L+=['SIGLA','SP']
    maps={0:[1,2],1:[3],2:[4],3:[5],4:[6,7],5:[8],6:[9,10]}
    for k in PART[part]:
        L+=[f'T{k+1}',prof(k+1)]+[f'S{k+1}']+[f'M{m}' for m in maps[k]]+[f'R{k+1}',f'Q{k+1}']
    if part==2: L+=['GL','RF','MF','VER','CI','CO']
    sigla(B+'clip/siglafin.mp4','SIGLAFIN'); L+=['SIGLAFIN']
    return L
def run(part,out):
    L=pieces(part); miss=[n for n in L if not os.path.exists(O+n+'.mp4')]
    if miss: print('MANCANO',miss); return
    tl=[];t=0
    with open(O+f'cat{part}.txt','w') as fv, open(O+f'cat{part}a.txt','w') as fa:
        for n in L:
            d=dur(O+n+'.mp4'); tl.append([n,round(t,3),round(d,3)]); t+=d
            fv.write(f"file '{O}{n}.mp4'\n"); fa.write(f"file '{O}{n}.wav'\n")
    json.dump(tl,open(f'{B}timeline_P{part}.json','w'))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+f'cat{part}a.txt','-c','copy',O+f'audio{part}_raw.wav'],check=True)
    # loudnorm a due passi
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',O+f'audio{part}_raw.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    af=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.8:attack=2:release=50"
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+f'cat{part}.txt','-i',O+f'audio{part}_raw.wav','-map','0:v','-map','1:a','-af',af,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
    print('fatto',out,round(t/60,1),'min')
if __name__=='__main__': run(int(sys.argv[1]),sys.argv[2])
