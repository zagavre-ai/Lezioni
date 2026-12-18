import sys
from tpl import *
TR=lambda: D+'trans.wav'
os.makedirs(B+'seg',exist_ok=True)
PGN={};
def pg(key):
    if key not in PGN:PGN[key]=len(PGN)+1
    return PGN[key]
def onset(path,thr=0.08):
    r=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    x=np.abs(np.frombuffer(r,dtype=np.int16).astype(np.float32)/32768);i=int(np.argmax(x>thr*x.max()));return i/8000
SEGS=[]
def reg(id,out,T,kind,part,**k):SEGS.append(dict(id=id,file=out,dur=T,kind=kind,part=part,**k));return T
def S(id):return B+'seg/'+id+'.mp4'
# ---------- sigla / segnaposto
def sigla(part):
    out=S(f'SG{part}')
    if not os.path.exists(out):
        src=B+'sigla_psicologia.mp4'
        if os.path.exists(src):sh(['ffmpeg','-y','-v','error','-i',src,'-c','copy',out])
        else:
            shots([('sigla_ph',f'<div style="position:absolute;inset:0;background:linear-gradient(135deg,#0B1530,#1B3A80);display:flex;align-items:center;justify-content:center"><div class="bri" style="font-size:150px;color:#fff;letter-spacing:.06em">PSICOLOGIA</div></div>',False)])
            scheda(out,15.0,[(png('sigla_ph'),0.0,0.5)],[(D+'titolo.wav',0.4,0.7,'jing')],bg='dark')
    return reg(f'SG{part}',out,15.0,'sigla',part)
# ---------- copertina
def cop_html(prof,pag):
    h='<div style="position:absolute;inset:0;background:linear-gradient(135deg,#0B1530 0%,#173674 100%)"></div>'
    h+=f'<div style="position:absolute;left:100px;top:90px;font:700 34px Figtree;letter-spacing:.2em;color:#FFE600">{MAT}</div>'
    h+=f'<div class="bri" style="position:absolute;left:100px;top:150px;width:1240px;font-size:100px;line-height:1.02;color:#fff">{E_(TITOLO)}</div>'
    h+='<div style="position:absolute;left:100px;top:470px;width:1240px;display:grid;grid-template-columns:1fr 1fr;gap:10px 40px">'
    for i,t in enumerate(ARGT):h+=f'<div style="font:600 27px/1.2 Figtree;color:#DCE6FF;padding:5px 0"><b style="color:#FFE600">{i+1}</b> · {E_(t)}</div>'
    h+='</div>'
    if prof:h+=fascia_prof()
    return h+dfoot(pag)
