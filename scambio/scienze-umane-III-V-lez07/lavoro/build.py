import sys,os,json,pickle,subprocess
sys.path.insert(0,'/tmp/w/b')
from scenes import *
from prof import PAGES,cover_body,TOPICS
from slides import S
prof=pickle.load(open(f'{B}/prof_res.pkl','rb'))
MAPAT={1:1,4:2,5:3,6:4,7:5}      # argomento -> mappa (la mappa dei tre monoteismi chiude l'islam)
MAPTR={1:[("la posizione dei credenti","coloro che possiedono"),("la posizione degli atei","coloro che negano"),("la posizione degli agnostici","coloro che si astengono")],
 2:[("L'ebraismo è","la religione del popolo","il suo testo fondamentale"),("Il cristianesimo è","la religione dei seguaci","i suoi testi fondamentali"),("L'islam è","la religione fondata da","il suo testo fondamentale è il Corano")],
 3:[("L'induismo è","l'insieme delle credenze"),("Il buddismo è","l'insieme delle dottrine")],
 4:[("Il taoismo è","la religione fondata in Cina da Lao-Tzu"),("Il confucianesimo è","la religione fondata in Cina da Confucio"),("Lo shintoismo è","la religione nazionale")],
 5:[("la credenza in esseri",),("la pratica di sacrifici",),("le figure di mediatori",)]}
CEN={1:"Gli atteggiamenti nei confronti della fede comprendono",2:"Le religioni monoteistiche sono",3:"Sono l'induismo",4:"Sono il taoismo",5:"tre elementi"}
LEAD=0.9
def seq_times(n,phrases):
    """tempi sequenziali (ogni frase cercata dopo la precedente)"""
    text=VT[n].split(); T=[norm(w) for w in text]; out=[];start=0
    D=vdur(n); W=vwords(n)
    if W:
        A=[norm(w) for t,w in W]; sm=difflib.SequenceMatcher(None,T,A,autojunk=False); mp={}
        for a,b,sz in sm.get_matching_blocks():
            for k in range(sz): mp[a+k]=W[b+k][0]
    else: mp={i:D*i/len(text)*0.96 for i in range(len(text))}
    def at(i):
        j=i
        while j<len(T) and j not in mp: j+=1
        return mp.get(j,D)
    for ph in phrases:
        aw=[norm(w) for w in ph.split()];pos=None
        for i in range(start,len(T)-len(aw)+1):
            if T[i:i+len(aw)]==aw: pos=i;break
        if pos is None: raise Exception(f'ancora non trovata {n}: {ph}')
        out.append(max(0,at(pos)-0.06)); start=pos+1
    return out
scenes=[]; TL=[]; JOBS_R=[]
def add(sc,label):
    scenes.append(sc); TL.append((label,sc['dur']))
def lines_scene(name,vn,eyebrow,head,lines,lead,tail,jing=None,fs=44):
    """scheda blu con righe che si accendono con la voce"""
    ph=[' '.join(l.split()[:4]) for l in lines]
    ts=seq_times(vn,ph)
    dur=lead+vdur(vn)+tail
    ov=[]
    for i in range(len(lines)):
        body=f'<div class=eyebrow style="top:140px;left:120px">{H.escape(eyebrow)}</div><div class=big style="top:185px;font-size:64px">{H.escape(head)}</div>'
        y=345
        for j,l in enumerate(lines):
            cls='dl on' if j==i else ('dl' if j<i else 'dl dim')
            body+=f'<div class="{cls}" style="top:{y}px;font-size:{fs}px">{H.escape(l)}</div>'
            y+=int(fs*1.35*(1+(len(l)*fs*0.5>1620 and 1 or 0)))+(2*14+22)
        nm=f'{name}_s{i}';JOBS_R.append(mk(nm,body)); ov.append(nm)
    return ts,dur,ov
def finalize_lines(name,vn,ts,dur,ov,lead,jing,trans=True):
    ovs=[]
    for i,nm in enumerate(ov):
        t0=lead+ts[i] if i else min(0.4,lead); t1=(lead+ts[i+1]+0.25) if i+1<len(ov) else dur
        ovs.append((f'{B}/png/{nm}.png',t0,t1))
    aud=[voice_audio(vn,lead)]+([TR] if trans else [])+([jingle(jing,0.3)] if jing else [])
    return scene(name,dur,'blue',ovs,aud)
