import sys,os,json,subprocess,re
sys.path.insert(0,'/home/user/w/b')
from order import seq
W='/home/user/w'; OUT=f'{W}/out'; SND='/home/user/Lezioni/kit/suoni'; SIG='/home/user/Lezioni/kit/sigle'
JOIN=0.9
def sh(c): 
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: raise RuntimeError(' '.join(c)[:200]+'\n'+r.stderr[-800:])
    return r.stdout
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
VENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30']
def still(f,out,last):
    a=['-sseof','-0.1'] if last else []
    sh(['ffmpeg','-v','error','-y']+a+['-i',f,'-frames:v','1','-update','1',out])
def joinclip(a,b,out):
    sa,sb=out+'_a.png',out+'_b.png'; still(a,sa,True); still(b,sb,False)
    fc=(f'[0:v]format=yuv420p,fps=30[a];[1:v]format=yuv420p,fps=30[b];[a][b]xfade=transition=fade:duration={JOIN}:offset=0[v];'
        f'[2:a]atrim=0:{JOIN},afade=t=out:st={JOIN-0.25}:d=0.25,aresample=48000,aformat=channel_layouts=stereo[a]')
    sh(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',str(JOIN),'-i',sa,'-loop','1','-framerate','30','-t',str(JOIN),'-i',sb,'-i',f'{SND}/trans.wav','-filter_complex',fc,'-map','[v]','-map','[a]']+VENC+['-c:a','aac','-b:a','192k','-ar','48000','-t',str(JOIN),out])
def sigla(n):
    return f'{SIG}/Sigla_Laboratori_moda_15s.mp4' if n=='ini' else f'{SIG}/Sigla_finale.mp4'
def build(part,final_name,extra_front=(),extra_back=()):
    S=seq()[part]; files=[]; tl=[]; t=0.0
    SG={'SIGLA':f'{SIG}/Sigla_Laboratori_moda_15s.mp4','SIGLA_FIN':f'{SIG}/Sigla_finale_5s_con_avviso_diritti.mp4'}
    order=[(e,SG.get(e,f'{OUT}/{e}.mp4')) for e in S]
    # tutti gli elementi in ordine
    prev=None; items=[]
    for name,f in order:
        if not os.path.exists(f): raise FileNotFoundError(f)
        if prev:
            j=f'{OUT}/J_{part}_{len(items)}.mp4'; joinclip(prev,f,j); items.append(('J',j,JOIN))
        d=dur(f); items.append((name,f,d)); prev=f
    return items
def timelinenames(items,part):
    tl=[];t=0.0
    for n,f,d in items:
        if n!='J':
            m=re.match(r'K_([TQ])(\d)$',n)
            nm=(m.group(1)+m.group(2)) if m else n.replace('K_','')
            tl.append([nm,round(t,3),round(d,3)])
        t+=d
    return tl
def encode(items,out,gain_db=0.0):
    ins=[];fc=[]
    for i,(n,f,d) in enumerate(items): ins+=['-i',f]
    N=len(items)
    cat=''.join(f'[{i}:v][{i}:a]' for i in range(N))+f'concat=n={N}:v=1:a=1[v][a0]'
    fc=cat+f';[a0]volume={gain_db}dB,alimiter=limit=0.89:level=false[a]'
    sh(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[v]','-map','[a]']+VENC+['-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out])
def measure(items):
    ins=[];
    for n,f,d in items: ins+=['-i',f]
    N=len(items)
    cat=''.join(f'[{i}:a]' for i in range(N))+f'concat=n={N}:v=0:a=1,loudnorm=I=-16:TP=-1.5:print_format=json'
    r=subprocess.run(['ffmpeg','-v','info','-y']+ins+['-filter_complex',cat,'-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rfind('{'):r.rfind('}')+1]); return float(j['input_i']),float(j['input_tp'])
if __name__=='__main__':
    part=int(sys.argv[1]); pt=sys.argv[2]
    items=build(part,pt)
    i,tp=measure(items); gain=-16-i; print('loudness',i,tp,'gain',gain)
    encode(items,f'{W}/final/{pt}.mp4',gain)
    json.dump(timelinenames(items,part),open(f'{W}/final/timeline_Parte{part}.json','w'))
