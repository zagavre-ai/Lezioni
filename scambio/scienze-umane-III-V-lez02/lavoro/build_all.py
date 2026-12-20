# -*- coding: utf-8 -*-
from common import *
import ui,lez,slides,pages,pieces,vox,asr,re
from pieces import *
H=ui.H
trs=asr.Tr(); pages.build_prof_pages(trs)
LEAD=0.6
KC={}
def reg(label,lead,segs,st,d0): KC[label]=(lead,list(segs),list(st),d0); json.dump(KC,open(OUT+'/kore_cues.json','w'),ensure_ascii=False)
def vfile(name):
    return vox.norm_voice(name,OUT+'/vn_%s.wav'%name) if vox.vpath(name) else None
def sents(text): return [s.strip() for s in re.split(r'(?<=[.?!])\s+',text) if s.strip()]
SEQ=[]   # (nome_pezzo, etichetta_timeline)
def seq(n,lab=None): SEQ.append((n,lab or n))
def sdur(name,segs):
    d,st,real=vox.voice_info(name,segs); return d,st
def tag(name,*extra):  # chiave di versione dei pezzi con voce
    p=vox.vpath(name); return ('%s_%s'%(name,int(dur(p)*1000)) if p else name+'_est')

def piece_title(k):
    n='T%d_%s'%(k,'x'); 
    png=W+'/pg/T%d.png'%k
    h=ui.blu_title('ARGOMENTO %d'%k,lez.ARGS[k-1]); p=pages.write('T%d'%k,h); pages.add(p,png,transparent=True)
    d=3.4; nm='T%d'%k
    fit_audio(None,d,OUT+'/%s_a.wav'%nm,extra=[(KIT+'/suoni/titolo.wav',0.2,-4)])
    pages.flush(); blue_piece(nm,[(png,0)],d,OUT+'/%s_a.wav'%nm,bgoff=k*7); return nm
def piece_quiz(k):
    nm='Q%d'%k; png=W+'/pg/Q%d.png'%k
    h=ui.blu_title('ARGOMENTO %d'%k,'Quiz','5 domande \u00b7 per continuare serve almeno l\u201980%'); p=pages.write(nm,h); pages.add(p,png,transparent=True)
    d=3.6; fit_audio(None,d,OUT+'/%s_a.wav'%nm,extra=[(KIT+'/suoni/quiz.wav',0.5,-3)])
    pages.flush(); blue_piece(nm,[(png,0)],d,OUT+'/%s_a.wav'%nm,bgoff=k*5+3); return nm
def piece_approf(k):
    ttl,text=lez.APPROF[k]; ss=sents(text)
    vn='A%d_APPROF'%k; d0,st,real=vox.voice_info(vn,ss); vf=vfile(vn)
    nm='AP%d'%k; key=tag(vn); reg('AP%d'%k,LEAD,ss,st,d0)
    beats=BEATS[k]
    h=ui.head('''
.row{position:absolute;left:80px;width:1330px;height:150px;border:3px solid #E3E8F0;border-radius:22px;background:#fff;box-shadow:0 8px 26px rgba(30,45,80,.10);opacity:0}
.row.on{opacity:.55}.row.lit{opacity:1;border:5px solid #FFE600}
.chip{position:absolute;left:24px;top:24px;min-width:150px;height:96px;padding:0 16px;border-radius:16px;background:#2060AF;color:#fff;font-family:'Bricolage Grotesque';font-weight:800;font-size:38px;display:flex;align-items:center;justify-content:center}
.row.lit .chip{background:#FFE600;color:#0B1530}
.hd{position:absolute;left:250px;top:20px;right:24px;font-weight:800;font-size:40px;line-height:1.1}
.sb{position:absolute;left:250px;top:72px;right:24px;font-weight:500;font-size:34px;line-height:1.15;color:#2b3550}
''')+'<body class="white"><img class="logo" src="logo.svg"><div class="hl"></div><div class="kick">APPROFONDIMENTO</div><div class="title" style="top:190px">%s<div class="bar"></div></div>'%H(ttl)
    for i,b in enumerate(beats):
        h+='<div class="row" style="top:%dpx"><div class="chip">%s</div><div class="hd">%s</div><div class="sb">%s</div></div>'%(350+i*(150+14),H(b[0]),H(b[1]),H(b[2]))
    h+='<div class="foot"></div><div class="fl">Scienze umane</div><div class="fr">Pagina %d</div>'%pages.APPAGE[k]
    h+='<script>function setLit(i){document.querySelectorAll(".row").forEach((e,k)=>{e.className="row"+(k<=i?" on":"")+(k==i?" lit":"")});}</script></body>'
    hp=pages.write(nm,h); pngs=[]
    for i in range(len(beats)):
        o=W+'/pg/%s_%d.png'%(nm,i); pages.add(hp,o,'setLit(%d)'%i); pngs.append(o)
    dtot=LEAD+d0+1.0
    states=[(pngs[0],0.0)]+[(pngs[i],LEAD+st[b[3]]) for i,b in enumerate(beats) if i>0]
    states[0]=(pngs[0],0.0)
    fit_audio(vf,dtot,OUT+'/%s_%s_a.wav'%(nm,key),lead=LEAD)
    nm2=nm+'_'+key
    pages.flush(); white_piece(nm2,states,dtot,OUT+'/%s_%s_a.wav'%(nm,key)); return nm2
