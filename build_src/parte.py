import json, os, subprocess, sys, random, openpyxl, shutil
import render, prod, lez, contenuti as C, maps
from prod import scena, vox, anchors, V, OUT, SND, KIT
IMGD=lez.W+'/imgacq'   # acquerelli dalla master: IMGD/NOME.png
def img(n):
    p=f'{IMGD}/{n}.png'; return p if os.path.exists(p) else None
class Seq:
    def __init__(s): s.items=[]; s.page=1; s.pagine=[]
    def add(s,it,kind,pages=None): 
        it['kind']=kind; s.items.append(it); return it
def pg(seq,n=1):
    p=seq.page; seq.page+=n; return p
def mk_title(seq,tag,titolo,sub=None,kicker=''):
    r=scena(tag,'dark.html',{'kind':'title','kicker':kicker,'title':titolo,'sub':sub,'pagina':pg(seq)},4.6,suoni=[('titolo',0.3,0)],bed=True,bg='#0B1530')
    seq.add(r,'titolo'); seq.pagine.append(dict(n=seq.page-1,html='dark.html',data={'kind':'title','kicker':kicker,'title':titolo,'sub':sub,'pagina':seq.page-1},t=3.5,testo=f'{kicker} {titolo}')); return r
def mk_ret(seq,tag,txt='Ora torniamo dalla professoressa'):
    d={'kind':'title','kicker':'','title':txt,'size':96,'pagina':pg(seq)}
    r=scena(tag,'dark.html',d,3.4,suoni=[('trans',0.2,-2)],bed=True,bg='#0B1530')
    seq.add(r,'ritorno'); seq.pagine.append(dict(n=d['pagina'],html='dark.html',data=d,t=2.4,testo=txt)); return r
def mk_ins(seq,tag,voce,pfx=None):
    kick,titolo,imgn,chips=C.INS[voce]; OFF=2.4
    p,d,real=vox(voce); an=anchors(voce,[c[0] for c in chips])
    data={'kicker':kick+' · LA VOCE NARRANTE','title':titolo,'image':img(imgn),'chips':[{'t':round(OFF+a,2),'html':c[1]} for a,c in zip(an,chips)],'dur':OFF+d+2.2,'pagina':pg(seq)}
    r=scena(tag,'inserto.html',data,OFF+d+2.2,voci=[(voce,OFF)],suoni=[('trans',0.1,-3)],bg='#ffffff'); seq.add(r,'inserto')
    seq.pagine.append(dict(n=data['pagina'],html='inserto.html',data=data,t=OFF+d,testo=titolo+' '+' '.join(c[1] for c in chips))); return r
def mk_map(seq,tag,M,pnum=None):
    voce=M['voce']; OFF=2.2; p,d,real=vox(voce)
    an=anchors(voce,[n['ph'] for n in M['nodes']]); nodes=[]
    for i,n in enumerate(M['nodes']):
        n=dict(n); t=OFF+an[i]; te=OFF+(an[i+1] if i+1<len(an) else d)
        n['t']=round(t,2); n['t_end']=round(te,2); nodes.append(n)
    dur=OFF+d+4.5
    data={'kicker':M['kicker'],'title':M['titolo'],'nodes':nodes,'dur':dur,'pagina':pg(seq)}
    r=scena(tag,'mappa.html',data,dur,voci=[(voce,OFF)],suoni=[('trans',0.1,-3)],bg='#ffffff'); seq.add(r,'mappa')
    seq.pagine.append(dict(n=data['pagina'],html='mappa.html',data=data,t=dur-0.6,testo=M['titolo']+' '+' '.join((n.get('text') or ' '.join(x[1] for x in n.get('rows',[]))) for n in nodes))); r['mappa_png']=f'{OUT}/{tag}.png'; render.snapshot('mappa.html',data,dur-0.6,r['mappa_png'])
    return r
