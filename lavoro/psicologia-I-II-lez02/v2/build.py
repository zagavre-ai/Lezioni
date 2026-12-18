import sys,json
from spec import *
MAPARG={1:'MAP1',4:'MAP4',5:'MAP5',7:'MAP7',8:'MAP8',9:'MAP9',10:'MAP10'}
def arg(k,part):
    titolo(k,part);docente(k,part);approf(k,part)
    if k in MAPARG:mappa(MAPARG[k],part)
    pillola(k,part);quiz(k,part)
PARTI={1:range(1,7),2:range(7,11)}
def npages(k):
    n=0;cur=[]
    for c in [c for c in cards() if c['arg']==k-1]:
        if cur and (len(cur)==3 or cur[-1]['s']!=c['s']):n+=1;cur=[]
        cur.append(c)
    return n+1
def preassign():
    pg('cop');pg('ar')
    for k in range(1,11):
        if k==7:pg('SPG')
        pg(f'T{k}')
        for i in range(npages(k)):pg(f'D{k}p{i}')
        pg(f'A{k}')
        if k in MAPARG:pg(MAPARG[k])
        pg(f'PL{k}');pg(f'Q{k}')
    for x in ('GL','RF','MF','VER'):pg(x)
preassign()
def build(part,upto=None):
    SEGS.clear()
    # le pagine si numerano sempre dall'inizio della lezione: ripasso la Parte 1 a vuoto se serve
    sigla(part)
    if part==1:
        copertina(1);argomenti(1)
    else:
        spiegone(2)
    for k in PARTI[part]:
        if upto and k>upto:break
        arg(k,part)
    if part==2 and not upto:
        glossario(2);ripasso_finale(2);mappe_finali(2);verifica(2);sigla_finale(2)
    return SEGS
def concat(part,out):
    L=B+f'tmp/concat{part}.txt';open(L,'w').write('\n'.join("file '%s'"%s['file'] for s in SEGS))
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',L,'-c','copy','-movflags','+faststart',out])
if __name__=='__main__':
    part=int(sys.argv[1]);upto=int(sys.argv[2]) if len(sys.argv)>2 else None
    build(part,upto);json.dump(SEGS,open(B+f'segs{part}.json','w'),indent=1)
    print(sum(s['dur'] for s in SEGS)/60,'min')