BEATS={1:[('1580','Montaigne \u00b7 \u00abDei cannibali\u00bb','Una comunit\u00e0 brasiliana analizzata senza pregiudizi',0),
          ('Rito','Il cannibalismo come rituale','Un rituale bellico e simbolico per assorbire la forza del nemico',1),
          ('1721','Montesquieu \u00b7 \u00abLettere persiane\u00bb','La Francia osservata da due nobili persiani',2),
          ('1772','Diderot \u00b7 \u00abSupplemento al viaggio di Bougainville\u00bb','La morale libera dei tahitiani contro le ipocrisie occidentali',4),
          ('Esito','La critica all\u2019eurocentrismo','Considerare la propria civilt\u00e0 il parametro assoluto e superiore',5)],
       2:[('Boas','Studiare ogni cultura sul campo','Nel suo contesto specifico',0),
          ('Potlatch','Nativi Kwakiutl','Ostentazione e distruzione di beni per ridefinire i ranghi sociali',1),
          ('Kula','Isole Trobriand \u00b7 Malinowski','Un circuito di doni: collane e bracciali di conchiglie tra isole diverse',2),
          ('Scopo','Pi\u00f9 che economia','Relazioni pacifiche, alleanze e reciprocit\u00e0',3),
          ('Dono','Si mette in comune ci\u00f2 che si ha','Anche simbolicamente: tu doni qualcosa, io dono qualcosa',4)],
       3:[('Harris','I tab\u00f9 alimentari','Risposte adattative a problemi materiali di sussistenza',0),
          ('Esempio','Il maiale','Evitato perch\u00e9 causava malattie: la regola diventa dogma e confluisce nella religione',1),
          ('Aug\u00e9','I non luoghi','Aeroporti, centri commerciali, stazioni',2),
          ('Perch\u00e9','Privi di identit\u00e0, storia e relazioni','Luoghi tutti piuttosto simili: possiamo essere ovunque',3)]}
def piece_mappa(mk):
    m=lez.MAPPE[mk]; nm='MP_'+mk
    h,n=ui.mappa_html(m); hp=pages.write(nm,h)
    # segmenti: q+root insieme? q fa da titolo (segmento 0), poi un segmento per nodo in preordine
    says=[]
    def w(x):
        says.append(x['say']); [w(c) for c in x['ch']]
    w(m['root'])
    segs=[m['q']]+says
    vn='MAP_'+mk; d0,st,real=vox.voice_info(vn,segs); vf=vfile(vn); key=tag(vn)
    pngs=[]
    for k in range(0,n+1):
        o=W+'/pg/%s_%d.png'%(nm,k); pages.add(hp,o,'setStep(%d,%d)'%(k,k)); pngs.append(o)
    o=W+'/pg/%s_full.png'%nm; pages.add(hp,o,'setStep(%d,0)'%n)
    HOLD=4.0; reg('MAP_'+mk,LEAD,segs,st,d0)
    dv=LEAD+d0; dtot=dv+0.3+HOLD
    states=[(pngs[0],0.0)]+[(pngs[k],LEAD+st[k]) for k in range(1,n+1)]+[(o,dv+0.2)]
    ex=[(KIT+'/suoni/repaso.wav',dv+1.4,-9)]
    fit_audio(vf,dtot,OUT+'/%s_%s_a.wav'%(nm,key),lead=LEAD,extra=ex)
    nm2=nm+'_'+key; pages.flush(); white_piece(nm2,states,dtot,OUT+'/%s_%s_a.wav'%(nm,key)); return nm2
