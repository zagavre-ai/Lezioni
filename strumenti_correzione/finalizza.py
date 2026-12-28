# Coda lez12: da COMPITI.wav (Kore) a video finale. uso: python3 -I finalizza.py COMPITI.wav lavoro_dir [--fake t1,t2,t3,t4,t5]
import sys,os,json,re,subprocess,numpy as np,wave
V,D=sys.argv[1:3];D=os.path.abspath(D);V=os.path.abspath(V);FAKE=None
if '--fake' in sys.argv:FAKE=[float(x) for x in sys.argv[sys.argv.index('--fake')+1].split(',')]
W='/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez12/';os.makedirs(D,exist_ok=True)
SND='/home/user/Lezioni/kit/suoni/'
def sh(*a):subprocess.run(list(a),check=True)
# 1) voce a 48k mono normalizzata -16 LUFS
sh('ffmpeg','-v','error','-y','-i',V,'-ac','1','-ar','48000','-af','loudnorm=I=-16:TP=-1.5:LRA=7',D+'/voce.wav')
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
x=rd(D+'/voce.wav');SR=48000
# 2) inizi dei compiti
if FAKE:starts=FAKE;txt=None
else:
    sh('python3','/home/user/Lezioni/kit/tools/trascrivi.py',D+'/voce.wav',D+'/tr')
    segs=json.load(open(D+'/tr.json'));wd=[]
    for s in segs:
        for t,p in s['parole']:
            if p[:1] in ('▁',' ') or not wd:wd.append([t,p.lstrip('▁ ')])
            else:wd[-1][1]+=p
    txt=' '.join(w for _,w in wd);json.dump(wd,open(D+'/parole.json','w'),ensure_ascii=False)
    norm=lambda s:re.sub(r'[^a-zàèéìòù ]','',s.lower())
    keys=[['spiega','quali','pensatori'],['analizza','il','ruolo'],['spiega','cosa','si'],['descrivi','le','innovazioni'],['svolgi','i','compiti']]
    nw=[norm(w) for _,w in wd];starts=[]
    for k in keys:
        for i in range(len(nw)-2):
            if nw[i:i+3]==k:starts.append(wd[i][0]);break
        else:raise SystemExit('inizio non trovato: %s'%k)
