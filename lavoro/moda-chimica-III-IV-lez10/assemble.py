import sys,json,os,glob
sys.path.insert(0,'/work/lez10')
from lesson import *
from prof import piece,subclips
import prof as PR
SIG='/home/user/Lezioni/kit/sigle/Sigla_Chimica_moda_15s.mp4'; FIN='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def P(nm): return f'{W}/s/{nm}.mp4'
def build_scenes():
    out={}
    out['cover']=cover(); 
    for m in (1,2,3,4,5): out[f'map{m}']=maps.make_map(m,BASE[f'M{m}'])
    out['mapMF']=maps.make_map(6,BASE['MF'])
    stills()
    for k in range(1,6): out[f'tit{k}']=title_scene(k,TOPICS[k-1]); out[f'pill{k}']=pill(k); out[f'quiz{k}']=quiz_scene(k)
    qs=['Come si fa un tessuto che non si stira?','Come funziona un’imbozzimatrice a tamburi?','Come fa il sapone a staccare lo sporco?','Perché un tessuto ingiallito torna più bianco?','Come si scopre quale appretto c’è su un tessuto?']
    for k in range(1,6): out[f'app{k}']=appro_scene(k,BASE[f'A{k}'],qs[k-1],img(['IMG_A1_camicia','IMG_A2_imbozzimatrice','IMG_A3_detergente','IMG_A4_azzurranti','IMG_A5_analisi'][k-1]))
    out['gloss']=glossario(); out['riep']=riepilogo(); out['spiegone']=spiegone(); out['verifica']=verifica(); out['compint']=compiti_intro(); out['compiti']=compiti()
    return out
PART1=['SIG','cover','INTRO','tit1','T1a','app1','T1b','map1','pill1','quiz1','tit2','T2a','app2','T2b','map2','pill2','quiz2','tit3','T3a','app3','T3b','map3','pill3','quiz3','FIN']
PART2=['SIG','spiegone','tit4','T4','app4','map4','pill4','quiz4','tit5','T5a','app5','T5b','map5','pill5','quiz5','gloss','riep','mapMF','verifica','FIN','compint','compiti']
def path(n):
    return {'SIG':SIG,'FIN':FIN}.get(n,P(n))
def norm_clip(n):
    o=f'{W}/n/{n}.mp4'; src=path(n); os.makedirs(W+'/n',exist_ok=True)
    if os.path.exists(o) and os.path.getmtime(o)>=os.path.getmtime(src): return o
    r=sh(['ffmpeg','-v','error','-y','-i',src,'-c:v','copy','-af','aformat=channel_layouts=stereo:sample_rates=48000','-c:a','aac','-b:a','192k','-ar','48000',o]); 
    if r.returncode: print(r.stderr[-400:]); raise SystemExit
    return o
def assemble(names,out,titles):
    cl=[norm_clip(n) for n in names]
    lst=out+'.txt'; open(lst,'w').write(''.join(f"file '{c}'\n" for c in cl))
    # misura volume
    a=sh(['ffmpeg','-nostats','-f','concat','-safe','0','-i',lst,'-vn','-af','ebur128=peak=true','-f','null','-']).stderr
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',a)[-1]); g=-16-I; print('LUFS',I,'gain',g)
    r=sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-af',f'volume={g:.2f}dB,alimiter=limit=0.85:level=disabled','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out])
    if r.returncode: print(r.stderr[-600:]); raise SystemExit
    t=0;tl=[]
    for n,c in zip(names,cl): tl.append([n,round(t,3),titles.get(n,n)]); t+=dur(c)
    json.dump(tl,open(out.replace('.mp4','_timeline_raw.json'),'w'),indent=0)
    return tl
if __name__=='__main__':
    what=sys.argv[1]
    if what=='scene': 
        out=build_scenes(); json.dump({k:v for k,v in out.items()},open(B+'/scenes.json','w'),default=str,indent=0); print({k:round(v['dur']) for k,v in out.items()})