def mk_pill(seq,tag,voce,titolo):
    OFF=3.5; p,d,real=vox(voce); ls=C.PILL[voce]; an=anchors(voce,[a for a,_ in ls])
    lines=[{'t':round(OFF+a,2),'html':h,'n':str(i+1)} for i,(a,(_,h)) in enumerate(zip(an,ls))]
    data={'kind':'lines','kicker':'RIPASSA IN POCHE','title':titolo,'lines':lines,'pagina':pg(seq),'fs':36}
    dur=OFF+d+2.4
    r=scena(tag,'dark.html',data,dur,voci=[(voce,OFF)],suoni=[('repaso',0.3,0)],bed=True,bg='#0B1530'); seq.add(r,'pillola')
    seq.pagine.append(dict(n=data['pagina'],html='dark.html',data=data,t=dur-1.0,testo=titolo+' '+' '.join(l['html'] for l in lines))); return r
def mk_quiz(seq,tag,k,qs=None,verifica=False,titolo='QUIZ'):
    OFF=6.6 if not verifica else 7.0; PER=10.5 if not verifica else 12.0
    qd=[]
    for i,(q,opts,ok) in enumerate(qs):
        t0=OFF+i*PER; qd.append({'q':q,'opts':opts,'ok':ok,'t0':t0,'t_rev':t0+PER-3.2,'t_end':t0+PER})
    dur=OFF+len(qs)*PER+0.6
    if verifica: intro='Verifica di sbarramento'; sub='12 domande · per continuare serve almeno l\'80%'
    else: intro='Quiz'; sub='5 domande · per continuare serve almeno l\'80%'
    data={'kind':'quiz','kicker':'METTITI ALLA PROVA' if not verifica else 'VERIFICA DI SBARRAMENTO','qs':qd,'intro':intro,'intro_sub':sub,'pagina':pg(seq)}
    voce='Z_VERIFICA' if verifica else 'Q_INTRO'
    r=scena(tag,'dark.html',data,dur,voci=[(voce,1.2)],suoni=[('quiz',0.5,0)],bed=True,bg='#0B1530'); seq.add(r,'quiz')
    seq.pagine.append(dict(n=data['pagina'],html='dark.html',data=data,t=OFF+PER-1.0,testo=intro+' '+' '.join(q['q']+' '+' | '.join(q['opts']) for q in qd))); return r
def verifica_qs():
    wb=openpyxl.load_workbook(lez.W+'/mat/Lezione 16/Lezione 16 - Lavorazione.xlsx'); ws=wb.active; out=[]
    rng=random.Random(16)
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if not r[0]: continue
        opts=[x for x in r[1:] if x]; ok=opts[0]; rng.shuffle(opts); out.append((r[0],opts,opts.index(ok)))
    return out

# ---------------- pezzi aggiuntivi ----------------
SP_SPLIT=['Poi i colletti.','Poi le maniche e i polsini.']
_t=V['B_SPIEGONE']; _i1=_t.index(SP_SPLIT[0]); _i2=_t.index(SP_SPLIT[1])
V['B_SP1']=_t[:_i1].strip(); V['B_SP2']=_t[_i1:_i2].strip(); V['B_SP3']=_t[_i2:].strip()
C.INS['B_SP1']=('RIPASSO · LA PARTE PRECEDENTE','Le allacciature','IMG_ALLACCIATURA',[
 ('Cominciamo dalla standardizzazione','<b>Standardizzazione</b>: procedure costanti, meno tempi e meno costi'),
 ('Le allacciature servono','<b>Allacciature</b>: asole e bottoni sul centro davanti'),
 ('In camiceria le asole','<b>Asole verticali</b> in camiceria, <b>orizzontali</b> nel capospalla')])
C.INS['B_SP2']=('RIPASSO · LA PARTE PRECEDENTE','I colletti','IMG_COLLETTO',[
 ('Il colletto è fatto','<b>Colletto</b>: sopracolletto, sottocolletto, solino e vela'),
 ('Il termoadesivo','<b>Termoadesivo</b>: dà sostegno al colletto'),
 ("L'attaccatura può essere",'<b>Attaccatura</b>: in due tempi, insaccata o con striscia sbieca')])
