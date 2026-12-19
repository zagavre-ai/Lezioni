# -*- coding: utf-8 -*-
import sys, glob
from assemble import *
import openpyxl
from reportlab.pdfgen import canvas as rl
from reportlab.lib.utils import ImageReader
R='/tmp/w/work/consegna/'; os.makedirs(R,exist_ok=True)
TAG='Psicologia_Lez13_Parte1_1080p'
def vtt_ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return '%02d:%02d:%06.3f'%(h,m,s)
FIX=[('Eda Smith','Adam Smith'),('Adam Smit ','Adam Smith '),('Touven','Touraine'),('tellorismo','taylorismo'),('telorismo','taylorismo'),('Taylorismo','taylorismo'),('Fordismo','fordismo')]
def clean(t):
    for a,b in FIX: t=t.replace(a,b)
    t=re.sub(r'\b(Uh|Um|Ehm|uh|um)\b[,.]?\s*','',t).strip(); return t
def cues_split(text,t0,t1):
    words=text.split(); out=[];cur=[]
    for w in words:
        cur.append(w)
        if len(' '.join(cur))>=80: out.append(' '.join(cur));cur=[]
    if cur: out.append(' '.join(cur))
    n=len(out); tot=sum(len(x) for x in out); res=[];t=t0
    for x in out:
        d=(t1-t0)*len(x)/tot; res.append((t,t+d,x)); t+=d
    return res
def lines2(x):
    if len(x)<=44: return x
    w=x.split(); best=None
    for i in range(1,len(w)):
        a=' '.join(w[:i]);b=' '.join(w[i:]); sc=abs(len(a)-len(b))
        if best is None or sc<best[0]: best=(sc,a,b)
    return best[1]+'\n'+best[2]
def make_vtt(tl):
    cues=[]; asr=json.load(open(WD+'trasc.json'))
    clipt={c['nome']:c for c in tl}
    keys={'Introduzione del docente':'INTRO'}
    for k in (1,2,3,4): keys['Argomento %d · docente'%k]='A%d'%k
    for nome,key in keys.items():
        c=clipt[nome]; t0s,t1s=spec.PIECES[key]; t0=t0s-0.25; t1=t1s+0.3
        r,_=kept_ranges(t0,t1); m=mapper(r)
        for s in asr:
            if s['inizio']>=t0 and s['fine']<=t1+0.5 and clean(s['testo']):
                a=c['t0']+m(max(s['inizio'],t0)); b=c['t0']+m(min(s['fine'],t1))
                if b-a<0.3: continue
                cues+=cues_split(clean(s['testo']),a,b)
    voc=[('Copertina','INTRO_BENV',HEAD_OFF),('Di cosa parliamo','ARGOMENTI',HEAD_OFF),('Glossario','GLOSSARIO',HEAD_OFF),('Ripasso finale','RIPASSO',HEAD_OFF),('Compiti del docente','COMPITI',HEAD_OFF),('Compiti · consegna','COMPITI_FINE',HEAD_OFF)]
    for k in (1,2,3,4):
        voc+= [('Argomento %d · approfondimento'%k,'A%d_APPROF'%k,HEAD_OFF),('Argomento %d · mappa'%k,'A%d_MAPPA'%k,HEAD_OFF),('Argomento %d · ripasso'%k,'A%d_PILLOLA'%k,max(0.5+dur(snd('repaso'))-0.6,2.9))]
    for nome,vn,off in voc:
        c=clipt[nome]; S=sents(vn) if vn!='COMPITI' else [x for x in re.split(r'(?<=\?)\s+',VT['COMPITI'].strip()) if x]
        ts,d=unit_times(vn,S)
        for i,s in enumerate(S):
            a=c['t0']+off+ts[i]; b=c['t0']+off+(ts[i+1] if i+1<len(S) else d)
            cues+=cues_split(s,a,b)
    cues.sort()
    # niente sovrapposizioni
    for i in range(len(cues)-1):
        if cues[i][1]>cues[i+1][0]: cues[i]=(cues[i][0],cues[i+1][0]-0.02,cues[i][2])
    with open(R+TAG[:-6]+'.vtt','w') as f:
        f.write('WEBVTT\n\n')
        for a,b,x in cues: f.write('%s --> %s\n%s\n\n'%(vtt_ts(a),vtt_ts(b),lines2(x)))
    return len(cues)
def quiz_json():
    Q={}
    for k in (1,2,3,4):
        Q['Q%d'%k]={'title':'Quiz %d · %s'%(k,spec.ARGS_TITOLO[k-1]),'items':[{'p':p,'a':a,'w':w,'ref':'Dal materiale del docente.'} for p,a,w in spec.QUIZ[k]]}
    return Q
def verifica_json():
    ws=openpyxl.load_workbook('/tmp/w/mat/DOMANDE LEZIONE 13.xlsx').active; it=[]
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if r[0]: it.append({'p':r[0],'a':r[1],'w':[x for x in r[2:5] if x]})
    return {'title':'Verifica di sbarramento · %s'%spec.TITOLO,'soglia':0.8,'items':it}
def main_post():
    tl=json.load(open(WD+'timeline_clips.json')); T={c['nome']:c for c in tl}
    d=dur(WD+'finale.mp4')
    n=make_vtt(tl); print('cue',n)
    Q=quiz_json(); V=verifica_json()
    json.dump(Q,open(R+'quiz_argomenti.json','w'),ensure_ascii=False,indent=1); json.dump(V,open(R+'verifica_finale.json','w'),ensure_ascii=False,indent=1)
    json.dump({'titolo':spec.TITOLO,'esercizi':[{'testo':t} for t in spec.COMPITI]},open(R+'compiti.json','w'),ensure_ascii=False,indent=1)
    arg=[{'n':k,'titolo':spec.ARGS_TITOLO[k-1],'inizio_s':T['Argomento %d · titolo'%k]['t0'],'quiz_s':T['Argomento %d · quiz'%k]['t0']} for k in (1,2,3,4)]
    t_ver=T['Verifica di sbarramento']['t0']; t_comp=T['Compiti']['t0']
    sch={'materia':'Psicologia','titolo':'Psicologia · %s'%spec.TITOLO,'durata_s':round(d,2),'argomenti':arg,'quiz':Q,'t_verifica':t_ver,'t_compiti':t_comp,'verifica':V}
    json.dump(sch,open(R+'scheda_pubblicazione_Parte1.json','w'),ensure_ascii=False,indent=1)
    # timeline in formato storico [nome,t,durata] + dettaglio
    old=[]
    for c in tl:
        old.append(['%s'%c['nome'],c['t0'],round(c['t1']-c['t0'],3)])
    json.dump({'clip':tl,'t_verifica':t_ver,'t_compiti':t_comp,'quiz':{'Q%d'%k:T['Argomento %d · quiz'%k]['t0'] for k in (1,2,3,4)},'durata_s':round(d,2)},open(R+'timeline_Parte1.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': main_post()
