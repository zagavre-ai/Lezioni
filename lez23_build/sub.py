import json, re, textwrap
import content as C
from lib import *
import bk
T=json.load(open('timeline_raw.json')); ST=T['starts']
FIX=[(r"Hard Baker|Howard Baker","Howard Becker"),(r"\bBaker\b","Becker"),(r"\bBenfield\b|\bBanfield\b","Banfield"),(r"\bBecker\b","Becker"),
 (r"Rosendahl|Rosental","Rosenthal"),(r"Oxcool|Oak ?school","Oak School"),(r"Pig ?mall?ione|Pic ?mallione|Pig Mallione","Pigmalione"),
 (r"fam[i]?llismo morale|femminismo morale|faminismo morale|famillismo morale|femminismo|faminismo|famillismo","familismo amorale"),
 (r"Chiomonte|Chiaromonte","Chiaromonte"),(r"Leonor","Lenore"),(r"\bsquares\b","«squares»"),(r"millenovecentocinquantotto","1958"),
 (r"millenovecentento","1958"),(r"Yves Lenoir|Ive Lenoir","Yves Lenoir"),(r"Sicego","Chicago"),(r"Jacobson","Jacobson"),(r"Marsha|marsha","Marshall"),(r"profezia che si autodempie|profezia che si autempie","profezia che si autoadempie")]
def fix(s):
    for a,b in FIX: s=re.sub(a,b,s)
    s=re.sub(r"\b(Um|Uh|То)\b[ ,.]*","",s)
    return s.strip()
def ts(t):
    h=int(t//3600);m=int(t%3600//60);return f"{h:02d}:{m:02d}:{t%60:06.3f}"
S=json.load(open('/home/user/work/tr/l23.json'))
B=[]  # (t0,t1,text)
def split(txt,t0,t1):
    w=txt.split();lines=[];cur=''
    for x in w:
        if len((cur+' '+x).strip())>42: lines.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur: lines.append(cur)
    blocks=[lines[i:i+2] for i in range(0,len(lines),2)];tot=sum(len(' '.join(b)) for b in blocks);t=t0
    for b in blocks:
        d=(t1-t0)*len(' '.join(b))/tot;B.append((t,t+d-0.05,'\n'.join(b)));t+=d
for key in ['P0','A1','A2','A3','A4']:
    j=json.load(open(f'clips/{key}.json'))
    def tm(t):
        for s,e,o in j['segs']:
            if t<=e+1e-6: return o+max(0,t-s)
        return j['acc']
    for sg in S:
        if sg['inizio']>=j['segs'][0][0]-0.05 and sg['fine']<=j['segs'][-1][1]+0.2:
            tx=fix(sg['testo'])
            if len(tx)>2: split(tx,ST[key]+tm(sg['inizio']),ST[key]+tm(sg['fine']))
for n,jb in bk.jobs and {j['name']:j for j in bk.jobs}.items():
    if jb.get('voice') and os.path.exists(f"vn/{jb['voice'][0]}.wav"):
        vn,off=jb['voice']
        for a,b,x in cues(vn):
            split(bk.disp(x),ST[n]+off+a,ST[n]+off+b)
B.sort()
out=['WEBVTT','']
for i,(a,b,x) in enumerate(B):
    if i+1<len(B): b=min(b,B[i+1][0]-0.02)
    out+= [str(i+1),f"{ts(a)} --> {ts(max(b,a+0.4))}",x,'']
open('out/Scienze_umane_Lez23_Parte1_1080p.vtt','w').write('\n'.join(out))
print(len(B),'blocchi')
