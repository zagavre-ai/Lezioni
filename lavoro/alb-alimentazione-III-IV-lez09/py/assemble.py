# -*- coding: utf-8 -*-
import sys,os,json,re,subprocess
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
OUT=f'{LAV}/out'; ASM=f'{LAV}/asm'; os.makedirs(ASM,exist_ok=True)
INS=['INS_A1_RESIDUO','AP_A1','INS_A2_CAFFE','INS_A2_TE','AP_A2','INS_A3_VINIFICAZIONE','AP_A3','INS_A4_SPUMANTE','INS_A4_CALORIE','AP_A4','INS_A5_BIRRA','AP_A5','INS_A6_DISTILLAZIONE','AP_A6']
def is_voice(n): return not (n in ('SIGLA','SIGLAF') or re.match(r'^(T\d|Q\d|V|CI|MF)$',n))
PL=json.load(open(f'{OUT}/plan_pagine.json'))
ORD=[p['name'] for p in PL]
i4=ORD.index('T4')
PARTS={1:['SIGLA']+ORD[:i4], 2:['SIGLA','S2']+ORD[i4:]+['G0','Z1','MF','V','SIGLAF','CI','K0']}
def code(n):
    if n=='SIGLA' or n=='SIGLAF': return 'S' if n=='SIGLA' else 'F'
    if n=='COV': return 'C'
    m=re.match(r'^A(\d)[a-g]$',n)
    if m: return f'D{m.group(1)}'
    if n=='D0': return 'D0'
    if n in INS: return 'A'+n.split('_A')[1][0]
    if n=='S2': return 'R'
    if n=='G0': return 'G'
    if n=='Z1': return 'Z'
    return n
def prep_sigle():
    for nm,src in [('SIGLA',f'{LAV}/sigla.mp4'),('SIGLAF',f'{LAV}/sigla_fin.mp4')]:
        if os.path.exists(f'{OUT}/{nm}.mp4.ok'): continue
        r=sh(['ffmpeg','-y','-v','error','-i',src,'-an','-vf','scale=1920:1080:flags=lanczos,fps=30']+enc_args(f'{OUT}/{nm}.mp4')[:-1]+[f'{OUT}/{nm}.mp4'])
        sh(['ffmpeg','-y','-v','error','-i',src,'-vn','-ar','48000','-ac','2','-c:a','pcm_s16le',f'{OUT}/{nm}.wav']); open(f'{OUT}/{nm}.mp4.ok','w').write('1')
def norm(n,tgt=-16.0):
    src=f'{OUT}/{n}.wav'; dst=f'{ASM}/n_{n}.wav'
    if os.path.exists(dst) and os.path.getmtime(dst)>=os.path.getmtime(src): return
    g=0.0
    if is_voice(n):
        r=sh(['ffmpeg','-hide_banner','-i',src,'-af','ebur128','-f','null','-']).stderr
        m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r)
        if m and float(m[-1])>-60: g=tgt-float(m[-1])
    nf=int(sh(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',f'{OUT}/{n}.mp4']).stdout.strip())
    sh(['ffmpeg','-y','-v','error','-i',src,'-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=false,apad=whole_dur={nf/30:.5f},atrim=end={nf/30:.5f}','-c:a','pcm_s16le','-ar','48000','-ac','2',dst])
def build(part,final=True):
    prep_sigle()
    names=PARTS[part]; miss=[n for n in names if not os.path.exists(f'{OUT}/{n}.mp4.ok')]
    if miss: print('mancano',miss); return
    for n in names: norm(n)
    # lista video e audio
    lv=f'{ASM}/p{part}_v.txt'; la=f'{ASM}/p{part}_a.txt'; t=0.0; TL=[]
    open(lv,'w').write(''.join(f"file '{OUT}/{n}.mp4'\n" for n in names)); open(la,'w').write(''.join(f"file '{ASM}/n_{n}.wav'\n" for n in names))
    for n in names:
        d=dur(f'{ASM}/n_{n}.wav'); TL.append([code(n),round(t,3),round(d,3),n]); t+=d
    json.dump(TL,open(f'{ASM}/timeline_full_Parte{part}.json','w'))
    json.dump([[a,b,c] for a,b,c,_ in TL],open(f'{ASM}/timeline_Parte{part}.json','w'))
    wav=f'{ASM}/p{part}.wav'
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',la,'-c:a','pcm_s16le',wav])
    L,Pk=lufs(wav); print('parte',part,'LUFS',L,'picco',Pk,'durata',round(t,1))
    wav2=f'{ASM}/p{part}_g.wav'; m4a=f'{ASM}/p{part}.m4a'; comp=0.5; ok=False
    for lim in (0.5,0.42,0.36,0.30,0.25):
        g=-16.0-L+comp
        sh(['ffmpeg','-y','-v','error','-i',wav,'-af',f'volume={g:.2f}dB,alimiter=limit={lim}:attack=5:release=60:level=false,lowpass=f=16500','-c:a','pcm_s16le',wav2])
        if not final:
            I2,TP=lufs(wav2); print(' (prova) limite',lim,'LUFS',I2,'picco',TP,flush=True); break
        sh(['ffmpeg','-y','-v','error','-i',wav2,'-c:a','aac','-b:a','192k','-ar','48000',m4a])
        I2,TP=lufs(m4a); print(' limite',lim,'dopo AAC: LUFS',I2,'picco vero',TP,flush=True)
        if TP is not None and TP<=-1.0 and abs(I2+16)<=0.9: ok=True; break
        comp+=(-16-I2)*0.8
    if final and not ok: print('ATTENZIONE: audio fuori limiti'); 
    if not final: return
    vid=f'{ASM}/p{part}_v.mp4'
    r=sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lv,'-c','copy','-an',vid]); 
    if r.returncode: print(r.stderr[-400:]); return
    outf=f'{ASM}/Scienza_alimentazione_Lez9_Parte{part}_1080p.mp4'
    r=sh(['ffmpeg','-y','-v','error','-i',vid,'-i',m4a,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',outf])
    if r.returncode: print(r.stderr[-400:]); return
    nf=int(sh(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',outf]).stdout.strip())
    print(outf,'fotogrammi',nf,'attesi',round(t*30,1),'durata',dur(outf),'MB',round(os.path.getsize(outf)/2**20,1))
if __name__=='__main__':
    part=int(sys.argv[1]); build(part,final='--prova' not in sys.argv)
