import re
from montaggio import *
import prof
REP=[(r"Bronislaw|Broni Javanowski|Bronis[lł]aw Malinovsky|Kalinowski|Kalinowsky|Malinovsky|Marinowsky|Malinowsky",None),]
FIX={"Malinovsky":"Malinowski","Malinowsky":"Malinowski","Kalinowski":"Malinowski","Marinowsky":"Malinowski","Bronislaw":"Bronisław","Taylor":"Tylor","Fraser":"Frazer","Griol":"Griaule","Riault":"Griaule","Trobyant":"Trobriand","Levistrauss":"Lévi-Strauss","Gears":"Geertz","Photovice":"Photovoice","ricercazione":"ricerca-azione","Ricercazione":"Ricerca-azione","Camp":"Camp"}
def fix(s):
    for a,b in FIX.items(): s=re.sub(r'\b'+a+r'\b',b,s)
    s=s.replace('M.DEA','M-DEA').replace('Barra 01','/01')
    return s
def vtt_t(t): h=int(t//3600); m=int(t%3600//60); return '%02d:%02d:%06.3f'%(h,m,t%60)
def chunk(text,n=84):
    ws=text.split(); out=[];cur=''
    for w in ws:
        if len((cur+' '+w).strip())>n and cur: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    if cur: out.append(cur)
    return out
def two_lines(s):
    if len(s)<=42: return s
    ws=s.split(); best=None
    for i in range(1,len(ws)):
        a,b=' '.join(ws[:i]),' '.join(ws[i:])
        sc=abs(len(a)-len(b)); 
        if best is None or sc<best[0]: best=(sc,a,b)
    return best[1]+'\n'+best[2]
def main():
    TL={n:(t,d) for n,t,d in json.load(open(OUT+'/timeline_Parte1.json'))}
    cues=[]
    for n in TL:
        t0,d=TL[n]
        if n.startswith('D'):
            kept=json.load(open(OUT+f'/{n}.json'))['kept']
            for s in TR:
                if not any(x-0.05<=s['inizio']<=y for x,y in kept): continue
                # parole -> testo con tempi
                toks=s['parole']; words=[];cur=None
                for tt,tok in toks:
                    if tok.startswith(' ') or cur is None:
                        if cur: words.append(cur)
                        cur=[tt,tok.strip()]
                    else: cur[1]+=tok
                if cur: words.append(cur)
                if not words: continue
                txt=fix(' '.join(w[1] for w in words)); 
                if re.fullmatch(r'\W*',txt): continue
                # spezza in blocchi proporzionali
                chs=chunk(txt); tot=sum(len(c) for c in chs); a=prof.src2clip(kept,words[0][0]); b=prof.src2clip(kept,s['fine'])
                acc=0
                for c in chs:
                    ca=a+(b-a)*acc/tot; acc+=len(c); cb=a+(b-a)*acc/tot
                    cues.append((t0+ca,t0+max(cb,ca+0.8),two_lines(c)))
        else:
            bj=OUT+f'/{n}.ok'
            if not os.path.exists(bj): continue
            r=json.load(open(bj))
            if not r.get('beats'): continue
            vname=[s for s in specs() if s[0]==n][0][2].get('voice')
            B=Beats(vname,total=1,lead=0); ss=B.ss; bt=r['beats']
            end=bt[-1]+ (d-bt[-1]-1.0 if n not in('MAP',) else 3.0)
            for i,sn in enumerate(ss):
                a=bt[i]; b=bt[i+1] if i+1<len(bt) else min(end,d)
                chs=chunk(sn); tot=sum(len(c) for c in chs); acc=0
                for c in chs:
                    ca=a+(b-a)*acc/tot; acc+=len(c); cb=a+(b-a)*acc/tot
                    cues.append((t0+ca,t0+cb,two_lines(c)))
    cues.sort()
    with open(OUT+'/Scienze_umane_Lez21_Parte1.vtt','w') as f:
        f.write('WEBVTT\n\n')
        for i,(a,b,t) in enumerate(cues,1): f.write(f"{i}\n{vtt_t(a)} --> {vtt_t(b)}\n{t}\n\n")
    print(len(cues),'sottotitoli')
if __name__=='__main__':
    import montaggio; montaggio.SPECS=specs(); main()
