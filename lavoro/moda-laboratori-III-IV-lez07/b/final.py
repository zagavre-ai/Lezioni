import sys,json,os,re,subprocess
sys.path.insert(0,'/home/user/w/b')
import parte
from parte import OUT,W,dur
from scenes import TESTO,split_sents,sent_times,vdur
P1=['SIGLA','COVER','COVER_PROF','TIT_A1','A1','AP_A1_APPROF','MAP_A1','PIL_A1']+[f'Q1_{i}' for i in range(1,6)]+\
 ['TIT_A2','A2a','AP_A2_INS_CLASSI','A2b','AP_A2_APPROF','A2c','AP_A2_INS_CUCITURE','MAP_A2','PIL_A2']+[f'Q2_{i}' for i in range(1,6)]+\
 ['TIT_A3','A3a','AP_A3_APPROF','A3b','AP_A3_INS_AUTOMAZIONE','MAP_A3','PIL_A3']+[f'Q3_{i}' for i in range(1,6)]+['SIGLA_FIN']
P2=['SIGLA','SPIEGONE','TIT_A4','A4a','AP_A4_APPROF_CERNIERA','A4b','AP_A4_APPROF_ORLI','A4c','AP_A4_APPROF_ASOLE','A4d','PIL_A4']+[f'Q4_{i}' for i in range(1,6)]+\
 ['TIT_A5','A5a','AP_A5_APPROF','A5b','AP_A5_INS_QUALITA','MAP_A5','PIL_A5']+[f'Q5_{i}' for i in range(1,6)]+\
 ['GLOSS','RIPASSO','MAP_FIN','VER_intro']+[f'VER_{i:02d}' for i in range(1,11)]+['SIGLA_FIN','COMPITI_INTRO','COMPITI']
def voce_of(p):
    if p.startswith('PIL_'): return p[4:]+'_PILLOLA'
    if p.startswith('AP_'): return p[3:]
    if p.startswith('MAP_'): return 'MAPPA_FINALE' if p=='MAP_FIN' else p[4:]+'_MAPPA'
    return {'GLOSS':'GLOSSARIO','RIPASSO':'RIPASSO_FINALE','SPIEGONE':'SPIEGONE','COMPITI':'COMPITI','VER_intro':'VERIFICA','COVER':'B_BENVENUTO'}.get(p)
def nome(p):
    m=re.match(r'TIT_A(\d)$',p)
    if m: return 'T'+m.group(1)
    m=re.match(r'Q(\d)_(\d)$',p)
    if m: return 'Q'+m.group(1) if m.group(2)=='1' else f'Q{m.group(1)}_{m.group(2)}'
    if re.match(r'A\d[a-d]?$',p) or p=='COVER_PROF': return 'D_'+p
    return p
def vtt_time(t): h,r=divmod(t,3600); m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
def chunks(text,n=84):
    w=text.split(); out=[];cur=''
    for x in w:
        if len(cur)+len(x)+1>n and cur: out.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur: out.append(cur)
    return out
def piece_subs(p):
    """[(t_ini,t_fin,testo)] nei tempi del pezzo"""
    j=OUT+p+'.json'; d=json.load(open(j)) if os.path.exists(j) else {}
    if 'cards' in d:
        c=d['cards']; r=[]
        for i,(t,tx) in enumerate(c):
            e=c[i+1][0] if i+1<len(c) else d['dur']-0.4
            r.append((t,e,tx))
        return r
    v=voce_of(p)
    if p=='COVER_PROF':
        from cards import cards
        A=d['iv'][0][0]; cs=cards(0,1); r=[]
        for i,c in enumerate(cs):
            a=0.7+c[0]-A; b=(0.7+cs[i+1][0]-A) if i+1<len(cs) else d['dur']-0.5
            r.append((a,b,c[2]))
        return r
    if not v: return []
    s=split_sents(TESTO[v]); st=sent_times(v,s,0.9); end=0.9+vdur(v)
    return [(st[i],(st[i+1]-0.05 if i+1<len(st) else end),s[i]) for i in range(len(s))]
def _unused():
    nm=f'Laboratori_Lez7_Parte{parte}_1080p'; od=W+f'parte{parte}'
    mp4,tl=parte.assemble(nm,items,{},od) if False else _asm(nm,items,od)
    return mp4,tl
def _asm(nm,items,od):
    import parte as P
    return P.assemble(nm,items,{},od)
def subs(items,tl):
    cues=[]
    for it in tl:
        p=it['id']; off=it['inizio']; cuts=it['pause_accorciate']
        def mp(t):
            sh=0
            for a,b in cuts:
                if t>=b: sh+=b-a-0  # tutta la pausa tolta
                elif t>a: sh+=t-a
            return off+t-sh
        for a,b,tx in piece_subs(p):
            if not tx: continue
            A,B=mp(a),mp(b)
            ch=chunks(tx); n=sum(len(x) for x in ch); acc=0
            for x in ch:
                cues.append((A+(B-A)*acc/n,A+(B-A)*(acc+len(x))/n,x)); acc+=len(x)
    return cues
def write_vtt(cues,out):
    L=['WEBVTT','']
    for i,(a,b,x) in enumerate(cues):
        # max 2 righe da 42
        w=x.split(); l1='';l2=''
        for y in w:
            if len(l1)+len(y)+1<=42 and not l2: l1=(l1+' '+y).strip()
            else: l2=(l2+' '+y).strip()
        L+=[vtt_time(a)+' --> '+vtt_time(min(b,a+7))+' line:80%',l1+('\n'+l2 if l2 else ''),'']
    open(out,'w').write('\n'.join(L))
if __name__=='__main__' and len(sys.argv)>2 and sys.argv[2]=='vtt':
    n=int(sys.argv[1]); od=W+f'parte{n}'; tl=json.load(open(od+'/timeline_raw.json'))
    write_vtt(subs(None,tl),od+f'/Laboratori_Lez7_Parte{n}.vtt'); sys.exit()
if __name__=='__main__':
    n=int(sys.argv[1]); items=P1 if n==1 else P2
    miss=[p for p in items if not os.path.exists(OUT+p+'.mp4')]
    if miss: print('MANCANO',miss); sys.exit(1)
    nm=f'Laboratori_Lez7_Parte{n}_1080p'; od=W+f'parte{n}'
    mp4,tl=parte.assemble(nm,items,{},od)
    json.dump([[nome(t['id']),t['inizio'],t['durata']] for t in tl],open(od+f'/timeline_Parte{n}.json','w'))
    write_vtt(subs(items and tl,tl),od+f'/{nm[:-6]}.vtt')
    print(mp4,sum(t['durata'] for t in tl)/60,'min')