def sentences_of(vn,skip): return sentences(vn,skip)
def make_all():
    global scenes,TL
    # SIGLA
    run(['ffmpeg','-v','error','-y','-i',f'{B}/sigla.mp4','-vf','scale=1920:1080,fps=30,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','19','-r','30',f'{B}/seg/SIGLA.mp4'])
    run(['ffmpeg','-v','error','-y','-i',f'{B}/sigla.mp4','-vn','-ar','48000','-ac','2','-af','apad=whole_dur=15,atrim=0:15',f'{B}/seg/SIGLA.wav'])
    add(dict(name='SIGLA',mp4=f'{B}/seg/SIGLA.mp4',wav=f'{B}/seg/SIGLA.wav',dur=15.0),'SIGLA')
    # COPERTINA (benvenuto, senza riquadro del prof)
    d=LEAD+vdur('BENVENUTO')+1.0
    add(scene('COVER',d,f'{B}/png/COVER.png',[],[voice_audio('BENVENUTO',LEAD),TR]),'COPERTINA')
    add(dict(name='P0',mp4=prof[0]['mp4'],wav=prof[0]['wav'],dur=prof[0]['dur']),'INTRO_PROF')
    # ARGOMENTI
    items=[TOPICS_T[k] for k in range(1,8)]
    ph=["Primo","Secondo","Terzo","Quarto","Quinto","Sesto","Settimo"]
    ts=seq_times('ARGOMENTI',ph); dur=LEAD+vdur('ARGOMENTI')+1.0; ov=[]
    for i in range(7):
        body='<div class=eyebrow style="top:140px">Di cosa parliamo</div><div class=big style="top:185px;font-size:64px">Gli argomenti della lezione</div>'
        y=340
        for j,t in enumerate(items):
            cls='dl on' if j==i else ('dl' if j<i else 'dl dim')
            body+=f'<div class="{cls}" style="top:{y}px;font-size:46px"><b style="color:#FFE600">{j+1}</b> &nbsp; {H.escape(t)}</div>';y+=100
        JOBS_R.append(mk(f'ARG_s{i}',body))
    ov=[(f'{B}/png/ARG_s{i}.png',(LEAD+ts[i]) if i else 0.5,(LEAD+ts[i+1]+0.25) if i<6 else dur) for i in range(7)]
    add(scene('ARG',dur,'blue',ov,[voice_audio('ARGOMENTI',LEAD),TR]),'ARGOMENTI')
    for k in range(1,8):
        nm=f'TIT{k}'; JOBS_R.append(mk(nm,f'<div class=eyebrow style="top:380px">Argomento {k}</div><div class=big style="top:430px;font-size:92px">{H.escape(TOPICS_T[k])}</div>'))
        add(scene(nm,4.2,'blue',[(f'{B}/png/{nm}.png',0.4,4.2)],[TR,jingle('titolo',1.0)]),f'T{k}')
        add(dict(name=f'P{k}',mp4=prof[k]['mp4'],wav=prof[k]['wav'],dur=prof[k]['dur']),f'PROF{k}')
        # approfondimento
        vn=f'A{k}_APPROF'; sents=sentences(vn,1)
        ts=seq_times(vn,[' '.join(s.split()[:4]) for s in sents]); dur=LEAD+vdur(vn)+1.0; ov=[]
        for i,s in enumerate(sents):
            nm=f'AP{k}_{i}'; JOBS_R.append(mk(nm,f'<div class=eyebrow style="top:150px">Lo sapevi?</div><div style="position:absolute;left:0;right:0;top:230px"><div class=dcard style="position:relative;left:120px;right:auto;width:1680px">{H.escape(s)}</div></div>'))
            ov.append((f'{B}/png/{nm}.png',(LEAD+ts[i]) if i else 0.5,(LEAD+ts[i+1]+0.25) if i+1<len(sents) else dur))
        add(scene(f'AP{k}',dur,'blue',ov,[voice_audio(vn,LEAD),TR]),f'APPROF{k}')
        # mappa
        if k in MAPAT:
            n=MAPAT[k]; m=MAPS[n]; vn=f'M{n}_MAPPA'; tr=MAPTR[n]
            phr=[CEN[n]]
            for t in tr: phr+=list(t)
            ts=seq_times(vn,phr); dur=LEAD+vdur(vn)+1.0
            steps=[(0.5,{'c'},None),(LEAD+ts[0],{'c','c1'},'c')]
            rev={'c','c1'};idx=1
            for i,t in enumerate(tr):
                for lv,ph_ in enumerate(t):
                    rev=rev|{f'b{i}{lv+1}'}
                    idl=f'b{i}{lv+1}'
                    steps.append((LEAD+ts[idx],set(rev),idl)); idx+=1
            tend=steps[-1][0]
            steps.append((LEAD+vdur(vn)+0.3,set(rev),None))
            dur=max(dur,steps[-1][0]+4.0)
            ov=[]
            for j,(t,r,h) in enumerate(steps):
                nm=f'MAP{n}_{j}'; write(nm,map_html(n,r,h),CSSM); JOBS_R.append(dict(html=f'{B}/html/{nm}.html',out=f'{B}/png/{nm}.png'))
                ov.append((f'{B}/png/{nm}.png',t,(steps[j+1][0]+0.25) if j+1<len(steps) else dur))
            add(scene(f'MAP{n}',dur,f'{B}/png/WHITE.png',ov,[voice_audio(vn,LEAD),TR]),f'MAPPA{n}')
        # pillola
        vn=f'P{k}_PILLOLA'; lines=sentences(vn,1)
        ts,dur,ovn=lines_scene(f'PIL{k}',vn,'Ripasso',TOPICS_T[k],lines,3.4,1.2,fs=40)
        add(finalize_lines(f'PIL{k}',vn,ts,dur,ovn,3.4,'repaso',trans=False),f'RIPASSO{k}')
        # quiz
        nm=f'QZ{k}'; JOBS_R.append(mk(nm,f'<div class=eyebrow style="top:330px">Quiz · 5 domande</div><div class=big style="top:380px;font-size:88px">{H.escape(TOPICS_T[k])}</div><div class=big style="top:640px;font-size:44px;font-weight:600;font-family:Figtree">Per continuare serve almeno l\'80% di risposte giuste</div>'))
        add(scene(nm,5.5,'blue',[(f'{B}/png/{nm}.png',0.4,5.5)],[(f'{SND}/trans.wav',0,0.8,0.5,0.15),jingle('quiz',0.5,1.0)]),f'Q{k}')
    # GLOSSARIO
    vn='GLOSSARIO'; items=[s for s in sentences(vn,1)]
    ts=seq_times(vn,[' '.join(s.split()[:2]) for s in items]); dur=LEAD+vdur(vn)+1.0; ov=[]
    for p in range(2):
        for i in range(5):
            idx=p*5+i
            body=chrome(3+len(S)+p)+'<div class=lab>GLOSSARIO</div>'+'<div class=title style="top:196px;font-size:68px">Le parole della lezione</div><div class=bar style="top:285px"></div>'
            y=330
            for j in range(5):
                if j>i: break
                term,_,de=items[p*5+j].partition(':'); on=' on' if j==i else ''
                body+=f'<div class="card{on}" style="top:{y}px;left:80px;width:1760px;opacity:1;font-size:36px;line-height:1.35;padding:10px 40px"><span class=dot></span><b>{H.escape(term)}:</b> {H.escape(de.strip())}</div>'; y+=112
            nm=f'GL{idx}';write(nm,body);JOBS_R.append(dict(html=f'{B}/html/{nm}.html',out=f'{B}/png/{nm}.png'))
            t0=LEAD+ts[idx] if idx else 0.5; t1=(LEAD+ts[idx+1]+0.25) if idx<9 else dur
            ov.append((f'{B}/png/{nm}.png',t0,t1))
    add(scene('GLOSS',dur,f'{B}/png/WHITE.png',ov,[voice_audio(vn,LEAD),TR]),'GLOSSARIO')
    # RIPASSO FINALE
    vn='RIPASSO_FINALE'; lines=sentences(vn,1)
    ts,dur,ovn=lines_scene('RIF',vn,'Ripasso finale','Argomento per argomento',lines,LEAD,1.2,fs=36)
    add(finalize_lines('RIF',vn,ts,dur,ovn,LEAD,None),'RIPASSO_FINALE')
    # VERIFICA
    JOBS_R.append(mk('VER',f'<div class=eyebrow style="top:340px">Verifica finale</div><div class=big style="top:390px;font-size:88px">Verifica di sbarramento</div><div class=big style="top:620px;font-size:44px;font-weight:600;font-family:Figtree">10 domande · per continuare serve almeno l\'80% di risposte giuste</div>'))
    add(scene('VER',6.5,'blue',[(f'{B}/png/VER.png',0.4,6.5)],[(f'{SND}/trans.wav',0,0.8,0.5,0.15),jingle('quiz',0.5,1.0)]),'VERIFICA')
    # SIGLA FINALE
    fin='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
    run(['ffmpeg','-v','error','-y','-i',fin,'-vf','scale=1920:1080,fps=30,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','19','-r','30',f'{B}/seg/FIN.mp4'])
    run(['ffmpeg','-v','error','-y','-i',fin,'-vn','-ar','48000','-ac','2','-af','apad=whole_dur=5,atrim=0:5',f'{B}/seg/FIN.wav'])
    add(dict(name='FIN',mp4=f'{B}/seg/FIN.mp4',wav=f'{B}/seg/FIN.wav',dur=5.0),'SIGLA_FINALE')
    # INTRO COMPITI
    JOBS_R.append(mk('CIN','<div class=big style="top:420px;font-size:110px;text-align:center;left:0;right:0">Compiti</div>'))
    add(scene('CIN',3.5,'blue',[(f'{B}/png/CIN.png',0.3,3.5)],[TR,jingle('titolo',0.4)]),'INTRO_COMPITI')
    # COMPITI
    vn='COMPITI'; ss=sentences(vn,1)  # [Uno..., Due..., Tre..., Quattro..., finale]
    ts=seq_times(vn,['Uno','Due','Tre','Quattro','Svolgi i compiti']); dur=LEAD+vdur(vn)+2.5; ov=[]
    comp=[ss[0].partition(': ')[2],ss[1].partition(': ')[2],ss[2].partition(': ')[2],ss[3].partition(': ')[2]]
    # ss[i] = "Uno: Spiega ..." (frase intera, mantiene i punti interni)
    full=re.split(r'\s(?=(?:Uno|Due|Tre|Quattro): )',VT[vn].split('Compiti. ',1)[1])
    full[-1],fin_line=full[-1].split(' Svolgi ',1); fin_line='Svolgi '+fin_line
    comp=[f.partition(': ')[2] for f in full]
    for i in range(5):
        if i<4: body=f'<div class=lab style="top:160px">Compito {i+1} di 4</div>'; txt=comp[i]
        else: body='<div class=lab style="top:160px">Per finire</div>'; txt=fin_line
        h=chrome(5+len(S))+body+f'<div class=card on style="top:260px;left:80px;width:1760px;opacity:1;font-size:46px;line-height:1.45;padding:34px 60px"><span class=dot></span>{H.escape(txt)}</div>'
        h=h.replace('<div class=card on','<div class="card on"')
        nm=f'CMP{i}';write(nm,h);JOBS_R.append(dict(html=f'{B}/html/{nm}.html',out=f'{B}/png/{nm}.png'))
        ov.append((f'{B}/png/{nm}.png',(LEAD+ts[i]) if i else 0.4,(LEAD+ts[i+1]+0.25) if i<4 else dur))
    sc=scene('CMP',dur,f'{B}/png/WHITE.png',ov,[voice_audio(vn,LEAD),TR],fadeout=0.35)
    sc['t_fin']=LEAD+ts[4]
    add(sc,'COMPITI')
