import sys,time;sys.path.insert(0,'/home/user/w/code')
from extras import *
SIGLA='/home/user/Lezioni/kit/sigle/Sigla_Storia_15s.mp4';SIGF='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def sigla(ctx,fin=False):
    out=f'{OUTD}/sig{"f" if fin else "i"}.mkv'
    if not os.path.exists(out): to_clip(SIGF if fin else SIGLA,out)
    ctx.add(out,'sigla','Sigla finale' if fin else 'Sigla Storia',None,anim=True)
LIT=[(8.0,None),(63.6,2),(113.1,1),(126.8,3),(178.8,4)]
def intro_prof(ctx,args):
    R_=ctx.rend;a0=dict(segs=[(0,33)]);B=snap(build(a0));cam,aud=extract_arg('a0',B)
    tits=[a['tit'] for a in args]
    pngs={}
    pg=ctx.dpage(f'{SL}/intro_cop.png','Il Seicento, un secolo di crisi e trasformazioni',('intro','cop'))
    R_.load(intro_slide_html(tits,pg,mode='cover'));R_.shot(f'{SL}/intro_cop.png')
    pg2=ctx.dpage(f'{SL}/intro_arg_None.png','Argomenti della lezione',('intro','arg'))
    for lit in (None,2,1,3,4):
        f=f'{SL}/intro_arg_{lit}.png';R_.load(intro_slide_html(tits,pg2,lit=lit,mode='box'));R_.shot(f);pngs[lit]=f
    states=[(0.0,fr(o2c(B,LIT[0][0])),f'{SL}/intro_cop.png')]
    for k,(t,lit) in enumerate(LIT):
        t1=fr(o2c(B,LIT[k+1][0])) if k+1<len(LIT) else fr(B['dur'])
        t0=fr(o2c(B,t))
        if t1-t0>=1/30: states.append((t0,t1,pngs[lit]))
    out=f'{OUTD}/p{ctx.part}_intro.mkv'
    if not os.path.exists(out): make_piece('a0',cam,aud,0,fr(B['dur']),states,out)
    ctx.add(out,'prof','Introduzione del docente',0,anim=False)
def part1(r):
    ctx=Ctx(1,r);args=ARG
    sigla(ctx)
    out=f'{OUTD}/p1_cop.mkv';png=f'{SL}/cop1.png'
    if not os.path.exists(out): copertina_scene(r,1,[a['tit'] for a in args],out,png=png,voce_nome='BEN1')
    ctx.add(out,'copertina','Copertina',None,png=png,testo=TITOLO)
    intro_prof(ctx,args)
    for a in args: build_arg(ctx,a)
    glossario(ctx)
    ripasso_finale(ctx)
    verifica(ctx)
    fine_parte(ctx,'FIN1','Fine della lezione')
    sigla(ctx,True)
    compiti(ctx)
    return ctx
if __name__=='__main__':
    r=R();t0=time.time()
    ctx=part1(r)
    print('clips',len(ctx.clips),'durata clip',round(sum(c['dur'] for c in ctx.clips)/60,1),'min',time.time()-t0,flush=True)
    import pickle;pickle.dump(dict(clips=ctx.clips,timeline=ctx.timeline,dispensa=ctx.dispensa,page=ctx.page),open(f'{W}/ctx1.pkl','wb'))
    r.close()