def piece_pillola(k):
    lines=lez.PILLOLE[k]; vn='P%d_PILLOLA'%k; d0,st,real=vox.voice_info(vn,lines); vf=vfile(vn); key=tag(vn)
    nm='PL%d'%k; reg('PL%d'%k,1.4,lines,st,d0)
    h=ui.blu_lines('IN BREVE','Ripasso rapido',lines,fs=36); hp=pages.write(nm,h); pngs=[]
    for i in range(len(lines)):
        o=W+'/pg/%s_%d.png'%(nm,i); pages.add(hp,o,'setLit(%d)'%i,transparent=True); pngs.append(o)
    V0=1.4; dtot=V0+d0+1.2
    states=[(pngs[0],0.0)]+[(pngs[i],V0+st[i]) for i in range(1,len(lines))]
    fit_audio(vf,dtot,OUT+'/%s_%s_a.wav'%(nm,key),lead=V0,extra=[(KIT+'/suoni/repaso.wav',0.0,-6)])
    nm2=nm+'_'+key; pages.flush(); blue_piece(nm2,states,dtot,OUT+'/%s_%s_a.wav'%(nm,key),bgoff=k*9); return nm2
def piece_voce_blu(nm,vn,kick,title,lines,fs,sets=None,jingle='repaso',V0=1.4):
    d0,st,real=vox.voice_info(vn,['x']+lines if sets is None else sets); vf=vfile(vn); key=tag(vn)
    return d0,st,vf,key
def piece_welcome():
    vn='WELCOME'; d0,st,_=vox.voice_info(vn,[lez.WELCOME]); vf=vfile(vn); key=tag(vn); nm='WEL_'+key; reg('WELCOME',LEAD,[lez.WELCOME],st,d0)
    dtot=LEAD+d0+0.8; fit_audio(vf,dtot,OUT+'/%s_a.wav'%nm,lead=LEAD)
    white_piece(nm,[(W+'/pg/cover0.png',0)],dtot,OUT+'/%s_a.wav'%nm); return nm
def piece_argomenti():
    vn='ARGOMENTI'; segs=['Questi sono gli argomenti della lezione.']+[a for a in [
      'Primo: dai precursori all\u2019evoluzionismo.','Secondo: Boas, Malinowski e L\u00e9vi-Strauss.','Terzo: dal secondo Novecento al nuovo millennio.']]
    d0,st,_=vox.voice_info(vn,segs); vf=vfile(vn); key=tag(vn); nm='ARG_'+key; reg('ARGOMENTI',LEAD,segs,st,d0)
    lines=['%s'%a for a in lez.ARGS]
    h=ui.blu_lines('ARGOMENTI','Di che cosa parliamo',['1: '+lines[0],'2: '+lines[1],'3: '+lines[2]],fs=48); hp=pages.write('ARGOMENTI',h)
    pngs=[]
    for i in range(3):
        o=W+'/pg/ARGOMENTI_%d.png'%i; pages.add(hp,o,'setLit(%d)'%i,transparent=True); pngs.append(o)
    dtot=LEAD+d0+1.0
    states=[(pngs[0],0.0),(pngs[0],LEAD+st[1]),(pngs[1],LEAD+st[2]),(pngs[2],LEAD+st[3])]
    states=[(pngs[0],0.0),(pngs[1],LEAD+st[2]),(pngs[2],LEAD+st[3])]
    # la prima riga si accende quando la voce dice \u00abPrimo\u00bb
    states=[(pngs[0],0.0)]+[(pngs[1],LEAD+st[2]),(pngs[2],LEAD+st[3])]
    fit_audio(vf,dtot,OUT+'/%s_a.wav'%nm,lead=LEAD)
    pages.flush(); blue_piece(nm,states,dtot,OUT+'/%s_a.wav'%nm,bgoff=2); return nm