def copertina(part=1):
    pag=pg('cop');shots([('cop_nop',cop_html(False,pag),False),('cop_prof',cop_html(True,pag),False)])
    p,d=voice('INTRO2')
    out=S('CO');T=1.0+d+1.2
    scheda(out,T,[(png('cop_nop'),0.0,0.6)],[(TR(),0.0,0.45,'trans'),(TR(),T-1.3,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []),fin=0.3,fout=0.3)
    reg('CO',out,T,'cop',part)
    # docente sopra la copertina
    a,b=0.3,AT[0];na,nb,pre,post,i,j=edges(a,b)
    outD=S('D0');T0=build_piece('D0',na,nb,[(na,png('cop_prof'))],outD,fin=min(0.3,pre),fout=min(0.3,post))
    return reg('D0',outD,T0,'doc',part,src=(na,nb))
# ---------- slide degli argomenti
def argomenti(part=1):
    p,d,st=vst('AR',TXT['AR']);pag=pg('ar');S_,tm,dd=st
    names=[]
    # righe: intestazione (prima frase) + 10 argomenti
    L=[f'{i+1} · {t}' for i,t in enumerate(ARGT)]
    for j in range(10):
        nm=f'ar_{j}';shots([(nm,lines_html('ARGOMENTI DI OGGI','Di cosa parliamo',L,j,pag,top=235,fs=34,pad=8,gap=12),True)]);names.append(png(nm))
    shots([('ar_end',lines_html('ARGOMENTI DI OGGI','Di cosa parliamo',L,99,pag,top=235,fs=34,pad=8,gap=12),True)])
    T=1.0+d+1.2;lay=[(names[j],1.0+tm[min(j+1,len(tm)-1)],0.3) for j in range(10)]
    lay=[(names[0],1.0+tm[min(1,len(tm)-1)],0.3)]+[(names[j],1.0+tm[min(j+1,len(tm)-1)],0.3) for j in range(1,10)]
    out=S('AR');scheda(out,T,lay,[(TR(),0.0,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []))
    return reg('AR',out,T,'ar',part)
# ---------- titolo argomento
def titolo(k,part):
    pag=pg(f'T{k}')
    h=lab(f'ARGOMENTO {k}',300)+f'<div class="bri" style="position:absolute;left:100px;top:360px;width:1500px;font-size:100px;line-height:1.05;color:#fff">{E_(ARGT[k-1])}</div>'+dfoot(pag)
    shots([(f'T{k}',h,True)]);out=S(f'T{k}');T=4.6
    scheda(out,T,[(png(f'T{k}'),0.1,0.5)],[(D+'titolo.wav',0.0,0.8,'jing'),(TR(),T-1.3,0.45,'trans')],fin=0.3,fout=0.3)
    return reg(f'T{k}',out,T,'titolo',part,k=k)
# ---------- docente con slide
def docente(k,part):
    cs=[c for c in cards() if c['arg']==k-1]
    a=AT[k-1];b=AT[k] if k<10 else END
    # pagine: per slide, max 3 card
    pages=[];cur=[]
    for c in cs:
        if cur and (len(cur)==3 or cur[-1]['s']!=c['s']):pages.append(cur);cur=[]
        cur.append(c)
    pages.append(cur)
    na,nb,pre,post,i,j=edges(a,b);states=[];items=[]
    ex=[(t,x) for (ak,t,x) in EXTRA if ak==k]
    ev=[]  # (t, pagina, indice pagina, card)
    for pi,P in enumerate(pages):
        for ai,c in enumerate(P):ev.append((max(c['t'],na) if c is not cs[0] else na,pi,ai,c['txt']))
    for t,x in ex:ev.append((t,None,None,x))
    ev.sort(key=lambda e:e[0]);cur_pi=0;vis=[];n=0
    for t,pi,ai,txt in ev:
        if pi is not None:
            if pi!=cur_pi or not vis:cur_pi=pi
            P=pages[pi];vis=[x['txt'] for x in P];act=ai
        else:
            vis=(vis+[txt])[-3:];act=len(vis)-1
        pn=pg(f'D{k}p{cur_pi}');nm=f'D{k}_s{n}';n+=1
        items.append((nm,slide_html(SLT[pages[cur_pi][0]['s']],vis,act,pn,KW[k-1]),False));states.append((t,png(nm)))
    shots(items)
    out=S(f'D{k}');T=build_piece(f'D{k}',na,nb,states,out,fin=min(0.3,pre),fout=min(0.3,post))
    return reg(f'D{k}',out,T,'doc',part,k=k,src=(na,nb),cards=[(c['txt'],c['t']) for c in cs])
# ---------- approfondimento animato
def approf(k,part):
    nm=f'A{k}';p,d,st=vst(nm,TXT[nm]);S_,tm,dd=st;ti,fa=APP[k];pag=pg(f'A{k}')
    # fatti agganciati a frasi
    n=len(fa);ns=len(S_);idx=[min(ns-1,round(j*ns/n)) for j in range(n)]
    def hh(j):
        h=lab('APPROFONDIMENTO')+head(ti)
        for q in range(min(j+1,len(fa))):
            g,c=fa[q];on=(q==j);y=290+q*170
            h+=f'<div style="position:absolute;left:100px;top:{y}px;width:1720px;height:140px;background:{PAN};border:{"6px solid #FFE600" if on else "2px solid "+BORD};border-radius:20px;display:flex;flex-direction:column;justify-content:center;padding:0 44px"><div class="bri" style="font-size:54px;line-height:1.05;color:{"#FFE600" if on else "#fff"}">{E_(g)}</div><div style="font:600 32px Figtree;color:#C8D6F5;margin-top:6px">{E_(c)}</div></div>'
        return h+dfoot(pag)
    lay=[]
    for j in range(n):
        shots([(f'{nm}_{j}',hh(j),True)]);lay.append((png(f'{nm}_{j}'),1.0+(tm[idx[j]] if j else 0.0),0.35))
    shots([(f'{nm}_e',hh(99),True)])
    T=1.0+d+1.0;out=S(nm)
    scheda(out,T,lay,[(TR(),0.0,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []))
    return reg(nm,out,T,'approf',part,k=k)
# ---------- mappa
TRIG={
'MAP1':[(['n1'],"Che cos'è"),(['n2'],"è una scienza"),(['n3','n4'],"Studia il comportamento"),(['n5'],"rende possibile"),(['n7'],"coinvolge"),(['n6'],"Fino all'Ottocento")],
'MAP4':[(['n1'],"La mente è stata"),(['n2'],"Gall e Broca"),(['n5'],"che hanno individuato"),(['n3'],"Müller"),(['n6'],"che hanno spostato"),(['n4'],"Il fisiologo e psicologo"),(['n7'],"che ha riconosciuto")],
'MAP5':[(['n1'],"La nascita della"),(['n2'],"dagli studi sul cervello"),(['n4'],"tra cui"),(['n3'],"Avviene ufficialmente"),(['n5'],"il quale segue")],
'MAP7':[(['n1'],"Le prime correnti"),(['n2'],"Il funzionalismo"),(['n6'],"teorizzato da James"),(['n3'],"La Gestalt"),(['n7'],"teorizzata da Wertheimer"),(['n4'],"Il comportamentismo"),(['n8'],"teorizzato da Watson"),(['n5'],"Il cognitivismo"),(['n9'],"teorizzato da Neisser")],
'MAP8':[(['n1'],"Sono sei"),(['n2'],"Lo strutturalismo"),(['n3'],"la mente è una struttura"),(['n4'],"Il funzionalismo"),(['n5'],"l'attività psichica"),(['n6'],"La Gestalt"),(['n7'],"la mente dà forma"),(['n8'],"Il comportamentismo"),(['n9'],"il quale studia"),(['n10'],"Il cognitivismo"),(['n11'],"la mente elabora"),(['n12'],"epistemologia genetica,"),(['n13'],"ricostruisce")],
'MAP9':[(['n1'],"La psicologia oggi"),(['n2'],"si articola"),(['n4'],"psicologia cognitiva"),(['n3'],"opera in diversi"),(['n5'],"nelle istituzioni")],
'MAP10':[(['n1'],"Le principali"),(['n2'],"cognitiva"),(['n3'],"dello sviluppo"),(['n4'],"clinica"),(['n5'],"sociale"),(['n6'],"dell'educazione"),(['n7'],"della comunicazione"),(['n8'],"giuridica"),(['n9'],"del lavoro"),(['n10'],"dell'emergenza"),(['n11'],"la psicoterapia")]}
def mappa(mid,part):
    from mappe import make,MAPS
    p,d,st=vst(mid,TXT[mid]);txt=TXT[mid];pag=pg(mid)
    order=[g for g,_ in TRIG[mid]];names=make(mid,order,pag=pag)
    # i primi 2 passi dell'intestazione: n1 subito dopo l'ingresso
    tms=[];pos=0
    for g,ph in TRIG[mid]:
        t,pos=ph_time(txt,st,ph,pos);tms.append(0.2 if t is None else t)
    for i in range(1,len(tms)):tms[i]=max(tms[i],tms[i-1]+0.6)
    lay=[(png(names[0]),0.3,0.4)]+[(png(names[i]),1.0+max(tms[i]-0.15,0.5+0.3*i),0.4) for i in range(1,len(order))]
    tfin=1.0+d+0.5;lay.append((png(names[-1]),tfin,0.3));T=tfin+4.0
    out=S(mid);scheda(out,T,lay,[(TR(),0.0,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []),bg='white',fin=0.3,fout=0.3)
    return reg(mid,out,T,'mappa',part,k=MAPS[mid]['arg'])
# ---------- pillola di ripasso
def pillola(k,part):
    ti,L,vn=PIL[k];p,d,st=vst(vn,TXT[vn]);S_,tm,dd=st;pag=pg(f'PL{k}')
    names=states_lines(f'PL{k}','PILLOLA DI RIPASSO',ti,L,pag)
    # frase 0 = intestazione; riga j <-> frase j+1 (se il numero non torna, distribuisco)
    ns=len(S_);nl=len(L);lay=[]
    for j in range(nl):
        s=min(ns-1,max(1,round(1+j*(ns-1)/nl))) if ns>1 else 0
        lay.append((names[j],1.8+tm[s] if j else 1.5,0.3))
    T=1.8+d+1.4;out=S(f'PL{k}')
    scheda(out,T,lay+[(names[-1],T-1.2,0.2)],[(D+'repaso.wav',0.0,0.7,'jingf')]+([(p,1.8,1.0,'voce')] if p else []))
    return reg(f'PL{k}',out,T,'pill',part,k=k)
# ---------- quiz
def quiz(k,part):
    pag=pg(f'Q{k}')
    h=lab('QUIZ',330)+f'<div class="bri" style="position:absolute;left:100px;top:390px;width:1700px;font-size:110px;color:#fff">Quiz</div><div style="position:absolute;left:100px;top:540px;width:1500px;font:600 48px/1.2 Figtree;color:#DCE6FF">{E_(ARGT[k-1])}</div><div style="position:absolute;left:100px;top:680px;font:700 40px Figtree;color:#FFE600">5 domande · per continuare serve almeno l’80%</div>'+dfoot(pag)
    shots([(f'Q{k}',h,True)]);out=S(f'Q{k}');T=5.0;on=onset(D+'quiz.wav')
    scheda(out,T,[(png(f'Q{k}'),0.15,0.35)],[(D+'quiz.wav',max(0.0,0.5-on),0.8,'jing')])
    return reg(f'Q{k}',out,T,'quiz',part,k=k,joff=on)
# ---------- parte finale
def glossario(part):
    p,d,st=vst('GL1',TXT['GL1']);S_,tm,dd=st;pag=pg('GL');ns=len(S_)
    L=[f'{t}: {df}' for t,df in GLOS]
    def hh(j):
        h=lab('GLOSSARIO')+head('Le parole chiave della lezione')+'<div style="position:absolute;left:100px;top:260px;width:1720px;display:grid;grid-template-columns:1fr 1fr;gap:18px 26px">'
        for q in range(min(j+1,10)):
            t,df=GLOS[q];on=(q==j)
            h+=f'<div style="position:relative;background:{PAN};border:{"6px solid #FFE600" if on else "2px solid "+BORD};border-radius:16px;padding:14px 26px;height:150px;overflow:hidden">{"<div style=position:absolute;left:-16px;top:-16px;width:32px;height:32px;border-radius:50%;background:#FFE600;border:4px solid #0B1530></div>" if on else ""}<div class="bri" style="font-size:38px;color:{"#FFE600" if on else "#fff"}">{E_(t)}</div><div style="font:600 29px/1.2 Figtree;color:#DCE6FF;margin-top:4px">{E_(df)}</div></div>'
        return h+'</div>'+dfoot(pag)
    lay=[]
    for j in range(10):
        shots([(f'GL_{j}',hh(j),True)]);s=min(ns-1,2+j);lay.append((png(f'GL_{j}'),1.0+tm[s],0.3))
    shots([('GL_e',hh(99),True)])
    T=1.0+d+1.0;out=S('GL');scheda(out,T,lay+[(png('GL_e'),T-1.2,0.2)],[(TR(),0.0,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []))
    return reg('GL',out,T,'glos',part)
def ripasso_finale(part):
    p,d,st=vst('RF1',TXT['RF1']);S_,tm,dd=st;pag=pg('RF');ns=len(S_)
    names=states_lines('RF','RIPASSO FINALE','Argomento per argomento',RFL,pag,fs=36)
    lay=[]
    for j in range(len(RFL)):
        s=min(ns-1,1+j);lay.append((names[j],1.0+tm[s],0.3))
    T=1.0+d+1.0;out=S('RF');scheda(out,T,lay+[(names[-1],T-1.2,0.2)],[(TR(),0.0,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []))
    return reg('RF',out,T,'rip',part)
def mappe_finali(part):
    from mappe import make
    out=S('MF');lay=[];t=0.4;audio=[(TR(),0.0,0.45,'trans')]
    items=[]
    for mid in ['MAP1','MAP4','MAP5','MAP7','MAP8','MAP9','MAP10']:
        pass
    # una scheda-titolo + le sette mappe complete, 4 s ciascuna (png finali delle mappe)
    pag=pg('MF');h=lab('MAPPE DELLA LEZIONE',300)+f'<div class="bri" style="position:absolute;left:100px;top:360px;width:1500px;font-size:100px;color:#fff">Le mappe, tutte insieme</div>'+dfoot(pag)
    shots([('MF_t',h,True)])
    lay=[(png('MF_t'),0.1,0.4)];t=3.5
    from content import MAPS
    for mid in MAPS:
        nm=f'{mid}_fin';lay.append((png(nm),t,0.4));t+=4.0
    T=t+0.2
    scheda(out,T,lay,[(TR(),0.0,0.45,'trans'),(D+'finale.wav',3.2,0.5,'jingf')],bg='dark')
    return reg('MF',out,T,'mappe',part)
def verifica(part):
    pag=pg('VER')
    h=lab('VERIFICA DI SBARRAMENTO',330)+'<div class="bri" style="position:absolute;left:100px;top:390px;width:1700px;font-size:110px;color:#fff">Verifica finale</div><div style="position:absolute;left:100px;top:560px;width:1500px;font:600 48px/1.2 Figtree;color:#DCE6FF">10 domande sull’intera lezione</div><div style="position:absolute;left:100px;top:660px;font:700 40px Figtree;color:#FFE600">per superarla serve almeno l’80%: 8 risposte giuste su 10</div>'+dfoot(pag)
    shots([('VER',h,True)]);out=S('VER');T=5.0;on=onset(D+'quiz.wav')
    scheda(out,T,[(png('VER'),0.15,0.35)],[(D+'quiz.wav',max(0.0,0.5-on),0.8,'jing')])
    return reg('VER',out,T,'verifica',part,joff=on)
def sigla_finale(part):
    out=S('SF');src='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
    if not os.path.exists(out):sh(['ffmpeg','-y','-v','error','-i',src,'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',out])
    return reg('SF',out,dur(out),'sigla_fin',part)
def spiegone(part):
    p,d,st=vst('SPIEGONE',TXT['SPIEGONE']);S_,tm,dd=st;pag=pg('SPG');ns=len(S_)
    panels=[("Che cos'è la mente",'MAP1',0),("Le origini filosofiche",None,5),("Il cervello e Phineas Gage",None,6),("Dalla fisiologia alla psicologia scientifica",'MAP4',7),("Wundt e lo strutturalismo",'MAP5',8),("Funzionalismo e Gestalt",None,9)]
    lay=[]
    for j,(ti,mp,s0) in enumerate(panels):
        h=lab('RIPASSO DELLA PARTE PRECEDENTE')+head(ti,fs=70)
        if mp:h+=f'<img src="file://{png(mp+"_fin")}" style="position:absolute;left:760px;top:230px;width:1060px;border-radius:18px;border:4px solid #fff;box-shadow:0 12px 30px rgba(0,0,0,.4)">'
        else:h+=f'<div style="position:absolute;left:100px;top:300px;width:1500px;font:600 44px/1.3 Figtree;color:#DCE6FF">{E_(" · ".join(KW[[0,1,2,3,4,5][j]][:3]))}</div>'
        shots([(f'SPG_{j}',h+dfoot(pag),True)]);s=min(ns-1,s0 if j else 1);lay.append((png(f'SPG_{j}'),1.0+(tm[s] if j else 0.3),0.4))
    T=1.0+d+1.0;out=S('SPG');scheda(out,T,lay,[(TR(),0.0,0.45,'trans')]+([(p,1.0,1.0,'voce')] if p else []))
    return reg('SPG',out,T,'spiegone',part)
