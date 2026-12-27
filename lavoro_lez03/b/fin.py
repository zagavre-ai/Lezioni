# fin.py N : render definitivo con voci reali, codifica, loudnorm, controllo rapido, extra. Log in /home/user/work/finN.log
import sys,os,glob,subprocess,re,json
N=int(sys.argv[1]); W='/home/user/work/'; PI=W+f'p{N}/'; OUT=PI+'out/'; os.makedirs(OUT,exist_ok=True)
def sh(c,**k): print('>>',c if isinstance(c,str) else ' '.join(c)[:150],flush=True); return subprocess.run(c,shell=isinstance(c,str),**k)
# 1 pulizia delle bozze
for b in glob.glob(PI+'*.bozza'):
    base=b[:-6]
    for x in (base,base+'.ok',b): 
        if os.path.exists(x): os.remove(x)
for f in glob.glob(PI+'pezzi/*.mp4*'):
    nm=os.path.basename(f)
    if not re.match(r'^(PROF|TIT|QUIZ)\d+\.mp4',nm): os.remove(f)
env=dict(os.environ,VOX_FINALE='1')
r=sh(f'cd {W}b && python3 lez.py {N}',env=env); 
lista=PI+'lista.txt'
if not os.path.exists(lista): sys.exit('lista mancante')
name=f'Laboratori_Lez3_Parte{N}_1080p.mp4'
sh(f'python3 /home/user/Lezioni/kit/tools/finale_a_pezzi.py {lista} {OUT}raw.mp4')
sh(f'cd {OUT} && ffmpeg -v error -y -i raw.mp4 -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-15.5:TP=-3.5:LRA=11,alimiter=limit=0.66:level=disabled" -c:a aac -b:a 192k -ar 48000 -movflags +faststart {name} && rm -rf raw.mp4 raw.mp4.gruppi')
sh(f'cd {W}b && python3 extra.py {N}')
sh(f'cd {OUT} && python3 /home/user/Lezioni/kit/tools/controllo_rapido.py {name} "Gonna" .')
sh(f'cd {W}b && python3 dispensa.py {N}')
open(PI+'fin.fatto','w').write('1'); print('FINITO',flush=True)
