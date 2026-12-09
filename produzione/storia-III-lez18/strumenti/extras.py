from lesson import *
import openpyxl, re
def il(t): return esc(t)
def sentences_of(nome):
    """frasi del testo della voce, tempi (ASR se c'e', altrimenti proporzionali) -> (p,d,[(testo_schermo,a,b)])"""
    p,d,txt,_=voce(nome);f,tm=tempi_frasi(nome,txt,d)
    return p,d,[(gloss(digits(x)),a,b) for x,(a,b) in zip(f,tm)]
def lista_unica(rend,kick,nome,out,png=None,size=40,bold_head=False,lead=0.7,chiudi=1.2,titolo_voce=None):
    """una sola voce, ogni frase e' una riga che si accende quando la voce la dice"""
    p,d,S=sentences_of(nome)
    items=[dict(id='k',html='<div class=k2>'+esc(kick)+'</div>',x=120,y=60,t_in=0.3,w=1700)];act=[]
    for k,(shown,a,b) in enumerate(S):
        h=esc(shown)
        if bold_head and ':' in shown:
            hd,rest=shown.split(':',1);h=f'<b>{esc(hd)}:</b>{esc(rest)}'
        items.append(dict(id=f'L{k}',html=f'<div class=line style="font-size:{size}px;padding:14px 36px 14px 66px"><span class=dot style="top:26px"></span>{h}</div>',x=120,y=0,w=1680,t_in=lead+a-0.15))
        act.append((f'L{k}',lead+a-0.15,lead+b+0.25))
    tot=lead+d+chiudi
    js=('var yy=150;for(var i=0;i<%d;i++){var e=document.getElementById("L"+i);e.style.top=yy+"px";yy+=e.offsetHeight+16;}'%len(S))
    h=dark_page(items,extra_js=act_js(act)).replace('function render(t){',f'function render(t){{{js}',1)
    if png: still(rend,h,tot,png)
    return run_scene(rend,h,tot,[(p,lead,0)],out)
def pillola_unica(rend,n,tit,nome,out,png=None):
    p,d,S=sentences_of(nome)
    # jingle repaso, poi la voce; il testo e' la voce stessa, riga per riga
    lead=3.6
    items=[dict(id='k',html='<div class=k2>Ripasso · '+esc(tit)+'</div>',x=120,y=60,t_in=0.3,w=1700)];act=[]
    for k,(shown,a,b) in enumerate(S):
        items.append(dict(id=f'L{k}',html=f'<div class=line style="font-size:40px;padding:14px 36px 14px 66px"><span class=dot style="top:26px"></span>{esc(shown)}</div>',x=120,y=0,w=1680,t_in=lead+a-0.15))
        act.append((f'L{k}',lead+a-0.15,lead+b+0.25))
    tot=lead+d+1.2
    js=('var yy=150;for(var i=0;i<%d;i++){var e=document.getElementById("L"+i);e.style.top=yy+"px";yy+=e.offsetHeight+16;}'%len(S))
    h=dark_page(items,extra_js=act_js(act)).replace('function render(t){',f'function render(t){{{js}',1)
    if png: still(rend,h,tot,png)
    return run_scene(rend,h,tot,[(JING['repaso'],0.1,0),(p,lead,0)],out)
def glossario(ctx):
    R_=ctx.rend
    for k,nome in enumerate(['GLOS1','GLOS2']):
        out=f'{OUTD}/p{ctx.part}_glos{k}.mkv';png=f'{SL}/glos{k}.png'
        if not os.path.exists(out): lista_unica(R_,f'Glossario · {k+1} di 2',nome,out,png=png,size=42,bold_head=True)
        ctx.add(out,'glossario',f'Glossario {k+1}/2',None,png=png,testo=f'Glossario · {k+1} di 2')
def ripasso_finale(ctx):
    R_=ctx.rend
    out=f'{OUTD}/p{ctx.part}_ripf0.mkv';png=f'{SL}/ripf0.png'
    if not os.path.exists(out): lista_unica(R_,'Ripasso finale · argomento per argomento','RIPF',out,png=png,size=38)
    ctx.add(out,'ripasso','Ripasso finale',None,png=png,testo='Ripasso finale')
