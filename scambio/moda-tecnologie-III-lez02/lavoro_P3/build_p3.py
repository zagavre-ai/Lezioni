from assemble import *
import re
T=json.load(open('titles_P3.json'))
RIPT={ # testi delle righe = quelli di pezzi.js (stesse stringhe)
}
src=open('pezzi.js').read()
def grab(name):
    m=re.search(name+r'=\{(.*?)\};\s*\n',src,re.S);return m.group(1)
def parse_js_lists2(block):
    return {k:json.loads('['+v+']') for k,v in re.findall(r'(C\d):\[(.*?)\]\s*[,}]?\s*(?=C\d:|$)',block,re.S)}
def parse_js_lists(block):
    d={}
    for m in re.finditer(r'(A\d):\[(.*?)\]\s*[,}]?\s*(?=A\d:|$)',block,re.S):
        d[m.group(1)]=re.findall(r'"((?:[^"\\]|\\.)*)"',m.group(2))
    return d
RIP=parse_js_lists2(grab('const RIP'))
prof,gain=prof_audio()
pieces=[]   # (name, file, N, [(offset_sec, array)])
# SIG
sig=K+'sigle/Sigla_Tecnologie_moda_15s.mp4'
run(['ffmpeg','-v','error','-y','-i',sig]+['-vf','fps=30']+FE+['-an','-frames:v','450',P+'pc_SIG.mp4'])
sa=load_wav(sig)[:15*SR]
pieces.append(('SIG',P+'pc_SIG.mp4',450,[(0,sa)]))
# SPIEGONE
v=kore('P3_SPIEGONE');vd=len(v)/SR;N=frames(0.8+vd+1.2)
txt=json.load(open('testi_voci.json'));sp_txt=[x for x in txt if x['nome']=='P3_SPIEGONE'][0]['testo']
sents=re.split(r'(?<=[.!?])\s+',sp_txt);ch=np.array([len(x) for x in sents],float);cum=np.cumsum(ch)/ch.sum()
PZ='/home/user/lez02/p2/pz/'
last={'B1':'P_B1_6','B2':'P_B2_7','B3':'P_B3_7','B4':'P_B4_7','B5':'P_B5_7'}
starts=[cum[0],cum[4],cum[6],cum[7],cum[9]]
states=[('/home/user/lez02/p3/SP0.png',0)]+[(PZ+last[n]+'.png',0.8+vd*st) for n,st in zip(['B1','B2','B3','B4','B5'],starts)]
pieces.append(('SP',still_piece('SP',None,N,states),N,[(0.8,v)]))
jt=lambda n:load_wav(K+f'suoni/{n}.wav')*0.8
for i,k in enumerate(ARGS,1):
    # titolo
    N=frames(5.0);pieces.append((f'T{i}',still_piece(f'T{i}',P+f'T{i}.png',N),N,[(0.2,jt('titolo'))]))
    # prof
    N=frames(M[k]['dur']);pieces.append((f'D{i}',P+f'D_{k}.mp4',N,[(0,prof[k])]))
    # approfondimento
    v=kore(f'P3_{k}_APPROF');vd=len(v)/SR;N=frames(0.8+vd+1.2);d=N/FPS
    states=[(P+f'pz/AN_{k}_0.png',0),(P+f'pz/AN_{k}_1.png',1.5),(P+f'pz/AN_{k}_2.png',0.8+vd*0.38),(P+f'pz/AN_{k}_3.png',0.8+vd*0.68)]
    sf=seqfile(f'AN{i}',states,N)
    fc=(f"[1:v]scale=1376:-1,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1000x562:fps=30[z];"
        f"[0:v][z]overlay=80:250[a];[a][2:v]overlay=0:0:format=auto,{fades(N)},format=yuv420p[v]")
    imgn={'C1':'IMG_P3_macchine','C2':'IMG_P3_laboratorio','C3':'IMG_P3_sicurezza','C4':'IMG_P3_laboratorio_sicurezza','C5':'IMG_P3_fibre_animali'}[k]
    # sfondo come sequenza di un solo png
    run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',P+f'pz/ANbg_{k}.png','-loop','1','-framerate','30','-i',P+f'img/{imgn}.png','-f','concat','-safe','0','-i',sf,
         '-filter_complex',fc.replace('[2:v]','[2:v]fps=30,format=rgba[o];[a][o]').replace('[a][o]overlay=0:0:format=auto','[a][o]overlay=0:0:format=auto') if False else
         f"[2:v]fps=30,format=rgba[o];[1:v]scale=1376:-1,zoompan=z='1+0.0003*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1000x562:fps=30[z];[0:v][z]overlay=80:250[a];[a][o]overlay=0:0:format=auto,{fades(N)},format=yuv420p[v]",
         '-map','[v]','-frames:v',str(N)]+FE+['-an',P+f'pc_AN{i}.mp4'])
    pieces.append((f'AN{i}',P+f'pc_AN{i}.mp4',N,[(0.8,v)]))
    # pillola
    v=kore(f'P3_{k}_RIPASSO');vd=len(v)/SR;L=RIP[k];vs=3.4;N=frames(vs+vd+1.2)
    ch=np.array([len(x) for x in L],float);cum=np.concatenate([[0],np.cumsum(ch)])/ch.sum()
    states=[(P+f'pz/P_{k}_0.png',0)]+[(P+f'pz/P_{k}_{j+1}.png',vs+vd*cum[j]) for j in range(len(L))]+[(P+f'pz/P_{k}_{len(L)+1}.png',vs+vd+0.3)]
    pieces.append((f'P{i}',still_piece(f'P{i}',None,N,states),N,[(0,jt('repaso')),(vs,v)]))
    # quiz
    N=frames(5.0);pieces.append((f'Q{i}',still_piece(f'Q{i}',P+f'Q{i}.png',N),N,[(0.5,jt('quiz'))]))

