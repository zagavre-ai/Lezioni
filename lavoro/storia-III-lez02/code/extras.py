from lesson import *
import openpyxl, re
def il(t): return esc(t)
# ---------- glossario (due schermate da 4 termini) ----------
GLOS=['LG1','LG2','LG3','LG4','LG5','LG6','LG7','LG8']
def glossario(ctx,n_prefix):
    R_=ctx.rend
    rows=[]
    for nome in GLOS:
        txt=TESTI[nome]
        term,defn=txt.split(': ',1)
        rows.append((f'<b>{esc(term)}:</b> {esc(defn)}',nome))
    for k,(sub,intro) in enumerate([(rows[:4],'LG0'),(rows[4:],None)]):
        out=f'{OUTD}/p{ctx.part}_glos{k}.mkv';png=f'{SL}/glos{k}.png'
        if not os.path.exists(out): lista_scene(R_,f'Glossario · {k+1} di 2',intro,sub,out,png=png,size=42)
        ctx.add(out,'glossario',f'Glossario {k+1}/2',None,png=png,testo=f'Glossario · {k+1} di 2')
RIP=[("Argomento 1 · Nell'anno Mille monasteri, abbazie e diocesi sono ricchi centri di potere. L'alto clero è senza vocazione e i tre mali sono simonia, concubinato e nicolaismo.",'RP1'),
     ("Argomento 2 · Cluny, i cistercensi e i certosini vogliono purificare la Chiesa; la pataria chiede dal basso una Chiesa pulita.",'RP2'),
     ("Argomento 3 · Niccolò II, lo Scisma d'Oriente (1054), il Dictatus papae di Gregorio VII (1075), Canossa (1077) e il Concordato di Worms (1122).",'RP3'),
     ("Argomento 4 · Dal Ducato di Normandia alla conquista dell'Inghilterra (1066), fino al Regno di Sicilia di Ruggero II (1130).",'RP4')]
def ripasso_finale(ctx):
    R_=ctx.rend
    for k,(sub,intro) in enumerate([(RIP[:2],'RFA'),(RIP[2:],None)]):
        out=f'{OUTD}/p{ctx.part}_ripf{k}.mkv';png=f'{SL}/ripf{k}.png'
        if not os.path.exists(out): lista_scene(R_,f'Ripasso finale · {k+1} di 2',intro,[(il(t),v) for t,v in sub],out,png=png,size=38)
        ctx.add(out,'ripasso',f'Ripasso finale {k+1}/2',None,png=png,testo=f'Ripasso finale · {k+1} di 2')
def mappa_finale(ctx):
    """la mappa del docente (unica), costruita ramo per ramo con la voce, ferma 4 s alla fine"""
    out=f'{OUTD}/p{ctx.part}_mapfin.mkv';png=f'{SL}/MP.png'
    if not os.path.exists(out): build_map(ctx.rend,MAPS['MP'],out,png)
    elif not os.path.exists(png): build_map(ctx.rend,MAPS['MP'],None,png)
    ctx.add(out,'mappa',"Mappa finale della lezione",None,png=png,testo='Mappa finale della lezione: '+MAPS['MP']['q'])
