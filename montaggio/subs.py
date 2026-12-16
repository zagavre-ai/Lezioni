import json, re, difflib, unicodedata
from plan_prof import *
from kore import dur
import make_anim as MA
TL=json.load(open('out/timeline_frames.json'));ST={p['n']:p['start_f']/30 for p in TL}
cues=[]  # (t,word)
# vocabolario dalla dispensa
import subprocess
pdf=subprocess.run(['pdftotext','/work/lez05/Lezione.5.-.Made.in.Italy.pdf','-'],capture_output=True,text=True).stdout
vocab=sorted(set(re.findall(r"[\wÀ-ÿ'’]+",pdf)),key=str.lower)
low={v.lower():v for v in vocab}
def fix(w):
    m=re.match(r"^(\W*)([\wÀ-ÿ'’]+)(\W*)$",w)
    if not m:return w
    a,c,b=m.groups()
    if c.lower() in low or len(c)<5:return w
    cm=difflib.get_close_matches(c.lower(),list(low),1,0.82)
    return a+(low[cm[0]] if cm else c)+b
for k in range(0,7):
    A,B=CUTS[k],CUTS[k+1]
    if k==6:B=frame(1511.6)
    for t,w,_,e in W:
        if A<=t<B: cues.append((ST[f'PROF{k}']+newt(t)-newt(A),fix(w)))
def kore(piece,off,name):
    txt=MA.TX[name].split();j=json.load(open(f'/work/voc/{name}.json'));Wt=[]
    for s in j:
        for t,p in s['parole']:
            if p.startswith(' ') or not Wt:Wt.append(t)
    for i,w in enumerate(txt):cues.append((ST[piece]+off+Wt[min(len(Wt)-1,int(i/len(txt)*len(Wt)))],w))
kore('COP',0.8,'INTRO1');kore('ARGS',0.9,'INTRO_ARG');kore('GL',1.6,'GL1');kore('RF',1.6,'RF1');kore('FT',3.8,'VER_INTRO');kore('FIN',1.4,'FIN1')
for k in range(1,7):
    d=dur(f'AN{k}');kore(f'AP{k}',1.6,f'AN{k}');kore(f'AP{k}',1.6+d+0.8,'TORNA1')
    kore(f'P{k}',2.0,f'R{k}');kore(f'P{k}',2.0+dur(f'R{k}')+0.6,f'S{k}');kore(f'Q{k}',3.8,'QZ_INTRO')
cues.sort()
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return '%02d:%02d:%06.3f'%(h,m,s)
blocks=[];cur=[];
def flush():
    global cur
    if cur:blocks.append(cur);cur=[]
for i,(t,w) in enumerate(cues):
    if cur:
        txt=' '.join(x for _,x in cur)+' '+w
        gap=t-cur[-1][0]
        if len(txt)>80 or t-cur[0][0]>5.5 or gap>1.2 or (re.search(r'[.?!]$',cur[-1][1]) and len(txt)>35): flush()
    cur.append((t,w))
flush()
out=['WEBVTT\n']
for i,b in enumerate(blocks):
    a=b[0][0];e=min(b[-1][0]+0.7,blocks[i+1][0][0]-0.02) if i+1<len(blocks) else b[-1][0]+0.8
    e=max(e,a+1.0)
    txt=' '.join(x for _,x in b)
    if len(txt)>42:
        mid=txt.rfind(' ',0,len(txt)//2+8);txt=txt[:mid]+'\n'+txt[mid+1:]
    out.append(f'{ts(a)} --> {ts(e)}\n{txt}\n')
open('out/Laboratorio_enogastronomico_cucina_Lez5_Parte1_1080p.vtt','w').write('\n'.join(out))
print(len(blocks),'cue')