C.INS['B_SP3']=('RIPASSO · LA PARTE PRECEDENTE','Le maniche e i polsini','IMG_MANICA',[
 ('Nella camiceria la manica','<b>Camiceria</b>: manica in un solo pezzo, cupola bassa'),
 ('Nel capospalla è in due parti','<b>Capospalla</b>: sopramanica e sottomanica'),
 ('Il polsino semplice','<b>Polsino</b> semplice o doppio, il doppio per i gemelli')])
def slice_sp():
    """taglia B_SPIEGONE reale in 3 voci, nel silenzio prima delle frasi 'Poi ...'"""
    p=f'{prod.VOXD}/B_SPIEGONE.wav'
    if not os.path.exists(p) or os.path.exists(f'{prod.VOXD}/B_SP3.wav'): return
    import vtt, numpy as np
    exp,T,_=vtt.voice_times('B_SPIEGONE'); cuts=[0]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    fr=160; env=np.array([np.sqrt(np.mean(x[i:i+fr]**2)+1e-12) for i in range(0,len(x)-fr,fr)]); thr=env.max()*0.02
    cuts+= [46.39,80.29]   # silenzi misurati sull'energia, subito prima di «Poi i colletti» e «Poi le maniche»
    cuts.append(prod.dur_of(p))
    for k in range(3):
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ss',f'{cuts[k]:.3f}','-to',f'{cuts[k+1]:.3f}',f'{prod.VOXD}/B_SP{k+1}.wav'],check=True)
def conv(src,name,fade=0.3):
    out=f'{OUT}/{name}.mkv'
    if not os.path.exists(out):
        d=prod.dur_of(src)
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f'scale=1920:1080,fps=30,fade=t=in:st=0:d={fade}:color=black,fade=t=out:st={d-fade:.3f}:d={fade}:color=black,format=yuv420p','-af','aresample=48000,aformat=channel_layouts=stereo','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le','-r','30',out],check=True)
    return {'file':out,'dur':prod.dur_of(out),'nome':name}
def mk_sigla(seq,tag,fn,nome):
    r=conv(f'{KIT}/sigle/{fn}',tag); seq.add(r,nome); return r
def mk_cop(seq,tag):
    OFF=2.0; p,d,real=vox('A0_BENVENUTO'); items=[a for a,_ in C.ARGS]
    ph=['le allacciature','i colletti','le maniche e i polsini','gli spacchi e le tasche','i cicli di confezione della camicia']
    an=anchors('A0_BENVENUTO',ph); dur=OFF+d+2.0
    data={'kicker':'LABORATORI TECNOLOGICI ED ESERCITAZIONI','title':'Lavorazione','sub':C.SUB,'image':img('IMG_COPERTINA'),'items':[{'t':round(OFF+a,2),'html':h} for a,h in zip(an,['Le allacciature','I colletti','Le maniche e i polsini','Gli spacchi e le tasche','I cicli di confezione'])],'t_fine':dur}
    r=scena(tag,'copertina.html',data,dur,voci=[('A0_BENVENUTO',OFF)],suoni=[('titolo',0.3,0)],bed=True,bg='#ffffff'); seq.add(r,'copertina')
    seq.pagine.append(dict(n=0,html='copertina.html',data=data,t=dur-0.5,testo='Lavorazione',cover=True)); return r