# --- FINE
import re as _re
def sents(n):
    t=[x for x in txt if x['nome']==n][0]['testo'];S=_re.split(r'(?<=[.!?])\s+',t);ch=np.array([len(x) for x in S],float);return S,np.concatenate([[0],np.cumsum(ch)])/ch.sum()
# glossario
v=kore('P3_GLOSSARIO');vd=len(v)/SR;N=frames(0.8+vd+1.2);S,cu=sents('P3_GLOSSARIO')
st=[(P+'pz/GL_0.png',0)]+[(P+f'pz/GL_{j}.png',0.8+vd*cu[j]) for j in range(1,14)]
pieces.append(('GL',still_piece('GL',None,N,st),N,[(0.8,v)]))
# ripasso finale
v=kore('P3_RIPASSO_FINALE');vd=len(v)/SR;N=frames(0.8+vd+1.2);S,cu=sents('P3_RIPASSO_FINALE')
idx=[2,3,4,5,6,8,9,10,11,12,14,15,16,17,18]
st=[(P+'pz/RF_0.png',0)]+[(P+f'pz/RF_{j+1}.png',0.8+vd*cu[i]) for j,i in enumerate(idx)]
pieces.append(('RF',still_piece('RF',None,N,st),N,[(0.8,v)]))
# verifica
v=kore('P3_VERIFICA');vd=len(v)/SR;N=frames(1.0+vd+1.2)
pieces.append(('VER',still_piece('VER',P+'pz/VER.png',N),N,[(0.5,jt('quiz')),(1.0,v)]))
# sigla finale
sf=K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
run(['ffmpeg','-v','error','-y','-i',sf,'-vf','fps=30']+FE+['-an','-frames:v','150',P+'pc_SF.mp4'])
pieces.append(('SF',P+'pc_SF.mp4',150,[(0,load_wav(sf)[:5*SR])]))
# intro compiti
N=frames(3.5);pieces.append(('CI',still_piece('CI',P+'pz/CI.png',N),N,[(0.2,jt('titolo'))]))
# compiti
v=load_wav(P+'vox/COMPITI.wav');g=-16-lufs(v);v=v*10**(g/20);f=int(.03*SR);v[:f]*=np.linspace(0,1,f);v[-f:]*=np.linspace(1,0,f)
TT=json.load(open(P+'COMPITI_tempi.json'));lead=0.6;vd=len(v)/SR;N=frames(lead+vd+1.0)
st=[(P+'pz/CP_1.png',0)]+[(P+f'pz/CP_{j+1}.png',lead+TT[j]['inizio_s']-0.3) for j in range(1,5)]
pieces.append(('CP',still_piece('CP',None,N,st),N,[(lead,v)]))
v=kore('P3_COMPITI_FINE');vd=len(v)/SR;N=frames(0.8+vd+1.5)
pieces.append(('CPF',still_piece('CPF',P+'pz/CP_F.png',N),N,[(0.8,v)]))
# timeline e audio
tl=[];f0=0;evs=[]
for n,f,N,ev in pieces:
    tl.append([n,f0/FPS,N/FPS])
    for off,x in ev: evs.append((f0/FPS+off,x))
    if f0>0: evs.append((f0/FPS-1.0,jt('trans')))
    f0+=N
total=f0;mix=np.zeros(total*SR//FPS+SR)
for t,x in evs:
    s=int(round(t*SR)); s=max(s,0); e=min(s+len(x),len(mix)); mix[s:e]+=x[:e-s]
evs2=[(total/FPS-2.0,jt('trans'))]
for t,x in evs2:
    s=int(round(t*SR));mix[s:s+len(x)]+=x[:len(mix)-s] if len(mix)-s<len(x) else x
mix=mix[:total*SR//FPS]
g=-16-lufs(mix);mix*=10**(g/20);print('guadagno master dB',round(g,2),'picco',20*np.log10(np.abs(mix).max()))
open(P+'mix.f32','wb').write(mix.astype(np.float32).tobytes())
run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i',P+'mix.f32','-af','aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample=48000','-ar','48000','-c:a','pcm_s16le',P+'mixL.wav'])
json.dump(tl,open(P+'timeline_P3_raw.json','w'))
open(P+'concat.txt','w').write('\n'.join(f"file '{f}'" for n,f,N,ev in pieces))
print('pezzi',len(pieces),'frames',total,'dur',total/FPS)
