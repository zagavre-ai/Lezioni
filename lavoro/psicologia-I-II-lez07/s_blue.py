# -*- coding: utf-8 -*-
from lib import *
from voci import V,PIL,GL,RF,COMPITI
from content import ARG,SCR
from g import CSS,logo,cover_html
import html as H
BCSS='''
*{box-sizing:border-box;margin:0;padding:0}html,body{width:1920px;height:1080px;background:transparent;font-family:'Figtree';color:#fff;overflow:hidden}
.lg{position:absolute;left:80px;top:50px;height:54px}
.kk{position:absolute;left:120px;font-weight:700;font-size:28px;letter-spacing:7px;color:#FFE600;text-transform:uppercase}
.bt{position:absolute;left:120px;font-family:'Bricolage Grotesque';font-weight:800;color:#fff;line-height:1.02}
.st{position:absolute;left:120px;font-weight:700;color:#5CC8F5}
.it{position:absolute;border-radius:22px;background:rgba(255,255,255,.09);border:3px solid rgba(255,255,255,.22);padding:18px 30px 18px 66px;font-size:38px;line-height:1.28;font-weight:500;color:#fff}
.it b{font-weight:800;color:#FFE600}
.it.lit{border:6px solid #FFE600;background:rgba(255,255,255,.2);padding:16px 28px 16px 64px}
.it.lit:before{content:'';position:absolute;left:24px;top:30px;width:20px;height:20px;border-radius:50%;background:#FFE600}
.it.dim{opacity:.6}
'''
def bh(body): return f'<html><head><meta charset="utf-8"><style>{BCSS}</style></head><body><img class="lg" src="file://{W}/g/logo_bianco.svg">{body}</body></html>'
def titolo_h(k,t): return bh(f'<div class="kk" style="top:380px">ARGOMENTO {k}</div><div class="bt" style="top:430px;font-size:104px;width:1640px">{t}</div>')
def quiz_h(n,t,sub): return bh(f'<div class="kk" style="top:330px">PAUSA DEL VIDEO · QUIZ</div><div class="bt" style="top:380px;font-size:130px">{n}</div><div class="st" style="top:540px;font-size:60px;width:1200px">{t}</div><div style="position:absolute;left:120px;top:700px;font-size:36px;font-weight:600;background:rgba(255,255,255,.12);padding:16px 30px;border-radius:16px">{sub}</div><div style="position:absolute;left:1450px;top:380px;width:260px;height:260px;border-radius:50%;border:6px solid #5CC8F5;display:flex;align-items:center;justify-content:center"><div style="width:0;height:0;border-left:90px solid #5CC8F5;border-top:56px solid transparent;border-bottom:56px solid transparent;margin-left:20px"></div></div>')
def items_h(kick,title,sub,items,lit,y0=330,fs=38,w=1500,left=120,upto=None):
    b=f'<div class="kk" style="top:130px">{kick}</div><div class="bt" style="top:175px;font-size:110px">{title}</div>'
    if sub: b+=f'<div class="st" style="top:300px;font-size:50px">{sub}</div>'
    y=y0
    for i,(lab,txt) in enumerate(items):
        if upto is not None and i>upto: break
        c='it'+(' lit' if i==lit else (' dim' if lit>=0 else ''))
        t=f'<b>{lab}</b> {txt}' if lab else txt
        b+=f'<div class="{c}" style="left:{left}px;top:{y}px;width:{w}px;font-size:{fs}px">{t}</div>';y+=0  # posizione calcolata dopo con flex
    return b
def flex_h(kick,title,sub,items,lit,fs=38,upto=None,top=400,w=1680):
    cards=''
    for i,(lab,txt) in enumerate(items):
        if upto is not None and i>upto: continue
        c='it'+(' lit' if i==lit else (' dim' if lit>=0 else ''))
        t=f'<b>{lab}</b> {txt}' if lab else txt
        cards+=f'<div class="{c}" style="position:relative;width:{w}px;font-size:{fs}px">{t}</div>'
    b=f'<div class="kk" style="top:130px">{kick}</div><div class="bt" style="top:175px;font-size:100px">{title}</div>'
    if sub: b+=f'<div class="st" style="top:290px;font-size:48px">{sub}</div>'
    b+=f'<div style="position:absolute;left:120px;top:{top}px;display:flex;flex-direction:column;gap:20px">{cards}</div>'
    return b
def st(name,html,i): 
    p=f'{W}/png/bs_{name}_{i}.png';hp=f'{W}/g/h/bs_{name}_{i}.html';open(hp,'w').write(html);return {'html':hp,'png':p,'transparent':True},p
