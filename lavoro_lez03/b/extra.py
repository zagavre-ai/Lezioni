# extra.py PARTE : timeline, vtt, scheda, quiz json, dispensa  (dopo la codifica finale; lista.txt in pN)
import sys,re,json,subprocess,os,textwrap
sys.path.insert(0,'/home/user/work/b'); sys.path.insert(0,'/home/user/work/figs')
PART=int(sys.argv[1]); W='/home/user/work/'; PI=W+f'p{PART}/'; TOP={1:range(1,7),2:range(7,12),3:range(12,16)}[PART]
import extra1 as e
e.PI=PI; e.P=re.findall(r"file '(.+)'",open(PI+'lista.txt').read())
from prof import keep,Map,RANGE,segs
from contenuti import *
tl,tot=e.timeline()
out=[]
for n,t,l in tl:
    mm=re.match(r'^(TIT|PROF|AN|PIL|QUIZ)(\d+)$',n)
    if mm: n={'TIT':'T','PROF':'D','AN':'AN','PIL':'P','QUIZ':'Q'}[mm.group(1)]+mm.group(2)
    out.append([n,t,l])
tl=out; json.dump(tl,open(PI+f'timeline_Parte{PART}.json','w')); print(round(tot/60,2),'min')
# vtt
st={n:t for n,t,l in tl}; lines=['WEBVTT\n']; ts=lambda s:'%02d:%02d:%06.3f'%(s//3600,(s%3600)//60,s%60)
FIX=e.FIX+[("l'sagome","le sagome"),('paromontura','paramontura'),('baschina simmetrica','baschina asimmetrica'),('trascico','strascico'),('Maxi Volan','maxi volant'),('maxi volante','maxi volant'),('cuscitura','cucitura'),('cusciture','cuciture')]
for n in TOP:
    base=st[f'D{n}']; M=Map(keep(n)); a,b=RANGE[n]; ww=[]
    for i in range(a,b+1):
        for t,w in segs[i]['parole']:
            if w.startswith(' ') or not ww: ww.append([t,w.strip()])
            else: ww[-1][1]+=w
    blk=[];cur=[]
    for t,w in ww:
        txt=' '.join(x[1] for x in cur+[[t,w]])
        if cur and (len(txt)>80 or t-cur[0][0]>5.5): blk.append(cur); cur=[]
        cur.append([t,w])
        if w.endswith(('.','?','!',':')) and len(cur)>3: blk.append(cur); cur=[]
    if cur: blk.append(cur)
    for k,c in enumerate(blk):
        s0=base+M(c[0][0]); s1=base+M(blk[k+1][0][0]) if k+1<len(blk) else s0+min(5,max(1.5,len(c)*0.4))
        s1=min(s1,s0+6.5)
        if s1-s0<0.8: s1=s0+0.8
        text=' '.join(x[1] for x in c)
        for a_,b_ in FIX: text=text.replace(a_,b_)
        w_=text.split(); l1='';l2=''
        for x in w_:
            if len((l1+' '+x).strip())<=42 and not l2: l1=(l1+' '+x).strip()
            else: l2=(l2+' '+x).strip()
        lines.append(f'{ts(s0)} --> {ts(s1)}\n{l1}'+(f'\n{l2}' if l2 else '')+'\n')
open(PI+f'Laboratori_Lez3_Parte{PART}.vtt','w').write('\n'.join(lines))
print('vtt',len(lines))