print('inizi',starts)
# 3) punti di taglio nel silenzio prima di ogni inizio
rms=np.array([np.sqrt((x[i:i+240]**2).mean()) for i in range(0,len(x)-240,240)])  # 5 ms
thr=0.01
def cut_before(s):
    a=int(max(0,s-1.2)*200);b=int(s*200);seg=rms[a:b]<thr
    best=(0,None);i=0
    while i<len(seg):
        if seg[i]:
            j=i
            while j<len(seg) and seg[j]:j+=1
            if j-i>best[0]:best=(j-i,(i+j)//2)
            i=j
        else:i+=1
    if best[1] is None:raise SystemExit('nessun silenzio prima di %.2f'%s)
    return (a+best[1])/200,best[0]/200
cuts=[];
for s in starts[1:]:
    c,l=cut_before(s);cuts.append(c);print('taglio %.2f (silenzio %.2f s)'%(c,l))
# fine voce: ultimo suono + coda
nz=np.where(rms>thr)[0];vend=(nz[-1]+1)/200+0.15;vend=min(vend,len(x)/SR)
# start di ogni compito = taglio precedente (primo: dall'inizio del primo parlato)
first=max(0,starts[0]-0.15);bounds=[first]+cuts+[vend]
# 4) layout coda
INTRO=3.6;GAP=0.9;V0=4.3
seg=[];t=V0;starts_tail=[]
aud=np.zeros(int((V0+sum(b-a for a,b in zip(bounds[:-1],bounds[1:]))+GAP*5+3)*SR),np.float32)
for k in range(5):
    a,b=bounds[k],bounds[k+1];part=x[int(a*SR):int(b*SR)].copy();n=len(part);fi=int(0.03*SR)
    part[:fi]*=np.linspace(0,1,fi);part[-fi:]*=np.linspace(1,0,fi)
    off=t+(starts[k]-a)  # istante in cui comincia la prima parola
    aud[int(t*SR):int(t*SR)+n]+=part;starts_tail.append((t,t+n/SR,off));t+=n/SR+GAP
tot=starts_tail[-1][1]+2.2
aud=aud[:int(tot*SR)]
# jingle e transizione
def snd(f):
    sh('ffmpeg','-v','error','-y','-i',SND+f,'-ac','1','-ar','48000',D+'/'+f);return rd(D+'/'+f)
for f,at,g in (('trans.wav',0.0,1.0),('titolo.wav',0.55,1.0)):
    s=snd(f)*g;aud[int(at*SR):int(at*SR)+len(s)]+=s[:len(aud)-int(at*SR)]
aud=np.clip(aud,-1,1)
import wave as _w
w=_w.open(D+'/coda.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((aud*32767).astype(np.int16).tobytes());w.close()
# sequenza grafica
st=starts_tail;S=[]
S.append(['A1',3.25,0.5])
def mid(k):return (st[k][1]+st[k+1][0])/2   # centro del vuoto tra compito k e k+1
S.append(['A2',mid(0)-0.15,0.3]);S.append(['B3',mid(1)-0.25,0.5]);S.append(['B4',mid(2)-0.15,0.3]);S.append(['CL',mid(3)-0.25,0.5])
T={"compiti_json":W+"compiti_testi.json","ref_frame":W+"ref_esercizi.png","sigla_frame":W+"sigla_still.png","sigla_dissolve":0.6,
 "chiusura_testo":"Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.","seq":S,"totale":round(tot,3)}
json.dump(T,open(D+'/tempi.json','w'),indent=1);print(json.dumps(T))
if not os.path.exists(D+'/coda.mp4') or os.environ.get('RERENDER'):sh('python3','-I',W+'tools/coda.py',D+'/tempi.json',D+'/coda.mp4')
# 5) unione: video A + coda (copia), audio A + coda -> AAC
open(D+'/lista.txt','w').write("file '%spartA.mp4'\nfile '%s/coda.mp4'\n"%(W,D))
sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'/lista.txt','-c','copy',D+'/video_nosnd.mp4')
sh('ffmpeg','-v','error','-y','-i',W+'audioA.wav','-i',D+'/coda.wav','-filter_complex','[1:a]aformat=channel_layouts=stereo[b];[0:a][b]concat=n=2:v=0:a=1[o]','-map','[o]','-ac','2','-ar','48000',D+'/audio_full.wav')
sh('ffmpeg','-v','error','-y','-i',D+'/video_nosnd.mp4','-i',D+'/audio_full.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',D+'/Letteratura_Lez12_Parte1_1080p_v2.mp4')
json.dump({'tail_start':3321.6,'voci':st,'tot':tot},open(D+'/info.json','w'))
print('OK')
# 6) timeline e scheda sul video finale (T/Q misurati sul video; coda dal punto 3321.6)
Tt=[142.21,617.24,1111.29,1692.10,2365.20];Qq=[613.49,1107.59,1688.36,2361.49,3121.14];VF=3312.07
fin=3321.6+tot
tl=[]
for k in range(5):
    tl.append(['T%d'%(k+1),Tt[k],round(Qq[k]-Tt[k],3)]);tl.append(['Q%d'%(k+1),Qq[k],round((Tt[k+1] if k<4 else VF)-Qq[k],3)])
tl.append(['VF',VF,round(3321.6-VF,3)]);tl.append(['COMPITI',3321.6,round(tot,3)])
tl.sort(key=lambda r:r[1]);json.dump(tl,open(D+'/timeline_Parte1_v2.json','w'),ensure_ascii=False,indent=1)
sh('python3','/home/user/Lezioni/kit/tools/scheda_da_timeline.py',D+'/Letteratura_Lez12_Parte1_1080p_v2.mp4',D+'/timeline_Parte1_v2.json',W+'voci/scambio/letteratura-V-lez12/quiz_argomenti.json','Narrativa e saggistica del primo Novecento · Parte 1',D+'/scheda_pubblicazione_Parte1_v2.json','Letteratura italiana (V)')
print('FINE')