def verifica(ctx):
    R_=ctx.rend
    wb=openpyxl.load_workbook('/home/claude/w/src/DOMANDE.xlsx');ws=wb.active
    qs=[]
    for r in ws.iter_rows(min_row=2,values_only=True):
        if r[0]: qs.append(dict(p=str(r[0]).strip(),a=str(r[1]).strip(),w=[str(x).strip() for x in r[2:5]],e=''))
    FIXV=[("L'altavilla","L'Altavilla"),('Il cistercismo','Il cistercensismo')][:1]
    SIG=[]
    refusi=[]
    for q in qs:
        allt=q['p']+' '+q['a']+' '+' '.join(q['w'])
        for a_,b_ in FIXV:
            if a_ in allt:
                refusi.append((a_,b_)); q['p']=q['p'].replace(a_,b_);q['a']=q['a'].replace(a_,b_);q['w']=[x.replace(a_,b_) for x in q['w']]
        allt=q['p']+' '+q['a']+' '+' '.join(q['w'])
        q['n']='Sigle: '+'; '.join(v for k,v in SIG if re.search(r'\b'+k+r'\b',allt)) if any(re.search(r'\b'+k+r'\b',allt) for k,_ in SIG) else ''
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
    tp=json.load(open(f'{W}/vox/COMPITI_tempi.json'))
    tm=[(x['inizio_s'],x['fine_s']) for x in tp[:4]]
    # ultima riga («Svolgi i compiti…»): dalla parola «Svolgi» nella trascrizione della voce, altrimenti ultimi 6 s
    ta=0
    try:
        ja=json.load(open(f'{W}/voci_asr/COMPITI.json'));off=ja['ts'][0]-0.08
        acc='';
        for t_,x_ in zip(ja['ts'],ja['tokens']):
            acc+=x_
            if 'svolgi' in acc.lower().replace('▁',''):
                ta=max(tm[3][0]+8,t_-off);break
    except Exception: pass
    if not ta: ta=max(tm[3][0]+8,tm[3][1]-6)
    tm[3]=(tm[3][0],ta-0.1);tm.append((ta,d))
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
def spiegone(ctx):
    """ripasso animato (voce Kore) di tutta la Parte precedente: immagine del docente e schermate"""
    R_=ctx.rend
    # 0) apertura
    out=f'{OUTD}/p{ctx.part}_spieg0.mkv';png=f'{SL}/spieg0.png'
    p,d,_,_=voce('SP_0')
    if not os.path.exists(out):
        items=[dict(id='k',html='<div class=k2>Storia III</div>',x=160,y=330,t_in=0.4),dict(id='t',html='<div class=big style="width:1600px">Ripasso della prima parte</div>',x=160,y=395,t_in=0.7)]
        h=dark_page(items);still(R_,h,d+1,png);run_scene(R_,h,d+1.2,[(p,0.5,0)],out)
    ctx.add(out,'spiegone','Spiegone · apertura',None,png=png,testo='Ripasso della prima parte')
    # 1) argomento 1 con la ricostruzione del monastero
    out=f'{OUTD}/p{ctx.part}_spieg1.mkv';png=f'{SL}/spieg1.png';p,d,_,_=voce('SP_1')
    if not os.path.exists(out):
        ph=[(img_uri('monastero'),)+img_size('monastero')]
        R_.load(slide_html('Ripasso · Argomento 1',ARG[0]['slide'],None,None,None,0,photos=ph,cap=CAP['monastero'],prof=False).replace('Pagina 0','').replace('<div class=pag>','<div class=pag style="display:none">'))
        R_.shot(png)
        T=d+1.4;v=out+'.v.mp4'
        sh(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',png,'-t',f'{fr(T):.3f}','-vf','scale=1920:1080,format=yuv420p','-r','30','-c:v','libx264','-preset','veryfast','-crf','14',v])
        T2=dur(v);a=out+'.a.wav';mix([(p,0.6,0)],T2,a);mux(v,a,out,T2);os.remove(v);os.remove(a)
    ctx.add(out,'spiegone','Spiegone · argomento 1',None,png=png,testo='Ripasso · argomento 1 · '+CAP['monastero'].replace('**',''))
    # 2) argomento 2: righe che si accendono con la voce
    out=f'{OUTD}/p{ctx.part}_spieg2.mkv';png=f'{SL}/spieg2.png'
    rows=[(il(gloss(digits(TESTI[f'SP2_{k}']))),f'SP2_{k}') for k in range(1,5)]
    if not os.path.exists(out): lista_scene(R_,'Ripasso · Argomento 2 · I movimenti di riforma','SP2_0',rows,out,png=png,size=42)
    ctx.add(out,'spiegone','Spiegone · argomento 2',None,png=png,testo='Ripasso · argomento 2')
def fine_parte(ctx,voce_nome,etichetta):
    R_=ctx.rend
    p,d,_,_=voce(voce_nome)
    out=f'{OUTD}/p{ctx.part}_fine.mkv';png=f'{SL}/fine{ctx.part}.png'
    if not os.path.exists(out):
        items=[dict(id='k',html=f'<div class=k2>Storia III</div>',x=160,y=330,t_in=0.4),dict(id='t',html=f'<div class=big style="width:1600px">{esc(etichetta)}</div>',x=160,y=395,t_in=0.7)]
        h=dark_page(items);still(R_,h,d+1,png);run_scene(R_,h,d+1.8,[(p,0.6,0)],out)
    ctx.add(out,'fine',etichetta,None,png=png,testo=etichetta)
