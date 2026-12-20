import sys,os,re,json,subprocess,shutil
sys.path.insert(0,'/home/user/lav/tools')
import align,mk_anim,anim
from schede import render_many
W='/home/user/lav';B=W+'/build';P=B+'/p';os.makedirs(P,exist_ok=True);os.makedirs(B+'/v',exist_ok=True)
SND='/home/user/Lezioni/kit/suoni/';LEAD=1.3
VT={x['nome']:x['testo'] for x in json.load(open(W+'/voci/testi_voci.json'))}
def sh(c): subprocess.run(c,check=True)
def fr(d): return max(1,int(round(d*30)))/30.0
def voice(name):
    """voce normalizzata -16 LUFS con dissolvenze 30 ms; segnaposto muto se manca"""
    out=f'{B}/v/{name}.wav'
    if os.path.exists(out): return out,True
    src=f'{W}/vox/{name}.wav'
    if os.path.exists(src):
        d=align.dur(name)
        sh(['ffmpeg','-y','-v','error','-i',src,'-af',f'loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st={d-0.03:.3f}:d=0.03','-ar','48000','-ac','2',out]); return out,True
    return None,False
def mux(name,video,dur,items):
    """items: (file,inizio,volume)"""
    out=f'{P}/{name}.mkv'; dur=fr(dur)
    cmd=['ffmpeg','-y','-v','error','-i',video]
    for f,_,_ in items: cmd+=['-i',f]
    fc=''
    for i,(f,t0,vol) in enumerate(items): fc+=f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(t0*1000)}|{int(t0*1000)},volume={vol}[x{i}];'
    fc+=''.join(f'[x{i}]' for i in range(len(items)))+f'amix=inputs={len(items)}:normalize=0:duration=longest,apad,atrim=0:{dur:.4f}[a]' if items else f'anullsrc=r=48000:cl=stereo,atrim=0:{dur:.4f}[a]'
    cmd+=['-filter_complex',fc,'-map','0:v','-map','[a]','-t',f'{dur:.4f}','-c:v','copy','-c:a','pcm_s16le',out]
    sh(cmd); return out
