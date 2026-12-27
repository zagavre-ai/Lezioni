# -*- coding: utf-8 -*-
import sys,os,json,random
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
from dark import *
import plan as P, quizdata as QD
OUT=f'{LAV}/out'; os.makedirs(f'{OUT}/png',exist_ok=True)
SND=f'{KIT}/suoni'
def pagine():
    plan,_=P.assign(); pg=1; tab={}
    for p in plan:
        if p['kind']=='PROF':
            G=P.group(p['units']) if p['units'] else []
            n=max(len(G),1)
        else: n=p['pages']
        tab[p['name']]=pg; pg+=n
    for nm,n in [('G',1),('Z',1),('V',9),('CI',1),('K',5)]:
        tab[nm]=pg; pg+=n
    return tab
def fg_png(sh,body,out):
    sh.png(body,out,css=CSSD,transparent=True)
def t_card(sh,n,title,page):
    body=f'<div class="k">ARGOMENTO</div><div style="position:absolute;left:90px;top:330px;width:1250px"><div class="h1" style="font-size:96px">{esc(title)}</div><div style="width:260px;height:10px;background:#FFE600;margin-top:34px;border-radius:5px"></div></div><div class="foot">{esc(MATERIA)} · Pagina {page}</div>'
    f=f'{OUT}/png/T{n}.png'; fg_png(sh,body,f); return f
def make_T(sh,n,title,page,force=False):
    nm=f'T{n}'; mp4=f'{OUT}/{nm}.mp4'
    if os.path.exists(mp4+'.ok') and not force: return
    f=t_card(sh,n,title,page); total=5.0
    comp=CompD([(0.0,f)],total,xf=0.2,fade_in=0.4,fade_out=0.35)
    run_dark(comp,mp4,log=f'{OUT}/{nm}.log')
    mix_audio(f'{OUT}/{nm}.wav',total,[(f'{SND}/titolo.wav',0.0,0.9)],bed=True,bedgain=0.012)
    json.dump(dict(total=total,pages=[f],t_title=title),open(f'{OUT}/{nm}.json','w')); open(mp4+'.ok','w').write('1')
LET='ABCD'
def q_card(sh,label,k,n,item,page,pos,out):
    opts=list(item['w']); opts.insert(pos,item['a'])
    ob=''.join(f'<div style="position:relative;width:800px;min-height:128px;padding:22px 26px 22px 100px;border-radius:18px;background:rgba(255,255,255,.10);border:2px solid rgba(255,255,255,.38);font:600 33px/1.25 FigS;color:#fff;display:flex;align-items:center"><div style="position:absolute;left:24px;top:50%;margin-top:-26px;width:52px;height:52px;border-radius:50%;background:#FFE600;color:#0B1530;font:800 30px/52px Bri;text-align:center">{LET[i]}</div>{esc(t)}</div>' for i,t in enumerate(opts))
    body=(f'<div class="k">{esc(label)}</div><div class="sub" style="position:absolute;left:90px;top:104px;font-size:26px">Per continuare serve almeno l’80% di risposte giuste</div>'
          f'<div style="position:absolute;left:90px;top:170px;font:700 24px FigB;color:#9FB6E3;letter-spacing:.1em">DOMANDA {k} DI {n}</div>'
          f'<div style="position:absolute;left:90px;top:214px;width:1700px;font:800 56px/1.15 Bri;color:#fff">{esc(item["p"])}</div>'
          f'<div style="position:absolute;left:90px;top:520px;width:1740px;display:grid;grid-template-columns:830px 830px;gap:26px 30px">{ob}</div>'
          f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>')
    fg_png(sh,body,out); return opts.index(item['a'])
def make_Q(sh,name,label,items,page0,per=13.0,force=False):
    mp4=f'{OUT}/{name}.mp4'
    if os.path.exists(mp4+'.ok') and not force: return
    states=[];ans=[];pages=[]
    for k,it in enumerate(items,1):
        f=f'{OUT}/png/{name}_{k}.png'; pos=(k*3+len(name))%4
        a=q_card(sh,label,k,len(items),it,page0+k-1,pos,f); states.append((k*0+ (k-1)*per,f)); ans.append(a); pages.append(f)
    total=per*len(items)
    comp=CompD(states,total,xf=0.25,fade_in=0.35,fade_out=0.35)
    run_dark(comp,mp4,log=f'{OUT}/{name}.log')
    mix_audio(f'{OUT}/{name}.wav',total,[(f'{SND}/quiz.wav',0.5,0.9)],bed=True,bedgain=0.012)
    json.dump(dict(total=total,pages=pages,per=per,pos=ans),open(f'{OUT}/{name}.json','w')); open(mp4+'.ok','w').write('1')
def make_CI(sh,page,force=False):
    mp4=f'{OUT}/CI.mp4'
    if os.path.exists(mp4+'.ok') and not force: return
    body=f'<div class="k">DA SVOLGERE</div><div style="position:absolute;left:90px;top:400px"><div class="h1" style="font-size:120px">Compiti</div><div style="width:260px;height:10px;background:#FFE600;margin-top:30px;border-radius:5px"></div></div><div class="foot">{esc(MATERIA)} · Pagina {page}</div>'
    f=f'{OUT}/png/CI.png'; fg_png(sh,body,f); total=3.5
    run_dark(CompD([(0.0,f)],total,fade_in=0.3,fade_out=0.3),mp4,log=f'{OUT}/CI.log')
    mix_audio(f'{OUT}/CI.wav',total,[(f'{SND}/titolo.wav',0.0,0.9)],bed=True,bedgain=0.012)
    json.dump(dict(total=total,pages=[f]),open(f'{OUT}/CI.json','w')); open(mp4+'.ok','w').write('1')
if __name__=='__main__':
    tab=pagine(); json.dump(tab,open(f'{OUT}/tab_pagine.json','w'),indent=1)
    sh=Shot(); sh.css=''
    for A in P.ARGS:
        n=A['n']; make_T(sh,n,A['titolo'],tab['T%d'%n])
        key='Q%d'%n; ttl,items=QD.QUIZ[key]
        make_Q(sh,key,ttl.upper().replace('QUIZ','QUIZ').split(' · ')[0]+' · METTITI ALLA PROVA',items,tab[key])
        print('ok',n,flush=True)
    make_Q(sh,'V','VERIFICA FINALE · METTITI ALLA PROVA',QD.verifica(),tab['V'])
    make_CI(sh,tab['CI'])
    sh.close()