def jing(n): return f'/home/user/Lezioni/kit/suoni/{n}.wav'
def mk(name,states,times,total,audio_parts,nd=8):
    """states: [html]; times: tempo di ogni stato (primo =0)"""
    jobs=[];pngs=[]
    for i,h in enumerate(states): j,p=st(name,h,i);jobs.append(j);pngs.append(p)
    render(jobs);kf=[(times[i],pngs[i],0 if i==0 else nd) for i in range(len(states))]
    NF=frames(total);seq_list(kf,NF,f'{W}/au/{name}_seq.txt');au=f'{W}/au/{name}.wav';mix(audio_parts,total,au)
    scene_blue(name,f'{W}/au/{name}_seq.txt',au,NF);print(name,round(total,1))
def b_titolo(k):
    t=dict((a[0],a[1]) for a in ARG)[k];mk(f'TIT{k}',[titolo_h(k,t)],[0],4.0,[(jing('titolo'),0.3,0)])
def b_quiz(name,n,t,sub,sil=5.0): mk(name,[quiz_h(n,t,sub)],[0],sil,[(jing('quiz'),0.5,0)])
def b_pill(k):
    nm=f'PIL{k}';wav,d,words,real=voice(nm,V[nm]);L=PIL[k];vs=2.6
    T=[t+vs for t in find_times(words,L,d)];tt=dict((a[0],a[1]) for a in ARG)[k]
    items=[('',x) for x in L];states=[bh(flex_h('PILLOLA DI RIPASSO','RIPASSO',tt,items,-1,fs=36,top=390,w=1680).replace('font-size:100px','font-size:100px'))]
    times=[0]
    for i in range(len(L)): states.append(bh(flex_h('PILLOLA DI RIPASSO','RIPASSO',tt,items,i,fs=36,top=390,w=1680,upto=i)));times.append(T[i])
    total=vs+d+1.0;mk(nm,states,times,total,[(jing('repaso'),0.0,-6),(wav,vs,0)])
def b_gloss():
    wav,d,words,real=voice('GLOSSARIO',V['GLOSSARIO']);vs=0.8
    ph=[t for t,_ in GL];T=[x+vs for x in find_times(words,ph,d)]
    states=[];times=[]
    for g in range(3):
        grp=GL[g*3:g*3+3]
        for j in range(3):
            items=[(t,'· '+x) for t,x in grp]
            states.append(bh(flex_h('GLOSSARIO','GLOSSARIO','',items,j,fs=36,upto=j if False else None,top=330,w=1680)));times.append(T[g*3+j])
    times[0]=0;mk('GLOSSARIO',states,times,vs+d+1.0,[(jing('repaso'),0.0,-14),(wav,vs,0)])
def b_rf():
    wav,d,words,real=voice('RIPASSO_FINALE',V['RIPASSO_FINALE']);vs=2.6
    T=[x+vs for x in find_times(words,['Ripasso finale','Primo argomento','Secondo argomento','Terzo argomento','Quarto argomento'],d)]
    items=[(f'{i+1}.',t) for i,t in enumerate(RF)]
    states=[bh(flex_h('RIEPILOGO','RIPASSO FINALE','',items,-1,fs=42,top=330,w=1680,upto=-1))]+[bh(flex_h('RIEPILOGO','RIPASSO FINALE','',items,i,fs=42,top=330,w=1680,upto=i)) for i in range(4)]
    mk('RIPASSO_FINALE',states,[0,T[1],T[2],T[3],T[4]],vs+d+1.0,[(jing('repaso'),0.0,-6),(wav,vs,0)])
def b_verifica():
    wav,d,words,real=voice('VERIFICA',V['VERIFICA']);vs=4.0
    mk('QV',[quiz_h('Verifica','Verifica di sbarramento','10 domande · serve almeno l’80% · per continuare').replace('PAUSA DEL VIDEO · QUIZ','VERIFICA FINALE')],[0],vs+d+1.0,[(jing('quiz'),0.5,0),(wav,vs,0)])
def b_comp_intro(): mk('COMPINTRO',[bh('<div class="kk" style="top:430px">PER CASA</div><div class="bt" style="top:480px;font-size:150px">COMPITI</div>')],[0],3.5,[(jing('titolo'),0.2,0)])
def b_cover():
    wav,d,words,real=voice('A0_BENVENUTO',V['A0_BENVENUTO'])
    p=f'{W}/png/cov0.png';hp=f'{W}/g/h/cov0.html';open(hp,'w').write(cover_html(False));render([{'html':hp,'png':p}])
    tot=0.8+d+1.2;NF=frames(tot);seq_list([(0,p,0)],NF,f'{W}/au/COV_seq.txt');au=f'{W}/au/COV.wav';mix([(wav,0.8,0)],tot,au);scene_white('COVER1',f'{W}/au/COV_seq.txt',au,NF)