def verifica(ctx):
    R_=ctx.rend
    wb=openpyxl.load_workbook('/home/user/w/mat/DOMANDE LEZIONE 18.xlsx');ws=wb.active
    qs=[]
    for r in ws.iter_rows(min_row=2,values_only=True):
        if r[0]: qs.append(dict(p=str(r[0]).strip(),a=str(r[1]).strip(),w=[str(x).strip() for x in r[2:5]],e=''))
    # refuso: una «à» finale incollata alla risposta corretta della domanda 1 («estiveà»)
    refusi=[('estiveà','estive'),('Siderius Nuncius','Sidereus Nuncius'),('Malleus maleficarum','Malleus Maleficarum')]
    for q in qs:
        for a_,b_ in refusi:
            q['p']=q['p'].replace(a_,b_);q['a']=q['a'].replace(a_,b_);q['w']=[x.replace(a_,b_) for x in q['w']]
        q['n']=''
    json.dump(qs,open(f'{W}/verifica.json','w'),ensure_ascii=False,indent=1);json.dump(refusi,open(f'{W}/verifica_refusi.json','w'))
    out=f'{OUTD}/p{ctx.part}_verifica.mkv';png=f'{SL}/verifica.png'
    if not os.path.exists(out):
        quiz_scene(R_,'Verifica di sbarramento','',qs,out,f'Per superare la verifica servono almeno {int(len(qs)*0.8)} risposte giuste su {len(qs)}.',png=png,think=14.0,reveal=4.0,seed=77)
    ctx.add(out,'verifica','Verifica di sbarramento',None,png=png,testo='Verifica di sbarramento')
def compiti(ctx):
    R_=ctx.rend
    out=f'{OUTD}/p{ctx.part}_compi_intro.mkv'
    if not os.path.exists(out):
        p,d,_,_=voce('COMPI')
        items=[dict(id='t',html='<div class=big style="font-size:140px">Compiti</div>',x=160,y=380,t_in=0.2),dict(id='b',html='<div style="width:300px;height:10px;background:#FFE600;border-radius:5px"></div>',x=160,y=600,t_in=0.7)]
        h=dark_page(items);still(R_,h,3.4,f'{SL}/compi_intro.png')
        run_scene(R_,h,3.6,[(JING['titolo'],0.0,-9),(p,0.5,0)],out)
    ctx.add(out,'compiti','Compiti · intro',None,png=f'{SL}/compi_intro.png',testo='Compiti')
    out=f'{OUTD}/p{ctx.part}_compiti.mkv';png=f'{SL}/compiti.png'
    q=json.load(open(f'{W}/compiti_prof.json'))
    p,d,txt,_=voce('COMPITI')
    f,tm=tempi_frasi('COMPITI',txt,d)
    cards=[f'<b>Compito {k+1}:</b> {esc(q[k])}' for k in range(4)]+['<b>Svolgi i compiti qui sotto e premi Consegna:</b> arrivano al docente nel tuo quaderno dei compiti.']
    items=[dict(id='k',html='<div class=k2>Compiti</div>',x=120,y=50,t_in=0.3,w=1700)];act=[];lead=0.8
    for i_,c_ in enumerate(cards):
        a_,b_=tm[min(i_,len(tm)-1)]
        items.append(dict(id=f'L{i_}',html=f'<div class=line style="font-size:36px;line-height:1.38;padding:12px 30px 12px 62px"><span class=dot style="top:24px"></span>{c_}</div>',x=120,y=0,w=1690,t_in=lead+a_-0.15))
        act.append((f'L{i_}',lead+a_-0.15,lead+b_+0.2))
    tot=lead+d+1.5
    js='var yy=110;for(var i=0;i<%d;i++){var e=document.getElementById("L"+i);e.style.top=yy+"px";yy+=e.offsetHeight+14;}'%len(cards)
    h=dark_page(items,extra_js=act_js(act)).replace('function render(t){',f'function render(t){{{js}',1)
    if not os.path.exists(out): still(R_,h,tot,png);run_scene(R_,h,tot,[(p,lead,0)],out)
    elif not os.path.exists(png): still(R_,h,tot,png)
    ctx.add(out,'compiti','Compiti',None,png=png,testo='Compiti')
def fine_parte(ctx,voce_nome,etichetta):
    R_=ctx.rend
    p,d,_,_=voce(voce_nome)
    out=f'{OUTD}/p{ctx.part}_fine.mkv';png=f'{SL}/fine{ctx.part}.png'
    if not os.path.exists(out):
        items=[dict(id='k',html='<div class=k2>Storia III</div>',x=160,y=330,t_in=0.4),dict(id='t',html=f'<div class=big style="width:1600px">{esc(etichetta)}</div>',x=160,y=395,t_in=0.7)]
        h=dark_page(items);still(R_,h,d+1,png);run_scene(R_,h,d+1.8,[(p,0.6,0)],out)
    ctx.add(out,'fine',etichetta,None,png=png,testo=etichetta)
