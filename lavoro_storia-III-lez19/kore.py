import json,os,re,subprocess,sys,glob
sys.path.insert(0,'.');sys.path.insert(0,'blu')
from dati import *
import maps as MP
VOX='vox'   # voci Kore: vox/NOME.wav
K='/home/user/Lezioni/kit/'
TV={x['nome']:x['testo'] for x in json.load(open('../scambio/testi_voci.json'))}
def ffd(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def dur_voce(n):
    f=f'{VOX}/{n}.wav'
    return ffd(f) if os.path.exists(f) else len(TV[n].split())/2.45+0.4
def frasi(t): return [s.strip() for s in re.split(r'(?<=[.!?])\s+',t) if s.strip()]
def tempi_frasi(n,a0,dur):
    """(inizio,fine,testo) per frase, in proporzione ai caratteri (voci vere: allineate via vox/NOME.al.json se c'è)"""
    fr=frasi(TV[n]); al=f'{VOX}/{n}.al.json'
    if os.path.exists(al):
        P=json.load(open(al)); W=P['words']; nw=len(TV[n].split()); out=[];idx=0
        for s in fr:
            k=len(s.split()); t0=W[min(idx,len(W)-1)][0]; idx+=k; t1=W[min(idx,len(W)-1)][0] if idx<len(W) else P['fine']
            out.append([a0+t0,a0+t1,s])
        return out
    tot=sum(len(s) for s in fr); t=a0; out=[]
    for s in fr:
        d=(dur)*len(s)/tot; out.append([round(t,2),round(t+d,2),s]); t+=d
    return out
def silenzio(d,f): subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{d:.3f}','-c:a','pcm_s16le',f],check=True)
def audio(f,total,voci=(),jingle=()):
    """voci [(nome,t)], jingle [(file,t,vol)] -> wav stereo 48k lungo total"""
    total=round(total*30)/30
    inp=['-f','lavfi','-t',f'{total:.3f}','-i','anullsrc=r=48000:cl=stereo'];fl=[];lab=['[0:a]']
    n=1
    for nm,t in voci:
        p=f'{VOX}/{nm}.wav'
        if not os.path.exists(p): silenzio(dur_voce(nm),f'{VOX}/_{nm}_sil.wav'); p=f'{VOX}/_{nm}_sil.wav'
        inp+=['-i',p]; fl.append(f'[{n}:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,areverse,afade=t=in:d=0.03,areverse,adelay={int(t*1000)}:all=1[x{n}]'); lab.append(f'[x{n}]'); n+=1
    for j,t,v in jingle:
        inp+=['-i',j]; fl.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={int(t*1000)}:all=1[x{n}]'); lab.append(f'[x{n}]'); n+=1
    fc=';'.join(fl+[''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{total:.3f},alimiter=limit=0.95[o]'])
    subprocess.run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',fc,'-map','[o]','-c:a','pcm_s16le','-ar','48000',f],check=True)