def b_argomenti():
    wav,d,words,real=voice('A0_ARGOMENTI',V['A0_ARGOMENTI']);vs=0.8
    T=[x+vs for x in find_times(words,['In questa lezione','Primo','Secondo','Terzo','Quarto'],d)]
    import g as G
    def h(lit):
        cs=''
        for i,(n,t,k) in enumerate(ARG):
            c='card'+(' lit' if i==lit else (' dim' if lit>=0 else ''))
            cs+=f'<div class="{c}"><b>{n}</b> · {t}</div>'
        return f'<html><head><meta charset="utf-8"><style>{G.CSS}</style></head><body>{G.logo()}<div class="rule"></div><div class="kick">IN QUESTA LEZIONE</div><div class="title">Gli argomenti</div><div class="bar" style="top:290px"></div><div class="cards" style="top:330px;width:1760px">{cs}</div><div class="fl"></div><div class="ft" style="left:80px">PSICOLOGIA</div><div class="ft" style="right:80px">Pagina 1</div></body></html>'
    jobs=[];ps=[]
    for i in range(-1,4):
        p=f'{W}/png/arg_{i}.png';hp=f'{W}/g/h/arg_{i}.html';open(hp,'w').write(h(i));jobs.append({'html':hp,'png':p});ps.append(p)
    render(jobs);tot=vs+d+1.2;NF=frames(tot)
    seq_list([(0,ps[0],0),(T[1],ps[1],6),(T[2],ps[2],6),(T[3],ps[3],6),(T[4],ps[4],6)],NF,f'{W}/au/ARG_seq.txt');au=f'{W}/au/ARG.wav';mix([(wav,vs,0)],tot,au);scene_white('ARGOMENTI',f'{W}/au/ARG_seq.txt',au,NF)
def b_compiti():
    wav,d,words,real=voice('COMPITI',V['COMPITI']);import json as J
    tp=f'{W}/vox/COMPITI_tempi.json'
    TT=J.load(open(tp)) if os.path.exists(tp) else [{'inizio_s':i*d/4,'fine_s':(i+1)*d/4} for i in range(4)]
    import g as G;vs=0.8
    def h(scr,lit,final):
        idx=[0,1] if scr==0 else [2,3];cs=''
        for i in idx:
            c='card'+(' lit' if i==lit else (' dim' if lit>=0 else ''))
            cs+=f'<div class="{c}" style="font-size:40px"><b>Compito {i+1}</b> · {H.escape(COMPITI[i])}</div>'
        ban='<div style="position:absolute;left:80px;top:910px;width:1760px;background:#FFF2C2;border:4px solid #FFE600;border-radius:20px;padding:18px;text-align:center;font-size:38px;font-weight:700">Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.</div>' if final else ''
        return f'<html><head><meta charset="utf-8"><style>{G.CSS}</style></head><body>{G.logo()}<div class="rule"></div><div class="kick">COMPITI</div><div class="title">I compiti del docente</div><div class="bar" style="top:290px"></div><div class="cards" style="top:320px;width:1760px">{cs}</div>{ban}<div class="fl"></div><div class="ft" style="left:80px">PSICOLOGIA</div></body></html>'
    spec=[(0,-1,False),(0,0,False),(0,1,False),(1,2,False),(1,3,False),(1,-1,True)]
    jobs=[];ps=[]
    for i,(a,b,c) in enumerate(spec):
        p=f'{W}/png/cp_{i}.png';hp=f'{W}/g/h/cp_{i}.html';open(hp,'w').write(h(a,b,c));jobs.append({'html':hp,'png':p});ps.append(p)
    render(jobs);tot=vs+d+1.5;NF=frames(tot)
    ts=[0,TT[0]['inizio_s']+vs,TT[1]['inizio_s']+vs,TT[2]['inizio_s']+vs,TT[3]['inizio_s']+vs,TT[3]['fine_s']+vs+0.2]
    kf=[(ts[i],ps[i],0 if i==0 else (15 if i==3 else 6)) for i in range(6)]
    seq_list(kf,NF,f'{W}/au/CP_seq.txt');au=f'{W}/au/CP.wav';mix([(wav,vs,0)],tot,au);scene_white('COMPITI',f'{W}/au/CP_seq.txt',au,NF)
def b_fixed(name,src,ss=None):
    out=f'{W}/sc/{name}.mkv'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-af','aresample=48000,aformat=channel_layouts=stereo','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',out],check=True)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='all':
        for k in range(1,5): b_titolo(k)
        for k,(t,s) in enumerate([('Il metodo di studio e la metacognizione','5 domande · serve almeno l’80%'),('Lo stile cognitivo','5 domande · serve almeno l’80%'),('Organizzare il tempo e facilitare lo studio','5 domande · serve almeno l’80%'),('Il supporto della tecnologia e della rete','5 domande · serve almeno l’80%')],1): b_quiz(f'Q{k}',f'Quiz {k}',t,s)
        for k in range(1,5): b_pill(k)
        b_gloss();b_rf();b_verifica();b_comp_intro();b_cover();b_argomenti();b_compiti()
        b_fixed('SIGLA','/tmp/w/sigla_psi.mp4');b_fixed('SIGLAFIN','/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
