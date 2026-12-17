import json,re,difflib,sys
from lib import *
import prof
S=prof.S;PI=json.load(open(W+'/pieces.json'));PL={p['id']:p for p in json.load(open(W+'/plan.json'))}
voc=set(re.findall(r"[a-zà-ú']{4,}",open(W+'/../w/pdf.txt').read().lower()))
cache={}
def fix(w):
    m=re.match(r"^(\W*)([\w'’]+)(\W*)$",w)
    if not m:return w
    a,b,c=m.groups();l=b.lower()
    if len(l)<5 or l in voc:return w
    if l not in cache:
        r=difflib.get_close_matches(l,list(voc),1,0.84);cache[l]=r[0] if r else None
    r=cache[l]
    if not r:return w
    r=r.capitalize() if b[0].isupper() else r
    return a+r+c
def words(i):
    s=S[i];ws=[]
    for t,w in s['parole']:
        if w.startswith(' ') or not ws:ws.append([t,w.strip()])
        else:ws[-1][1]+=w
    tw=s['testo'].split()
    if len(tw)!=len(ws):
        n=len(ws);return [[ws[min(n-1,int(k*n/len(tw)))][0],fix(x)] for k,x in enumerate(tw)]
    return [[ws[k][0],fix(tw[k])] for k in range(len(tw))]
def blocks(tl):
    out=[];start={n:t for n,t,d in tl}
    for pid in PI:
        if pid not in start:continue
        R=PI[pid]['R'];off=start[pid];p=PL[pid]
        for i in range(p['seg0'],p['seg1']+1):
            ws=words(i);cur=[]
            def flush(cur,end):
                if not cur:return
                t0=off+prof.lmap(R,cur[0][0]);t1=off+prof.lmap(R,end)
                tx=' '.join(w for _,w in cur);L=[];l=''
                for w in tx.split():
                    if len(l)+len(w)+1>42 and l:L.append(l);l=w
                    else:l=(l+' '+w).strip()
                L.append(l);out.append((t0,max(t1,t0+0.6),'\n'.join(L)))
            for k,(t,w) in enumerate(ws):
                if cur and (len(' '.join(x for _,x in cur))+len(w)>78 or t-cur[0][0]>5.5):
                    flush(cur,t);cur=[]
                cur.append([t,w])
                if w[-1] in '.?!' and len(cur)>3:
                    flush(cur,ws[k+1][0] if k+1<len(ws) else S[i]['fine']);cur=[]
            flush(cur,S[i]['fine'])
    out.sort();res=[]
    for k,(a,b,t) in enumerate(out):
        if k+1<len(out):b=min(b,out[k+1][0]-0.02)
        res.append((a,b,t))
    return res
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h:02d}:{m:02d}:{s:06.3f}'.replace('.',',').replace(',','.')
def write(tl,out):
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for k,(a,b,t) in enumerate(blocks(tl)):f.write(f'{k+1}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
if __name__=='__main__':
    tl=json.load(open(W+f'/tl{sys.argv[1]}.json'))['tl'];write(tl,sys.argv[2])