def piece_glossario():
    vn='GLOSSARIO'; segs=['Il glossario.']+['%s: %s'%g for g in lez.GLOSS]
    d0,st,_=vox.voice_info(vn,segs); vf=vfile(vn); key=tag(vn); nm='GLO_'+key; reg('GLOSSARIO',1.0,segs,st,d0)
    pngs=[];states=[]
    for pg_i,part in enumerate((lez.GLOSS[:4],lez.GLOSS[4:])):
        lines=['%s: %s'%g for g in part]
        h=ui.blu_lines('GLOSSARIO','Le parole da ricordare',lines,fs=38); hp=pages.write('GLOS%d'%pg_i,h)
        for i in range(4):
            o=W+'/pg/GLOS%d_%d.png'%(pg_i,i); pages.add(hp,o,'setLit(%d)'%i,transparent=True); pngs.append(o)
    V0=1.0
    states=[(pngs[0],0.0)]
    for i in range(8):
        states.append((pngs[i],V0+st[i+1])) if i>0 else None
    states=[(pngs[0],V0+st[1] if False else 0.0)]+[(pngs[i],V0+st[i+1]) for i in range(1,8)]
    dtot=V0+d0+1.2
    fit_audio(vf,dtot,OUT+'/%s_a.wav'%nm,lead=V0,extra=[(KIT+'/suoni/repaso.wav',0.0,-8)])
    pages.flush(); blue_piece(nm,states,dtot,OUT+'/%s_a.wav'%nm,bgoff=11); return nm
def piece_ripasso():
    vn='RIPASSO'; segs=lez.RIPASSO; d0,st,_=vox.voice_info(vn,segs); vf=vfile(vn); key=tag(vn); nm='RIP_'+key; reg('RIPASSO',1.4,segs,st,d0)
    h=ui.blu_lines('RIPASSO FINALE','Argomento per argomento',lez.RIPASSO,fs=40); hp=pages.write('RIPASSO',h); pngs=[]
    for i in range(3):
        o=W+'/pg/RIPASSO_%d.png'%i; pages.add(hp,o,'setLit(%d)'%i,transparent=True); pngs.append(o)
    V0=1.4; dtot=V0+d0+1.2
    states=[(pngs[0],0.0)]+[(pngs[i],V0+st[i]) for i in (1,2)]
    fit_audio(vf,dtot,OUT+'/%s_a.wav'%nm,lead=V0,extra=[(KIT+'/suoni/repaso.wav',0.0,-6)])
    pages.flush(); blue_piece(nm,states,dtot,OUT+'/%s_a.wav'%nm,bgoff=17); return nm
def piece_verifica():
    vn='VERIFICA'; d0,st,_=vox.voice_info(vn,[lez.VERIFICA]); vf=vfile(vn); key=tag(vn); nm='VER_'+key; reg('VERIFICA',4.0,[lez.VERIFICA],st,d0)
    pg=W+'/pg/VERIFICA.png'
    pages.add(pages.write('VERIFICA',ui.blu_title('VERIFICA FINALE','Verifica','10 domande \u00b7 per continuare serve almeno l\u201980%')),pg,transparent=True)
    V0=4.0; dtot=V0+d0+1.0
    fit_audio(vf,dtot,OUT+'/%s_a.wav'%nm,lead=V0,extra=[(KIT+'/suoni/quiz.wav',0.5,-3)])
    pages.flush(); blue_piece(nm,[(pg,0)],dtot,OUT+'/%s_a.wav'%nm,bgoff=23); return nm
