import os,sys,json,subprocess,shutil
sys.path.insert(0,'/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez14/mappa')
import schermate as M, rend
from PIL import Image
W='/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez14'
os.makedirs(f'{W}/stati',exist_ok=True); os.makedirs(f'{W}/dis',exist_ok=True)
T0V=2489.6333   # inizio voce R1 nel video
TM=2487.26667   # inizio segmento ricodificato
OVER_AT=120.67  # t R1 in cui compare la mappa d'insieme
FPS=30
def loc(t): return T0V+t-TM
# eventi: lista (t_locale_inizio, immagine)
ev=[]
n=0
def state(S,vis,hl):
    global n
    p=f'{W}/stati/s{n:03d}.png'; n+=1
    rend.render(S,vis,hl,p); return p
for S in M.SCREENS:
    vis=list(S.get('pre',[])); 
    if S['id']=='S1': vis=['c']
    ev.append((S['t0'],state(S,vis,None),S['id']))
    st=S['steps']
    for i,(nid,a,b) in enumerate(st):
        if nid not in vis: vis.append(nid)
        # nodi con figli non appaiono insieme ai figli: solo il nodo
        ev.append((a if i>0 or S['id']!='S1' else 0.0,state(S,list(vis),nid),S['id']))
# mappa d'insieme
allv=rend.ids({'id':'x','k':M.OVER['kr']+M.OVER['kl']})
ev.append((OVER_AT,state(M.OVER,allv,None),'S6'))
json.dump(ev,open(f'{W}/ev.json','w'),indent=1)
print(len(ev))