def mk_prof(seq,name,titolo,keys,label='LA PROFESSORESSA SPIEGA'):
    cj=f'{OUT}/{name}.json'; p0=seq.page
    if os.path.exists(cj) and os.path.exists(f'{OUT}/{name}.mkv'):
        c=json.load(open(cj))
        if c['page0']!=p0: c=None
    else: c=None
    if c is None:
        r=lez.prof_piece(name,titolo,keys,p0); c={'page0':p0,'data':r['data'],'meta':r['meta'],'dur':r['dur']}; json.dump(c,open(cj,'w'))
    n=len(c['meta']['screens']); seq.page+=n
    seq.add({'file':f'{OUT}/{name}.mkv','dur':c['dur'],'nome':name},'prof')
    seq.pagine.append(dict(n=p0,html='prof.html',data=c['data'],screens=c['meta']['screens'],prof=True,piece=name)); return c
GLOSS=[l.strip() for l in V['Z_GLOSSARIO'].split('. ')[1:]]
def mk_gloss(seq,tag):
    OFF=3.0; p,d,real=vox('Z_GLOSSARIO'); txt=V['Z_GLOSSARIO'].split('Il glossario della lezione. ')[1]
    import re
    voc=[m for m in re.split(r'(?<=[a-z\.])\s+(?=[A-Z][a-zà-ù ]+(?: e [a-z]+)?:)',txt)]
    an=anchors('Z_GLOSSARIO',[' '.join(v.split()[:3]) for v in voc])
    lines=[]
    for a,v in zip(an,voc):
        t,_,df=v.partition(':'); lines.append({'t':round(OFF+a,2),'html':'<b>'+t+'</b>:'+df})
    dur=OFF+d+3.0
    data={'kind':'lines','kicker':'PAROLE DA RICORDARE','title':'Il glossario','lines':lines,'pagina':pg(seq),'fs':30}
    r=scena(tag,'dark.html',data,dur,voci=[('Z_GLOSSARIO',OFF)],suoni=[('repaso',0.3,0)],bed=True,bg='#0B1530'); seq.add(r,'glossario')
    seq.pagine.append(dict(n=data['pagina'],html='dark.html',data=data,t=dur-1.0,testo='Il glossario '+' '.join(l['html'] for l in lines))); return r
RIP=[('Le allacciature','<b>Le allacciature</b>: asole e bottoni, l\'asola più lunga di circa 3 mm; verticali in camiceria, orizzontali nel capospalla'),
 ('I colletti','<b>I colletti</b>: sopracolletto, sottocolletto, solino e vela; attaccatura in due tempi, insaccata o con striscia sbieca'),
 ('Le maniche e i polsini','<b>Le maniche e i polsini</b>: un pezzo in camiceria, due parti nel capospalla; polsino semplice o doppio'),
 ('Gli spacchi e le tasche','<b>Gli spacchi e le tasche</b>: tre tipi di spacco e tasche a toppa o a filetto'),
 ('I cicli di confezione','<b>I cicli di confezione</b>: fasi numerate, con descrizione, schizzo, attrezzature e tempo in centesimi di minuto')]
def mk_rip(seq,tag):
    OFF=3.0; p,d,real=vox('Z_RIPASSO'); an=anchors('Z_RIPASSO',[a for a,_ in RIP]); dur=OFF+d+2.4
    lines=[{'t':round(OFF+a,2),'html':h,'n':str(i+1)} for i,(a,(_,h)) in enumerate(zip(an,RIP))]
    data={'kind':'lines','kicker':'RIPASSO FINALE','title':'Argomento per argomento','lines':lines,'pagina':pg(seq),'fs':36}
    r=scena(tag,'dark.html',data,dur,voci=[('Z_RIPASSO',OFF)],suoni=[('repaso',0.3,0)],bed=True,bg='#0B1530'); seq.add(r,'ripasso')
    seq.pagine.append(dict(n=data['pagina'],html='dark.html',data=data,t=dur-1.0,testo='Ripasso finale '+' '.join(l['html'] for l in lines))); return r