def assemble(out):
    lst=f'{B}/seg/concat_v.txt'; open(lst,'w').write(''.join(f"file '{s['mp4']}'\n" for s in scenes))
    lw=f'{B}/seg/concat_a.txt'; open(lw,'w').write(''.join(f"file '{s['wav']}'\n" for s in scenes))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lw,'-c','copy',f'{B}/mix_raw.wav'])
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{B}/mix_raw.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    m=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    ln=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.85:level=false"
    run(['ffmpeg','-v','error','-y','-i',f'{B}/mix_raw.wav','-af',ln,'-ar','48000',f'{B}/final_audio.wav'])
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',f'{B}/final_audio.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out])
if __name__=='__main__':
    from PIL import Image
    import scenes as SC
    Image.new('RGB',(1920,1080),'white').save(f'{B}/png/WHITE.png')
    SC.DRY=True; make_all()
    render(JOBS_R)
    SC.DRY=False; scenes.clear(); TL.clear(); JOBS_R.clear()
    make_all()
    t=0;tl=[]
    for (lb,d) in TL: tl.append([lb,round(t,3),round(d,3)]); t+=d
    json.dump(tl,open(f'{B}/timeline_raw.json','w')); print('totale',t/60,'min')
    assemble(f'{B}/final.mp4')