def stills(name,seq):
    """seq: (png,durata) -> video senza audio, durate in fotogrammi interi"""
    segs=[]
    for k,(p,d) in enumerate(seq):
        sg=f'{P}/{name}_s{k}.mkv'; segs.append(sg)
        sh(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',p,'-frames:v',str(max(1,int(round(d*30)))),'-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','14','-pix_fmt','yuv420p','-r','30',sg])
    open(f'{P}/{name}_l.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
    out=f'{P}/{name}_v.mkv'; sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{P}/{name}_l.txt','-c','copy',out]); return out
def from_clip(name,src):
    out=f'{P}/{name}.mkv'
    if not os.path.exists(out): sh(['ffmpeg','-y','-v','error','-i',src,'-c:v','copy','-c:a','pcm_s16le','-ar','48000','-ac','2',out])
    return out
def dur_of(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
PIECES=[]   # (nome,file,bg)
def add(nome,f,bg='w'): PIECES.append((nome,f,bg))
def seg_timing(vname,segs):
    tm,D,real=align.segtimes(vname,segs); return tm,D,real
def jit(a,t=0): return (a,t)
# ----- costruzione -----
def build():
    done=lambda n: os.path.exists(f'{P}/{n}.mkv')
    # sigla
    if not done('S0'): sh(['ffmpeg','-y','-v','error','-i',W+'/sigla.mp4','-c:v','copy','-c:a','pcm_s16le','-ar','48000','-ac','2',f'{P}/S0.mkv'])
    add('S0',f'{P}/S0.mkv','k')
    # copertina con benvenuto
    vf,real=voice('BENVENUTO'); D=(align.dur('BENVENUTO') or 4.0)
    d=LEAD+D+1.0; v=stills('CV',[(B+'/cover.png',d)]); items=[(SND+'trans.wav',0,0.5)]+([(vf,LEAD,1.0)] if vf else []); add('CV',mux('CV',v,d,items))
    # intro docente
    add('D0',from_clip('D0',B+'/doc/INTRO.mp4'))
    # argomenti
    segs=[s.strip() for s in re.split(r'(?<=[.?!:])\s+',VT['ARGOMENTI']) if s.strip()]
    segs=["Ecco gli argomenti di oggi.","Primo: che cos'è la stratificazione sociale.","Secondo: le teorie sulla stratificazione.","Terzo: la stratificazione in epoca contemporanea.","Quarto: la povertà."]
    tm,D,_=seg_timing('ARGOMENTI',segs); vf,_=voice('ARGOMENTI'); tot=LEAD+D+1.0
    seq=[]; 
    for i in range(5):
        a=LEAD+(tm[i][0] if i>0 else 0); b=LEAD+tm[i+1][0] if i<4 else tot
        if i==0: a=0
        seq.append((f'{B}/arg_{i-1}.png',b-a))
    v=stills('AR',seq); add('AR',mux('AR',v,sum(x[1] for x in seq),[(SND+'trans.wav',0,0.5)]+([(vf,LEAD,1.0)] if vf else [])))
    for i in range(1,5):
        # titolo
        add(f'T{i}',mux(f'T{i}',B+f'/sch/T{i}.mp4',3.2,[(SND+'titolo.wav',0,0.8)]),'b')
        add(f'D{i}',from_clip(f'D{i}',B+f'/doc/T{i}.mp4'))
        # approfondimento
        sp=mk_anim.spec(f'A{i}'); sp['segs']=[[a+LEAD,b+LEAD,s] for a,b,s in sp['segs']]; sp['dur']=sp['dur']+LEAD
        clip=B+f'/A{i}_anim.mp4'
        if not os.path.exists(clip) or sp['real']!=os.path.exists(clip): pass
        if sp['real']:
            if not os.path.exists(clip): anim.render(sp,clip)
            src=clip
        else:
            src=B+f'/A{i}_anim_ph.mp4'
            if not os.path.exists(src): anim.render(sp,src,fps=12)
        vf,_=voice(f'A{i}_APPROF'); add(f'A{i}',mux(f'A{i}',src,sp['dur'],[(SND+'trans.wav',0,0.5)]+([(vf,LEAD,1.0)] if vf else [])))
        # mappa
        add(f'M{i}',build_map(i))
        # pillola
        add(f'R{i}',build_pill(i),'b')
        add(f'Q{i}',mux(f'Q{i}',B+f'/sch/Q{i}.mp4',4.9,[(SND+'quiz.wav',0.5,0.9)]),'b')
    # glossario
    sp=mk_anim.spec_GL(); sp['segs']=[[a+LEAD,b+LEAD,s] for a,b,s in sp['segs']]; sp['dur']+=LEAD
    src=B+('/GL_anim.mp4' if sp['real'] else '/GL_anim_ph.mp4')
    if not os.path.exists(src): anim.render(sp,src,fps=24 if sp['real'] else 8)
    vf,_=voice('GLOSSARIO'); add('GL',mux('GL',src,sp['dur'],[(SND+'trans.wav',0,0.5)]+([(vf,LEAD,1.0)] if vf else [])))
    add('RF',build_final(),'b')
    add('MF',build_map(5))
    add('VER',mux('VER',B+'/sch/VER.mp4',4.9,[(SND+'quiz.wav',0.5,0.9)]),'b')
    add('SF',from_clip('SF',SND+'../sigle/Sigla_finale_5s_con_avviso_diritti.mp4'),'k')
    add('CI',mux('CI',B+'/sch/CI.mp4',3.6,[(SND+'finale.wav',0,0.8)]),'b')
    sp=mk_anim.spec_CP(); sp['segs']=[[a+LEAD,b+LEAD,s] for a,b,s in sp['segs']]; sp['dur']+=LEAD+1.0
    src=B+('/CP_anim.mp4' if sp['real'] else '/CP_anim_ph.mp4')
    if not os.path.exists(src): anim.render(sp,src,fps=12)
    vf,_=voice('COMPITI'); add('CP',mux('CP',src,sp['dur'],[(SND+'trans.wav',0,0.5)]+([(vf,LEAD,1.0)] if vf else [])))
MAPSEG={
1:[("Che cos'è la stratificazione sociale e come si manifesta?",0),("La stratificazione sociale",1),("è la divisione della società in diversi livelli, con differenti possibilità di accesso alle risorse.",2),("Nella storia si è fondata su tre forme.",2),("La schiavitù,",3),("cioè la condizione delle persone private della propria libertà.",4),("Le caste,",5),("cioè la suddivisione della società indiana legittimata dalla religione.",6),("Le classi e i ceti,",7),("cioè categorie basate su differenze economiche, di status e di prestigio.",8)],
2:[("Quali sono le principali teorie sulla stratificazione sociale?",0),("Karl Marx",1),("sostiene che le divisioni sociali dipendono da differenze di tipo economico,",2),("le quali sono generate dalla proprietà dei mezzi di produzione, che determina la classe sociale di appartenenza.",3),("Max Weber",4),("afferma che lo status e il potere determinano le differenze sociali accanto alla componente economica.",5),("Infatti lo status, cioè il livello di prestigio sociale, genera la suddivisione in ceti.",6),("Il potere, cioè il grado di influenza politica, dà origine ai partiti.",7),("Il funzionalismo",8),("sostiene che la stratificazione ha lo scopo di collocare adeguatamente le persone nella struttura sociale,",9),("anche se i critici sostengono che l'esistenza di posizioni sociali più rilevanti dipende proprio dalla stratificazione.",10)],
3:[("Quali sono le caratteristiche della stratificazione in epoca contemporanea?",0),("La stratificazione in epoca contemporanea",1),("è caratterizzata da sviluppo delle classi medie,",2),("omogeneizzazione degli stili di vita",3),("e mobilità sociale.",4),("Le classi medie sono fasce di popolazione in una posizione intermedia tra la borghesia e il proletariato.",5),("La mobilità sociale è la possibilità di passare da una classe sociale all'altra.",6)],
4:[("Che cos'è la povertà?",0),("La povertà",1),("può essere assoluta,",2),("relativa",3),("o fluttuante.",4),("Assoluta, quando è caratterizzata dalla difficoltà di ottenere i beni e i servizi necessari per sopravvivere.",5),("Relativa, quando riguarda chi vive in condizioni dignitose, ma sotto il livello medio.",6),("Fluttuante, quando si verificano condizioni di disagio economico temporaneo.",7)],
5:[("Mappa finale della lezione.",0),("La stratificazione sociale è la divisione della società in diversi livelli.",1),("Nella storia si è fondata su schiavitù, caste, classi e ceti.",2),("Le principali teorie sono quelle di Karl Marx, di Max Weber e del funzionalismo.",3),("In epoca contemporanea è caratterizzata da sviluppo delle classi medie, omogeneizzazione degli stili di vita e mobilità sociale.",4),("Infine la povertà può essere assoluta, relativa o fluttuante.",5)]}
def build_map(i):
    name=f'M{i}' if i<5 else 'MF'; vname=name if i<5 else 'MAPPA_FINALE'
    segs=[s for s,_ in MAPSEG[i]]; txt=' '.join(segs); ref=VT[vname]
    assert re.sub(r'\s+',' ',txt)==re.sub(r'\s+',' ',ref),(name,txt[:80])
    tm,D,_=seg_timing(vname,segs); vf,_=voice(vname)
    nst=max(s for _,s in MAPSEG[i])+1
    mdir=f'{B}/map{i}'; steps=[f'{mdir}/s{k}.png' for k in range(nst+1)]
    seq=[];t0=0
    # lead: primo passo (titolo) per LEAD
    for k,(a,b) in enumerate(tm):
        st=MAPSEG[i][k][1]; start=LEAD+a if k>0 else 0; end=LEAD+b if k<len(tm)-1 else LEAD+D+0.3
        if seq and seq[-1][2]==st: seq[-1][1]+=end-start
        else: seq.append([steps[st],end-start,st])
    seq.append([steps[nst],4.0,nst])
    seq=[(p,d) for p,d,_ in seq]; tot=sum(d for _,d in seq)
    v=stills(name,seq); return mux(name,v,tot,[(SND+'trans.wav',0,0.5)]+([(vf,LEAD,1.0)] if vf else []))
def build_pill(i):
    ss=[s.strip() for s in re.split(r'(?<=[.?!])\s+',VT[f'P{i}']) if s.strip()]
    tm,D,_=seg_timing(f'P{i}',ss); vf,_=voice(f'P{i}'); L=1.5
    caps=[[round(L+a,2),round(L+b,2),s] for (a,b),s in zip(tm,ss)]; dur=fr(L+D+1.0)
    A=["Che cos'è la stratificazione sociale","Le teorie sulla stratificazione","La stratificazione in epoca contemporanea","La povertà"]
    sp={'type':'repaso','kicker':'Pillola di scienze umane','big':'RIPASSO','topic':A[i-1],'tfs':(84 if len(A[i-1])<=30 else max(52,int(84*30/len(A[i-1])))),'caps':caps,'dur':dur}
    clip=f'{B}/sch/R{i}.mp4'+('' if vf else '_ph.mp4')
    clip=f'{B}/sch/R{i}'+('.mp4' if vf else '_ph.mp4')
    render_many([(sp,clip,15)])
    return mux(f'R{i}',clip,dur,[(SND+'repaso.wav',0,0.5)]+([(vf,L,1.0)] if vf else []))
def build_final():
    vf,_=voice('RIPASSO_FINALE'); D=align.dur('RIPASSO_FINALE') or len(VT['RIPASSO_FINALE'])/14
    L=1.5;dur=fr(L+D+1.0)
    A=["Che cos'è la stratificazione sociale","Le teorie sulla stratificazione","La stratificazione in epoca contemporanea","La povertà"]
    sp={'type':'final','kicker':'Scienze umane','l1':'RIEPILOGO','l2':'FINALE','items':[[x,''] for x in A],'sub':'Ripassiamo insieme ciò che abbiamo imparato.','dur':dur}
    clip=f'{B}/sch/RF'+('.mp4' if vf else '_ph.mp4'); render_many([(sp,clip,15)])
    return mux('RF',clip,dur,[(SND+'repaso.wav',0,0.5)]+([(vf,L,1.0)] if vf else []))
if __name__=='__main__':
    build()
    json.dump([(n,f,bg) for n,f,bg in PIECES],open(B+'/pieces.json','w'))
    print([ (n,round(dur_of(f),1)) for n,f,bg in PIECES])
