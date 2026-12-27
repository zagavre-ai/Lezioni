import sys,os,json,subprocess,shutil
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
from eng import *
import bpiece as B
import dpiece as DP
import mpiece as MP
MAPK={1:1,2:2,3:6,4:10,5:11}
def ok(p): return os.path.exists(p) and os.path.getsize(p)>1000
def reenc(src,out):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-r','30','-c:a','aac','-b:a','256k','-ar','48000','-ac','2',out],check=True)
def plan(part):
    P=['SIG']
    if part==1:
        P+=['COV1']
        for k in range(1,8): P+=[f'T{k}',f'D{k}',f'AN{k}']+[f'MAP{m}' for m,kk in MAPK.items() if kk==k]+[f'RIP{k}',f'Q{k}']
        P+=['GLO1','RIE1','FIN1','SIGF']
    else:
        P+=['COV2','RCP']
        for k in range(8,12): P+=[f'T{k}',f'D{k}',f'AN{k}']+[f'MAP{m}' for m,kk in MAPK.items() if kk==k]+[f'RIP{k}',f'Q{k}']
        P+=['GLO2','RIE2','VER','FIN2','SIGF']
    return P
def build_part(part,od,only=None):
    os.makedirs(od,exist_ok=True)
    mask=od+'/mask.png';DP.mask(mask)
    page=1;info={}
    for n in plan(part):
        out=f'{od}/{n}.mp4'
        if only and n not in only: 
            pass
        if n=='SIG': 
            if not ok(out): reenc(K+'sigle/Sigla_Laboratori_moda_15s.mp4',out)
            info[n]={'L':dur(out),'pages':0};continue
        if n=='SIGF':
            if not ok(out): reenc(K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4',out)
            info[n]={'L':dur(out),'pages':0};continue
        if n.startswith('COV'):
            if not ok(out): o,L,m=B.cover(part,od)
            info[n]={'L':dur(out),'pages':1};page=max(page,2);continue
        if n[0]=='D' and n[1:].isdigit():
            k=int(n[1:])
            if not ok(out):
                segs,em,data,hp,rs=DP.build(k,page,od);L=em.total+1.3
                sl=f'{od}/D{k}_slides.mp4';render_scene(hp,L,sl);DP.compose(k,segs,L,sl,out,mask)
                json.dump({'L':L,'groups':data,'segs':segs},open(f'{od}/D{k}.json','w'),ensure_ascii=False);os.remove(sl)
            j=json.load(open(f'{od}/D{k}.json'));info[n]={'L':j['L'],'pages':len(j['groups'])};page+=len(j['groups']);continue
        if not ok(out):
            if n[0]=='T' : B.titolo(int(n[1:]),od,page)
            elif n.startswith('MAP'): MP.mappa(int(n[3:]),od,page)
            elif n.startswith('AN'): B.approf(int(n[2:]),od,page)
            elif n.startswith('RIP'): B.ripasso(int(n[3:]),od,page)
            elif n[0]=='Q': B.quiz(int(n[1:]),od,page)
            elif n.startswith('GLO'): B.glossario(part,od,page)
            elif n.startswith('RIE'): B.ripfinale(part,od,page)
            elif n=='RCP': B.spiegone(od,page)
            elif n.startswith('FIN'): B.fine(part,od,page)
            elif n=='VER': B.verifica(od,page)
        info[n]={'L':dur(out),'pages':1};page+=1
    json.dump({'info':info,'missing':sorted(B.MISSING)},open(od+'/info.json','w'),indent=1)
    return info
def add_trans(od,P,info):
    """trans.wav nell'ultimo secondo di ogni pezzo tranne l'ultimo"""
    outs=[]
    for i,n in enumerate(P):
        src=f'{od}/{n}.mp4';dst=f'{od}/{n}_t.mp4'
        if i<len(P)-1 and not ok(dst):
            L=info[n]['L']
            fc=f"[1:a]aformat=channel_layouts=stereo,volume=6dB,adelay={int((L-1.05)*1000)}|{int((L-1.05)*1000)}[tr];[0:a][tr]amix=inputs=2:normalize=0:duration=first[a]"
            subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',K+'suoni/trans.wav','-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000',dst],check=True)
        outs.append(dst if i<len(P)-1 else src)
    return outs
def concat(files,out):
    lst=out+'.txt';open(lst,'w').write(''.join(f"file '{f}'\n" for f in files))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',out],check=True)
if __name__=='__main__':
    part=int(sys.argv[1]);od=W+f'out/P{part}'
    info=build_part(part,od);P=plan(part)
    fs=add_trans(od,P,info);concat(fs,od+f'/parte{part}_cat.mp4')
    print('totale',sum(i['L'] for i in info.values()),'mancanti',sorted(B.MISSING))
