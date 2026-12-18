import os,re,json,subprocess
from lib import *
BGD=B+'bg_dark.mp4'
TXT={x['nome']:x['testo'] for x in json.load(open(D+'testi_voci.json'))}
def estdur(text):return max(3.0,len(text.split())/2.35+0.8)
def voice(name,text=None):
    """(path o None, durata)"""
    for p in (D+name+'.wav',B+'vox/'+name+'.wav'):
        if os.path.exists(p):return p,dur(p)
    return None,estdur(text or TXT[name])
def sentences(text):
    s=re.split(r'(?<=[.?!:])\s+',text.strip());return [x for x in s if x]
def sent_times(path,text,d):
    """istanti di inizio di ogni frase (s) nella voce"""
    S=sentences(text);n=len(S)
    if n<=1:return [0.0]
    L=[max(1,len(x)) for x in S];tot=sum(L);prop=[];c=0
    for x in L:prop.append(d*c/tot);c+=x
    if not path:return prop
    r=subprocess.run(['ffmpeg','-v','info','-i',path,'-af','silencedetect=noise=-33dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
    se=[float(m) for m in re.findall(r'silence_end: ([\d.]+)',r)];ss=[float(m) for m in re.findall(r'silence_start: ([\d.]+)',r)]
    gaps=[(e,e-s) for s,e in zip(ss,se) if s>0.3 and e<d-0.2]
    if len(gaps)<n-1:return prop
    # scelgo le n-1 pause migliori vicine alle posizioni proporzionali
    chosen=[];used=set()
    for k in range(1,n):
        best=min(range(len(gaps)),key=lambda i:abs(gaps[i][0]-prop[k])-0.3*gaps[i][1] if i not in used else 1e9)
        used.add(best);chosen.append(gaps[best][0])
    chosen.sort();return [0.0]+[max(0.0,x-0.05) for x in chosen]
def scheda(out,T,layers,audio,bg='dark',fin=0.3,fout=0.3,bgoff=0.0):
    """layers: [(png,t0,fade)] (png opachi o trasparenti, restano fino alla fine); audio: [(path,t0,vol,tipo)]"""
    if os.path.exists(out):return
    ins=[];fc=''
    if bg=='dark':ins+=['-ss',f'{bgoff:.2f}','-i',BGD]
    else:ins+=['-f','lavfi','-i','color=c=white:s=1920x1080:r=30']
    fc+=f'[0:v]fps=30,trim=0:{T:.3f},setpts=PTS-STARTPTS[b0];';cur='b0'
    for i,(p,t0,fd) in enumerate(layers):
        ins+=['-loop','1','-framerate','30','-t',f'{T:.3f}','-i',p]
        fc+=f'[{i+1}:v]format=rgba,fade=t=in:st={t0:.3f}:d={fd}:alpha=1[l{i}];[{cur}][l{i}]overlay=0:0:eof_action=pass[b{i+1}];';cur=f'b{i+1}'
    fc+=f'[{cur}]fade=t=in:st=0:d={fin},fade=t=out:st={T-fout:.3f}:d={fout},format=yuv420p[vo];'
    n=len(layers)+1;an=[]
    for j,(ap,t0,vol,tipo) in enumerate(audio):
        ins+=['-i',ap];ms=int(t0*1000)
        f='loudnorm=I=-16:TP=-1.5,' if tipo=='voce' else ''
        if tipo=='trans':f='afade=t=out:st=0.7:d=0.5,'
        if tipo=='jingf':f='afade=t=out:st=1.4:d=0.5,'
        fc+=f'[{n+j}:a]{f}volume={vol},aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},afade=t=in:st={t0:.3f}:d=0.03[x{j}];';an.append(f'[x{j}]')
    if not an:
        ins+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo'];fc+=f'[{n}:a]atrim=0:{T:.3f}[ao]'
    else:
        fc+=''.join(an)+f'amix=inputs={len(an)}:normalize=0:duration=longest,atrim=0:{T:.3f},afade=t=out:st={T-0.06:.3f}:d=0.06[ao]'
    sh(['ffmpeg','-y','-v','error',*ins,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f'{T:.3f}','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out])
