# -*- coding: utf-8 -*-
import json,re,sys
sys.path.insert(0,'/home/user/w/b')
from common import *
import slides
FIX=[(r'\bLewis[- ]Haus\b','Lévi-Strauss'),(r'\bLevi[- ]Strauss\b','Lévi-Strauss'),(r'\bGears\b','Geertz'),(r'\bKwait\b','Kwakiutl'),(r'\bpotrat\b','potlatch'),(r'\bTrobyand\b','Trobriand'),
 (r'\bKularing\b','Kula ring'),(r'\bStewart\b','Steward'),(r'\bMartial McLuhan\b','Marshall McLuhan'),(r'\bMarco Cogé\b','Marc Augé'),(r'\bMarco ha introdotto\b','Marc Augé ha introdotto'),(r'\bnon luogo di Marc Augé\b','non luogo di Marc Augé'),
 (r'\bBnabna\b','Bhabha'),(r"\bd'Escola\b",'Descola'),(r'\bGeorg Marcus\b','George Marcus'),(r'\btaitiani\b','tahitiani'),(r'\bTaylor\b','Tylor'),(r'\bFraser\b','Frazer'),(r'\bBronislaw\b','Bronisław'),
 (r'\bMontesquieu\b','Montesquieu'),(r'\bPhilippe d\'Escola\b','Philippe Descola'),(r'\bculturale\. culturale\b','culturale'),(r'\bTobryand\b','Trobriand')]
JUNK={'uh','yeah','hm','okay.','okay','um see.','um see','uh.'}
def fmt(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return '%02d:%02d:%06.3f'%(h,m,s)
def split_lines(txt,maxc=42):
    w=txt.split();L=[];cur=''
    for x in w:
        if len((cur+' '+x).strip())>maxc and cur: L.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur:L.append(cur)
    return L
def cue_blocks(words,t0=0):
    """words=[(t,w,end)] -> cues max 2 righe x 42"""
    out=[];cur=[];
    def flush():
        nonlocal cur
        if cur:
            txt=' '.join(w for _,w,_ in cur); out.append((cur[0][0],cur[-1][2],txt)); cur=[]
    for t,w,e in words:
        cand=' '.join([x[1] for x in cur]+[w])
        if cur and (len(cand)>84 or t-cur[0][0]>5.5 or (cur[-1][1][-1:] in '.?!' and t-cur[0][0]>2.0)): flush()
        cur.append((t,w,e))
    flush(); return out
def prof_cues(tl):
    st={n:t for n,t,d in tl}; d=json.load(open(W+'/tr.json')); cues=[]
    for a,lab in (('A0','D0'),('A1','D1'),('A2','D2'),('A3','D3')):
        s0,e0=slides.CLIPS[a]; base=st[lab]; words=[]
        for seg in d:
            if seg['inizio']<s0-0.5 or seg['fine']>e0+0.5: continue
            if seg['testo'].strip().lower() in JUNK: continue
            txt=seg['testo']
            for p,r in FIX: txt=re.sub(p,r,txt)
            ws=txt.split(); n=len(ws); dd=seg['fine']-seg['inizio']
            for i,w in enumerate(ws):
                ta=seg['inizio']+dd*i/n; te=seg['inizio']+dd*(i+1)/n
                words.append((base+ta-s0,w,base+te-s0))
        cues+=cue_blocks(words)
    return cues
def kore_cues(tl):
    st={n:t for n,t,d in tl}; K=json.load(open(OUT+'/kore_cues.json')); cues=[]
    for lab,(lead,segs,sts,d0) in K.items():
        base=st[lab]+lead
        for i,s in enumerate(segs):
            a=base+sts[i]; b=base+(sts[i+1] if i+1<len(segs) else d0)
            for k,ln in enumerate([s]):  # un cue per segmento, diviso a righe
                cues.append((a,max(a+0.8,b-0.05),s))
    return cues
def write_vtt(tl,out):
    cues=sorted(prof_cues(tl)+kore_cues(tl),key=lambda c:c[0])
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for a,b,t in cues:
            L=split_lines(t.strip()); 
            f.write('%s --> %s\n%s\n\n'%(fmt(a),fmt(b),'\n'.join(L[:2]) if len(L)<=2 else '\n'.join(L[:2])+' '+' '.join(L[2:])))
    return len(cues)