def mk_gal(seq,tag,pngs):
    OFF=2.0; p,d,real=vox('Z_MAPPE'); an=anchors('Z_MAPPE',['la standardizzazione e la documentazione','i componenti tecnici','la confezionatura']); dur=OFF+d+4.0
    data={'kicker':'LE MAPPE DELLA LEZIONE','imgs':[{'src':s,'t':round(OFF+a-0.4,2)} for s,a in zip(pngs,an)],'dur':dur,'pagina':pg(seq)}
    r=scena(tag,'galleria.html',data,dur,voci=[('Z_MAPPE',OFF)],suoni=[('trans',0.1,-3)],bg='#ffffff'); seq.add(r,'galleria')
    seq.pagine.append(dict(n=data['pagina'],html='galleria.html',data=data,t=dur-0.6,testo='Le mappe della lezione')); return r
def compiti_items():
    t=V['Z_COMPITI']; import re
    parts=re.split(r'\s(?=(?:Primo|Secondo|Terzo|Quarto)\. )',t)
    return [re.sub(r'^\w+\. ','',x).strip() for x in parts[1:]]
def mk_compiti(seq,tag):
    OFF=1.2; its=compiti_items(); p,d,real=vox('Z_COMPITI'); pf,df,_=vox('Z_COMPITI_FINE')
    an=anchors('Z_COMPITI',['Primo.','Secondo.','Terzo.','Quarto.']); tf=OFF+d+0.6; dur=tf+df+2.5
    data={'items':[{'t':round(OFF+a,2),'html':h} for a,h in zip(an,its)],'t_fine':round(tf,2),'fine_txt':V['Z_COMPITI_FINE'],'pagina':pg(seq)}
    r=scena(tag,'compiti.html',data,dur,voci=[('Z_COMPITI',OFF),('Z_COMPITI_FINE',tf)],suoni=[('trans',0.1,-3)],bg='#ffffff'); seq.add(r,'compiti')
    seq.pagine.append(dict(n=data['pagina'],html='compiti.html',data=data,t=dur-1,testo='Compiti '+' '.join(its))); return r
def snap_map(tag,M):
    pass

