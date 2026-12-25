# Sottotitoli del video finale: parlato della prof (trascrizione corretta con i termini del materiale) + voci Kore (testi)
import json,re,sys,difflib,subprocess
from lezione import *
from prof import pausa_map,tmap
from scene import VJ,tempi_frasi,dur_voce
from grafica import schermo
TERMINI="Indumenta Amictus Toga Clavi Vestipicium Lorica Galea Gladio Subucula Subligaculum Colobium Pallium Clamide Paenula Lacerna Laena Birro Abolla Strophium Mammillare Stola Palla Flammeus Supparus Rica Tutulus Vittae Focale Flabellum Sudarium Calamistrum Capsae Mundus Muliebris Sculponea Soleae Socci Calcei Caligae Petaso Pileus Bulla Armilla Crotalia Lunula Paludamentum Doriforo Arringatore Diploide Praetexta Virilis Pulla Sordida Candida Purpurea Picta Contabulata Sinus Umbo Apodyterium Strigile Caracalla Cingulum Militiae Tevere Bisso Fibule Gallia Crasso Parti Augusto Ottaviano Catone Censore Pompei Cesare Marziale Galla Prima Porta Pero Tunica Interior Exterior Femoralia Cucullus Lacernae Subarmalis Pilo Giavellotto".split()
VL={w.lower():w for w in TERMINI}
EXPL={'friggio':'frigio'}
def corr(w):
    m=re.match(r"^([^A-Za-zÀ-ÿ']*)([A-Za-zÀ-ÿ']+)(.*)$",w)
    if not m: return w
    a,b,c=m.groups(); bl=b.lower()
    if bl in EXPL: return a+EXPL[bl]+c
    if bl in VL: return a+(VL[bl] if b[0].isupper() else VL[bl].lower() if VL[bl] not in ('Tevere','Caracalla','Augusto','Catone','Pompei','Cesare','Marziale','Galla','Crasso') else VL[bl])+c
    if len(bl)>=5:
        best=difflib.get_close_matches(bl,list(VL),n=1,cutoff=0.8)
        if best: return a+(VL[best[0]] if b[0].isupper() else (VL[best[0]] if VL[best[0]] in ('Tevere','Caracalla','Augusto','Catone','Pompei','Cesare','Marziale','Galla','Crasso') else VL[best[0]].lower()))+c
    return w
def parole(seg):
    out=[]
    for t,tok in seg['parole']:
        if tok.startswith(' ') or not out: out.append([t,tok.strip()])
        else: out[-1][1]+=tok
    return [(t,w) for t,w in out if w]
def blocchi(par,tmapf,base,fine):
    """par: [(t_orig,parola)], ritorna [(inizio,fine,testo)] nel tempo finale"""
    bl=[];cur=[]
    for t,w in par:
        txt=' '.join(x for _,x in cur)
        if cur and len(txt)+len(w)+1>84: bl.append(cur);cur=[]
        cur.append((t,w)); txt=' '.join(x for _,x in cur)
        if w.endswith(('.','?','!',';',':',',')) and len(txt)>=40: bl.append(cur);cur=[]
    if cur:
        if bl and len(' '.join(x for _,x in cur))<14 and len(' '.join(x for _,x in bl[-1]+cur))<=90: bl[-1]=bl[-1]+cur
        else: bl.append(cur)
    res=[]
    for i,b in enumerate(bl):
        ts=base+tmapf(b[0][0]); te=(base+tmapf(bl[i+1][0][0]) if i+1<len(bl) else fine)
        te=min(te,ts+6.0)
        txt=' '.join(x for _,x in b)
        if len(txt)>42:
            ws=txt.split(); h=len(txt)//2; k=0;acc=0
            for j,w in enumerate(ws):
                acc+=len(w)+1
                if acc>=h: k=j+1;break
            txt=' '.join(ws[:k])+'\n'+' '.join(ws[k:])
        res.append((ts,te,txt))
    return res
def ts(t): return f'{int(t//3600):02d}:{int(t%3600//60):02d}:{t%60:06.3f}'.replace('.',',').replace(',','.')
def main(timeline,out):
    tl=json.load(open(timeline)); tr=json.load(open(f'{W}/trasc.json')); piano=json.load(open(f'{W}/piano_prof.json'))
    cues=[]
    for n,t0,d in tl:
        if n.startswith('D') and n[1:].isdigit():
            pp=piano[int(n[1:])]; keep=pausa_map(pp['da'],pp['a']); f,tot=tmap(keep); base=t0+0.4-f(pp['da'])
            for seg in tr:
                if seg['inizio']>=pp['da']-0.3 and seg['fine']<=pp['a']+0.3:
                    par=[(t,corr(w)) for t,w in parole(seg)]
                    if par: cues+=blocchi(par,f,base,base+f(min(seg['fine']+0.2,pp['a'])))
        elif {'cover':'INTRO1','VER':'VER1','FIN':None}.get(n,n) in VJ:
            n=({'cover':'INTRO1','VER':'VER1'}).get(n,n); fr_=VJ[n]; st=tempi_frasi(n)
            for i,s in enumerate(fr_):
                a=t0+0.4+st[i]; b=t0+0.4+(st[i+1] if i+1<len(st) else dur_voce(n))
                w=schermo(s).split(); 
                # blocchi da max 84 caratteri
                parts=[];cur=''
                for x in w:
                    if len(cur)+len(x)+1>84: parts.append(cur);cur=x
                    else: cur=(cur+' '+x).strip()
                parts.append(cur)
                for j,p in enumerate(parts):
                    aa=a+(b-a)*j/len(parts); bb=a+(b-a)*(j+1)/len(parts)
                    if len(p)>42:
                        ws=p.split();h=len(p)//2;acc=0
                        for q,x in enumerate(ws):
                            acc+=len(x)+1
                            if acc>=h:p=' '.join(ws[:q+1])+'\\n'+' '.join(ws[q+1:]);break
                    cues.append((aa,bb-0.05,p.replace('\\n','\n')))
    cues.sort()
    with open(out,'w') as fh:
        fh.write('WEBVTT\n\n')
        for a,b,t in cues: fh.write(f'{ts(a)} --> {ts(b)}\n{t}\n\n')
    print('cue',len(cues))
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
