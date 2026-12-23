import sys,os,json,subprocess
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import plan
W='/tmp/claude-0/s/859877325679/scratchpad/w/';R='/home/user/Lezioni/'
SIG={'sigla':R+'scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4','sigla_fine':R+'kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'}
def conv(k):
    o=W+'pz/'+k+'.mkv'
    if not os.path.exists(o):
        subprocess.run(['ffmpeg','-v','error','-y','-i',SIG[k],'-vf','fps=30,scale=1920:1080','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','2',o],check=True)
    return o
FILES={'cover':'COVER','S':'S','G':'G','RF':'RF','MF':'MF','V':'V','CI':'CI','C':'C'}
def fname(e):
    t=e[0]
    if t in SIG: return conv(t)
    if t in('T','P','M','R','Q'): return W+'pz/%s%d.mkv'%(t,e[1])
    if t=='A': return W+'pz/%s.mkv'%e[1]
    return W+'pz/%s.mkv'%FILES[t]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
TOPIC={0:1,1:1,2:1,3:2,4:2,5:3,6:3,7:3,8:4,9:4,10:5,11:5}
def tname(e,cnt):
    t=e[0]
    if t=='sigla': return 'sigla_in'
    if t=='sigla_fine': return 'sigla_fine'
    if t=='cover': return 'cover'
    if t in('T','M','R','Q'): return '%s%d'%(t,e[1])
    if t=='P':
        k=TOPIC[e[1]];cnt[k]=cnt.get(k,0)+1;return 'D%d%s'%(k,'' if cnt[k]==1 else chr(96+cnt[k]))
    if t=='A': return 'A'+e[1].split('_')[0][1:]
    return {'S':'SPIEGONE','G':'GLOSSARIO','RF':'RIPASSO_FINALE','MF':'MAPPA_FINALE','V':'VERIFICA','CI':'COMPITI_INTRO','C':'COMPITI'}[t]
def main(part):
    seq=plan.P1 if part==1 else plan.P2;cnt={};t=0;TL=[];L=[];miss=[]
    for e in seq:
        f=fname(e)
        if not os.path.exists(f) or (f.startswith(W+'pz') and not os.path.exists(f+'.ok') and e[0] not in('sigla','sigla_fine')): miss.append(f);continue
        d=dur(f);TL.append([tname(e,cnt),round(t,3),round(d,3)]);L.append("file '%s'\n"%f);t+=d
    open(W+'lista_P%d.txt'%part,'w').writelines(L);json.dump(TL,open(W+'timeline_Parte%d.json'%part,'w'))
    print('Parte',part,round(t/60,2),'min','mancano:',[os.path.basename(m) for m in miss])
if __name__=='__main__':
    for p in (1,2): main(p)