def costruisci(parte, solo_prep=False):
    seq=Seq(); tl=[]; T=lambda n,r: None
    def mark(name,it): tl.append([name,None,it]) 
    ARG={1:'Le allacciature',2:'I colletti',3:'Le maniche e i polsini',4:'Gli spacchi e le tasche',5:'I cicli di confezione'}
    KY=lambda k: C.KEYS.get(k,[])
    def tit(k):
        r=mk_title(seq,f'T{k}',ARG[k],sub=None,kicker=f'ARGOMENTO {k}'); tl.append([f'T{k}',r]) 
    def quiz(k):
        r=mk_quiz(seq,f'Q{k}',k,C.QUIZ[k],titolo=ARG[k]); tl.append([f'Q{k}',r])
    def reg(name,r): tl.append([name,r])
    def prof(n,k,titolo=None):
        c=mk_prof(seq,n,titolo or ARG.get(k,''),KY(k)); tl.append([n,seq.items[-1]])
    def ins(n,tag=None,ret=True):
        reg(n,mk_ins(seq,n,n))
        if ret: reg(n+'_r',mk_ret(seq,n+'_r'))
    def pill(k,voce,t):
        reg(voce,mk_pill(seq,voce,voce,t))
    if parte==1:
        reg('sigla',mk_sigla(seq,'sigla','Sigla_Laboratori_moda_15s.mp4','sigla'))
        reg('copertina',mk_cop(seq,'copertina'))
        prof('INTRO',0,'Lavorazione')
        tit(1); prof('A1a',1); ins('A1_APPR'); prof('A1b',1)
        reg('A1_MAPPA',mk_map(seq,'A1_MAPPA',maps.MAP1)); pill(1,'A1_PILLOLA','Le allacciature in poche righe'); quiz(1)
        tit(2); prof('A2a',2); ins('A2_APPR1'); prof('A2b',2); ins('A2_APPR2'); prof('A2c',2); ins('A2_APPR3'); prof('A2d',2)
        pill(2,'A2_PILLOLA','I colletti in poche righe'); quiz(2)
        tit(3); prof('A3a',3); ins('A3_APPR'); prof('A3b',3); ins('A3_INS'); prof('A3c',3)
        pill(3,'A3_PILLOLA','Le maniche e i polsini in poche righe'); quiz(3)
    else:
        reg('sigla',mk_sigla(seq,'sigla','Sigla_Laboratori_moda_15s.mp4','sigla'))
        slice_sp()
        reg('SP_T',mk_title(seq,'SP_T','Ripasso della parte precedente',kicker='PRIMA DI RIPRENDERE'))
        for i in (1,2,3): ins(f'B_SP{i}',ret=False)
        tit(4); prof('A4a',4); ins('A4_APPR'); prof('A4b',4); ins('A4_INS',ret=False)
        reg('A4_MAPPA',mk_map(seq,'A4_MAPPA',maps.MAP2)); pill(4,'A4_PILLOLA','Gli spacchi e le tasche in poche righe'); quiz(4)
        tit(5); prof('A5a',5); ins('A5_APPR'); prof('A5b',5); prof('A5c',5); ins('A5_INS',ret=False)
        reg('A5_MAPPA',mk_map(seq,'A5_MAPPA',maps.MAP3)); pill(5,'A5_PILLOLA','I cicli di confezione in poche righe'); quiz(5)
        reg('GLOSS',mk_gloss(seq,'GLOSS')); reg('RIP',mk_rip(seq,'RIP'))
        pngs=[f'{OUT}/{t}.png' for t in ('A1_MAPPA_f','A4_MAPPA','A5_MAPPA')]
        # mappa 1 appartiene alla Parte 1: istantanea finale a parte
        M=maps.MAP1; voce=M['voce']; p,d,real=vox(voce); an=anchors(voce,[n['ph'] for n in M['nodes']]); nodes=[]
        for i,n in enumerate(M['nodes']):
            n=dict(n); n['t']=round(2.2+an[i],2); n['t_end']=round(2.2+(an[i+1] if i+1<len(an) else d),2); nodes.append(n)
        render.snapshot('mappa.html',{'kicker':M['kicker'],'title':M['titolo'],'nodes':nodes,'dur':2.2+d+4.5,'pagina':0},2.2+d+3.5,pngs[0])
        reg('GAL',mk_gal(seq,'GAL',pngs))
        reg('VERIFICA',mk_quiz(seq,'VERIFICA',0,verifica_qs(),verifica=True))
        reg('sigla_fin',mk_sigla(seq,'sigla_fin','Sigla_finale_5s_con_avviso_diritti.mp4','sigla_fin'))
        r=scena('COMP_T','dark.html',{'kind':'title','kicker':'','title':'Compiti','size':180,'pagina':0},3.5,suoni=[('titolo',0.2,0)],bed=True,bg='#0B1530'); seq.add(r,'titolo'); reg('COMP_T',r)
        reg('COMPITI',mk_compiti(seq,'COMPITI'))
    # concat + timeline
    t=0.0; TL=[]; lst=[]
    nm={id(b):a for a,b in tl}
    for k,r in enumerate(seq.items):
        dm=prod.dur_of(r['file']); r['dur']=dm
        TL.append([nm.get(id(r),f"{r['kind']}{k}"),round(t,3),round(dm,3)]); t+=dm
    # elenco completo in ordine di sequenza (anche pezzi non registrati)
    items=seq.items; t=0.0; start={}
    with open(f'{OUT}/concat_P{parte}.txt','w') as f:
        for it in items: f.write("file '%s'\n"%it['file'])
    json.dump(TL,open(f'{OUT}/timeline_Parte{parte}.json','w'),indent=0)
    json.dump({'pagine':seq.pagine},open(f'{OUT}/pagine_Parte{parte}.json','w'),default=str)
    tot=sum(i['dur'] for i in items); print('Parte',parte,'durata',round(tot/60,1),'min; pagine',seq.page-1)
    return seq