def piece_sigla():
    sig=W+'/sigla_scienze_umane.mp4'
    if os.path.exists(sig):
        nm='SIGLA_vera'
        if not done(nm):
            ff(['-i',sig,'-vf','scale=1920:1080,fps=30,format=yuv420p','-t','15']+VENC+[PD+'/%s.mkv'%nm]); ff(['-i',sig,'-vn','-ac','2','-ar','48000','-t','15','-c:a','pcm_s16le',PD+'/%s.wav'%nm]); mark(nm,15.0)
        return nm
    png=W+'/pg/sigla.png'; pages.add(pages.write('sigla',ui.blu_title('CENTRO STUDI TELESIO','Scienze umane')),png,transparent=True)
    ff(['-i',KIT+'/sigle/Sigla_Storia_15s.mp4','-vn','-ac','2','-ar','48000','-t','15','-c:a','pcm_s16le',OUT+'/sigla_a.wav'])
    pages.flush(); blue_piece('SIGLA_seg',[(png,0)],15.0,OUT+'/sigla_a.wav'); return 'SIGLA_seg'
def piece_finale():
    nm='FINALE'
    if not done(nm):
        ff(['-i',KIT+'/sigle/Sigla_finale_5s_con_avviso_diritti.mp4','-vf','scale=1920:1080,fps=30,format=yuv420p','-t','5']+VENC+[PD+'/%s.mkv'%nm])
        ff(['-i',KIT+'/sigle/Sigla_finale_5s_con_avviso_diritti.mp4','-vn','-ac','2','-ar','48000','-t','5','-c:a','pcm_s16le',PD+'/%s.wav'%nm]); mark(nm,5.0)
    return nm
def prof_name(a): return a
def transition(prev,nxt,i):
    nm='TR%03d'%i
    if done(nm) and open(PD+'/%s.src'%nm).read()==prev+'|'+nxt: return nm
    for f in ('ok',):
        if os.path.exists(PD+'/%s.ok'%nm): os.remove(PD+'/%s.ok'%nm)
    a=PD+'/%s_a.png'%nm; b=PD+'/%s_b.png'%nm
    ff(['-sseof','-0.1','-i',PD+'/%s.mkv'%prev,'-update','1','-frames:v','1',a])
    ff(['-i',PD+'/%s.mkv'%nxt,'-frames:v','1',b])
    d=0.9
    ff(['-loop','1','-framerate','30','-t','1','-i',a,'-loop','1','-framerate','30','-t','1','-i',b,'-filter_complex','[0][1]xfade=transition=fade:duration=0.6:offset=0.15,format=yuv420p,trim=duration=0.9[v]','-map','[v]']+VENC+[PD+'/%s.mkv'%nm])
    ff(['-i',KIT+'/suoni/trans.wav','-t','0.9','-af','aresample=48000,aformat=channel_layouts=stereo,volume=-8dB,afade=t=out:st=0.55:d=0.35','-c:a','pcm_s16le',PD+'/%s.wav'%nm])
    open(PD+'/%s.src'%nm,'w').write(prev+'|'+nxt); mark(nm,d); return nm
def main():
    seq_=[]
    def add(n,lab): seq_.append((n,lab))
    add(piece_sigla(),'SIGLA')
    add(piece_welcome(),'WELCOME')
    add('A0','D0')
    add(piece_argomenti(),'ARGOMENTI')
    for k in (1,2,3):
        add(piece_title(k),'T%d'%k)
        add('A%d'%k,'D%d'%k)
        add(piece_approf(k),'AP%d'%k)
        for mk in lez.ORDMAPPE[k]: add(piece_mappa(mk),'MAP_'+mk)
        add(piece_pillola(k),'PL%d'%k)
        add(piece_quiz(k),'Q%d'%k)
    add(piece_glossario(),'GLOSSARIO')
    add(piece_ripasso(),'RIPASSO')
    add(piece_verifica(),'VERIFICA')
    add(piece_finale(),'FINALE')
    return seq_
if __name__=='__main__':
    sq=main(); json.dump(sq,open(OUT+'/seq.json','w')); print(len(sq),'pezzi')
