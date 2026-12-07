from assemble import *
QV=json.load(open('/home/claude/w/quiz_vecchio.json'))
def _q(k,idx): return [QV[k]['items'][i] for i in idx]
QZ={1:_q('Q1',[1])+_q('Q2',[2])+_q('Q3',[0,1,4]),2:_q('Q4',[0,1,2,3,4]),3:_q('Q5',[1,2])+_q('Q6',[2])+_q('Q7',[1,4]),4:_q('Q8',[0,2])+_q('Q9',[0,2,3])}
MAPS_ARG={1:[],2:[],3:[],4:[]}   # il docente ha una sola mappa: e' la mappa finale; gli argomenti chiudono con la pillola
SCN={1:[f'SC1_{k}' for k in range(1,7)],2:[f'SC2_{k}' for k in range(1,5)],3:[f'SC3_{k}' for k in range(1,7)],4:[f'SC4_{k}' for k in range(1,6)]}
APFOTO={}
# taglio degli approfondimenti: dopo il segmento indicato (frase intera, pausa >= 0,6 s)
FORCE={'AP1_0':91,'AP1_1':110,'AP1_2':148,'AP1_3':181,'AP1_4':196,'AP1_5':231,'AP1_6':274,'AP1_7':307,
       'AP2_0':323,'AP2_1':332,
       'AP3_0':402,'AP3_1':436,'AP3_2':447,'AP3_3':512,'AP3_4':536,'AP3_5':566,'AP3_6':585,
       'AP4_0':661,'AP4_1':672,'AP4_2':700}
def ap_cuts(a,B):
    cuts=[]
    kept=set(B['sl'])
    for (v,t) in a['ap']:
        c=[i for i in B['sl'] if SEGS[i]['fine']>=t-0.01 and valid_cut(i)]
        i=FORCE[v];iv=[x for x in B['iv'] if x[0]<=SEGS[i]['fine']<=x[1]][0]
        to=min(SEGS[i]['fine']+0.35,iv[1])
        cuts.append((v,i,to,fr(o2c(B,to))))
    return cuts
def build_arg(ctx,a,quiz_think=9.0):
    n=a['n'];R_=ctx.rend;kick=f"Argomento {n} · {a['tit']}"
    # 1) scheda titolo
    out=f'{OUTD}/p{ctx.part}_titolo{n}.mkv'
    if not os.path.exists(out): titolo_scene(R_,n,a['tit'],out,png=f'{SL}/titolo{n}.png')
    ctx.add(out,'titolo',f'Argomento {n} · {a["tit"]}',n,png=f'{SL}/titolo{n}.png',testo=f'Argomento {n}: {a["tit"]}')
    # 2) pezzi del prof + approfondimenti
    B=snap(build(a));cam,aud=extract_arg(f'a{n}',B);wins,m=windows(R_,a)
    cuts=ap_cuts(a,B)
    pts={B['iv'][0][0],B['iv'][-1][1]}
    for c,s in a['cards']:
        if s is not None and pts and B['iv'][0][0]<s<B['iv'][-1][1]: pts.add(s)
    for k,x,y in a['photos']:
        for v in (x,y):
            if B['iv'][0][0]<v<B['iv'][-1][1]: pts.add(v)
    for v,i,to,c in cuts: pts.add(to)
    pts=sorted(pts);states=[]
    for p,q in zip(pts,pts[1:]):
        c0=fr(o2c(B,p));c1=fr(o2c(B,q))
        if c1-c0<1/30-1e-6: continue
        k=key_at(a,wins,(p+q)/2)
        if states and states[-1][2]==k: states[-1][1]=c1
        else: states.append([c0,c1,k])
    states[0][0]=0.0;states[-1][1]=fr(B['dur'])
    bounds=[0.0]+[c for _,_,_,c in cuts]+[fr(B['dur'])]
    for pi in range(len(bounds)-1):
        c0,c1=bounds[pi],bounds[pi+1]
        sts=[]
        for s0,s1,k in states:
            a0=max(s0,c0);a1=min(s1,c1)
            if a1-a0>=1/30-1e-6:
                png=f'{SL}/a{n}_{"_".join(map(str,k))}.png'
                pk=(n,k[0],k[1])
                if pk not in ctx.pagemap:
                    dp=f'{SL}/a{n}_win_{k[1]}_None.png' if k[0]=='win' else png
                    pg=ctx.dpage(dp,a['slide'] if k[0]=='win' else a['slide']+' · immagine',pk)
                    render_key(R_,a,wins,('win',k[1],None) if k[0]=='win' else k,pg,dp)
                pg=ctx.pagemap[pk]
                render_key(R_,a,wins,k,pg,png)
                sts.append((a0,a1,png))
        sts[0]=(c0,sts[0][1],sts[0][2]);sts[-1]=(sts[-1][0],c1,sts[-1][2])
        # tutte le card/foto distinte come pagine per la dispensa
        out=f'{OUTD}/p{ctx.part}_a{n}_{pi}.mkv'
        if not os.path.exists(out): make_piece(f'a{n}',cam,aud,c0,c1,sts,out)
        ctx.add(out,'prof',f'{a["tit"]} · docente ({pi+1})',n,anim=False)
        if pi<len(cuts):
            v=cuts[pi][0];out=f'{OUTD}/p{ctx.part}_{v}.mkv'
            png=f'{SL}/{v}.png';pg=ctx.dpage(png,f'Approfondimento · {a["tit"]}',(v,))
            if not os.path.exists(out): ap_scene(R_,v,f'Argomento {n} · Approfondimento',a['slide'],out,pg,APFOTO.get(v),png=png)
            ctx.add(out,'approfondimento',f'Approfondimento {v}',n)
    # 3) mappe
    for mk in MAPS_ARG[n]:
        out=f'{OUTD}/p{ctx.part}_{mk}.mkv';png=f'{SL}/{mk}.png'
        if not os.path.exists(out): build_map(R_,MAPS[mk],out,png)
        elif not os.path.exists(png): build_map(R_,MAPS[mk],None,png)
        ctx.add(out,'mappa',f'Mappa · {MAPS[mk]["kick"]}',n,png=png,testo=MAPS[mk]['kick'])
    # 4) pillola di ripasso
    out=f'{OUTD}/p{ctx.part}_pill{n}.mkv';png=f'{SL}/pill{n}.png'
    if not os.path.exists(out): pillola_scene(R_,n,a['tit'],f'PI{n}',SCN[n],out,png=png)
    ctx.add(out,'pillola',f'Ripasso · {a["tit"]}',n,png=png,testo=f'Ripasso · {a["tit"]}')
    # 5) quiz
    q=dict(items=QZ[n]);out=f'{OUTD}/p{ctx.part}_quiz{n}.mkv';png=f'{SL}/quiz{n}.png'
    if not os.path.exists(out): quiz_scene(R_,f'Quiz · {a["tit"]}','',q['items'],out,'Per continuare servono almeno 4 risposte giuste su 5.',png=png,think=quiz_think,seed=n)
    ctx.add(out,'quiz',f'Quiz · {a["tit"]}',n,png=png,testo=f'Quiz · {a["tit"]}')
Ctx.rerender=False
