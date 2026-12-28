import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import plan,assemble,pieces
def nm(k): return 'P_'+k if re.match(r'D\d',k) else k
def order(part):
    L=plan.parte1() if part==1 else plan.parte2()
    return [nm(k) for k,_ in L]
def ebur(wav):
    r=sh(['ffmpeg','-nostats','-i',wav,'-af','ebur128=peak=true','-f','null','-'],False).stderr
    i=r.rfind('Summary:'); s=r[i:]
    I=float(re.search(r'I:\s+(-?[\d.]+) LUFS',s).group(1)); tp=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',s).group(1))
    return I,tp
def final(part,mat='Scienza_cultura_alimentazione'):
    o=order(part); M=man()
    miss=[x for x in o if not os.path.exists(OUT+'pezzi/%s.ok'%x)]
    if miss: print('MANCANO',miss); return
    for x in o:
        if x.startswith('P_D'):
            assemble.level_prof(x); M=man()
            if not M[x].get('lim'):
                a=M[x]['audio']; oo=a.replace('.wav','_l.wav')
                sh(['ffmpeg','-y','-v','error','-i',a,'-af','alimiter=limit=0.58:attack=2:release=50:level=disabled','-c:a','pcm_s16le',oo]); os.replace(oo,a)
                p=M[x]; p['lim']=0.58; reg(x,**p); print('limitato',x,ebur(a),flush=True)
    name='Part%d'%part; base=OUT+name
    seq,tl,T=assemble.build_part(name,o,base)
    vo=base+'_video.mp4'; aw=base+'_audio.wav'
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',base+'_v.txt','-c','copy',vo])
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',base+'_a.txt','-c:a','pcm_s16le',aw])
    I,tp=ebur(aw); print('LUFS',I,'peak',tp)
    g=-16-I
    lim=float(os.environ.get('LIM0','0.55')); src=aw
    out=OUT+'Scienza_alimentazione_Lez5_Parte%d_1080p.mp4'%part
    for it in range(8):
        af='volume=%.2fdB,'%g+'aresample=192000,alimiter=limit=%.3f:attack=2:release=50:level=disabled,aresample=48000'%lim
        a2=base+'_audio2.wav'; sh(['ffmpeg','-y','-v','error','-i',src,'-af',af,'-c:a','pcm_s16le',a2])
        m4=base+'_audio.m4a'; sh(['ffmpeg','-y','-v','error','-i',a2,'-c:a','aac','-b:a','192k','-ar','48000',m4])
        I2,tp2=ebur(m4); print('limite',lim,'-> AAC',I2,tp2,flush=True)
        if tp2<=-1.0 and abs(I2+16)<=0.8: break
        if it==0: g0=g
        lim-=0.05
    sh(['ffmpeg','-y','-v','error','-i',vo,'-i',m4,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out])
    print(out,dur(out),os.path.getsize(out)/1e6,'MB frames',round(dur(out)*30))
    json.dump(tl,open(OUT+'timeline_raw_Parte%d.json'%part,'w'))
    # timeline in formato lez04: etichette S,C,D0,G,Tn,Dn,An,Mn,Pn,Qn; la transizione e' unita al pezzo che la precede
    def lab(k):
        m=re.match(r'P_D(\d)',k)
        if m: return 'D'+m.group(1)
        m=re.match(r'AP(\d)',k)
        if m: return 'A'+m.group(1)
        m=re.match(r'PIL(\d)',k)
        if m: return 'P'+m.group(1)
        return {'SIGLA':'S','COP':'C','ARG':'G','SIGLAF':'SF'}.get(k,k)
    T2=[];t=0
    prev=None
    for k,st_,du in tl:
        if k.startswith('TR'):
            T2[-1][2]=round(T2[-1][2]+du,3)
        else: T2.append([lab(k),round(st_,3),round(du,3)])
    json.dump(T2,open(OUT+'timeline_Parte%d.json'%part,'w'))
if __name__=='__main__': final(int(sys.argv[1]))
