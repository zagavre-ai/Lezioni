import json,re,subprocess,os
MAT='Chimica applicata e nobilitazione dei materiali per i prodotti della moda'
KICK='CHIMICA APPLICATA E NOBILITAZIONE DEI MATERIALI PER I PRODOTTI DELLA MODA'
TITOLO='Fibre sintetiche'
ARGS={1:'Polimeri e fibre sintetiche',2:'Poliolefine e poliviniliche',3:'Acriliche, poliesteri e poliammidi',4:'Analisi e riconoscimento delle fibre sintetiche'}
F=json.load(open('/work/dati/frasi.json')); D=json.load(open('/work/trascr.json'))
MT=json.load(open('/work/dati/mappa_tempi.json'))['intervalli']
def newt(t):
    for a,b,n in MT:
        if a-1e-6<=t<=b+1e-6: return n+(t-a)
    # dentro un taglio: porta al successivo
    for a,b,n in MT:
        if t<a: return n
    return MT[-1][2]+(MT[-1][1]-MT[-1][0])
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
TERMINI=[('Poliaddizione','poliaddizion\\w*'),('Policondensazione','policondensazion\\w*'),('Monomeri','monomer\\w*'),('Termoplastiche','termoplastic\\w*'),('Termoindurenti','termoindurent\\w*'),
('Omopolimerizzazione','omopolimerizzazion\\w*|omopolimerizzat\\w*'),('Copolimerizzazione','copolimerizzazion\\w*'),('Polietilene','polietilen\\w*'),('Polipropilene','polipropilen\\w*'),('Poliisobutilene','poliisobutilen\\w*'),
('Meraklon','Meraklon'),('Courlene','Courlene'),('Vistanex','Vistanex'),('PVC · polivinilcloruro','PVC|polivinilcloruro'),('Movil','Movil'),('Leavin','Leavin'),('Vinyon','Vinyon'),('Saran','Saran'),('Teflon','Teflon'),('Kuralon','Kuralon'),
('Alcol polivinilico','alcol polivinilico'),('Polivinilacetato','polivinilacetato'),('Polistirene','polistiren\\w*'),('Acriliche','acriliche|acrilici'),('Modacriliche','modacriliche'),('Acrilonitrile','acrilonitrile'),('Orlon','Orlon'),('Leacril','Leacril'),('Verel','Verel'),('Dynel','Dynel'),('Plexiglas','Plexiglas'),
('Poliesteri','poliesteri|poliestere'),('Pilling','pilling'),('Poliammidi','poliammid\\w*'),('Nylon','nylon'),('Aramidi','aramidi'),('Kevlar','Kevlar'),('Perlon','Perlon'),('Sinterizzazione','sinterizzazion\\w*'),
('Dimetilformammide','dimetilformammide'),('Cloruro di zinco','cloruro di zinco'),('Saggio alla fiamma',r'\bfiamma\b'),('Punto di fusione','punto di fusione'),('Acido solforico','acido solforico'),('Acido formico','acido formico'),('Acido acetico glaciale','acido acetico glaciale'),
('Poliolefine','poliolefin\\w*'),('Polimerizzazione','polimerizzazion\\w*'),('Resine sintetiche','resine sintetiche'),('Igroscopicità','igroscopicit\\w*'),('Testurizzazione','testurizzazion\\w*|crettatura'),('Idrolisi','idrolisi'),('Fluoroetilene','fluoroetilen\\w*')]
def chiavi(testo,n=5):
    r=[]
    for nome,rx in TERMINI:
        m=re.search(rx,testo,flags=0 if rx[0].isupper() else re.I)
        if m: r.append((m.start(),nome))
    r.sort(); out=[]
    for _,n_ in r:
        if n_ not in out: out.append(n_)
    return out[:n]
def bold(t):
    t=t.replace('<','&lt;')
    # sigle sempre rispiegate
    if re.search(r'\bPVC\b',t) and 'polivinilcloruro' not in t: t=re.sub(r'\bPVC\b','PVC (polivinilcloruro)',t)
    if re.search(r'\bUV\b',t): t=re.sub(r'\bUV\b','UV (ultravioletti)',t)
    for nome,rx in TERMINI:
        if '·' in nome: continue
        t=re.sub('(?<![\\w>])('+rx+')(?![\\w<])',lambda m:'<b>'+m.group(1)+'</b>',t,count=1,flags=0 if rx[0].isupper() else re.I)
    t=re.sub(r'(\d[\d,.]*\s?(?:%|gradi centigradi|atmosfere|g/dtex))',r'<b>\1</b>',t)
    return t
def frasi_unite():
    # unisce le frasi brevissime con la successiva (stessa card)
    out=[];i=0
    while i<len(F):
        f=dict(F[i]);
        while len(f['testo'])<42 and i+1<len(F):
            n=F[i+1]; f['testo']+=' '+n['testo']; f['seg1']=n['seg1']; i+=1
        out.append(f); i+=1
    return out
CUT={(223,224):2474.65,(328,329):3674.05}
PAD=0.3
def src_inizio(fa):
    if fa==0: return max(0,D[0]['inizio']-PAD)
    if F[fa-1]['seg1']<F[fa]['seg0']:
        s=F[fa]['seg0']; gap=D[s]['inizio']-D[s-1]['fine']; return D[s]['inizio']-min(PAD,gap-0.05)
    return CUT[(fa-1,fa)]
def src_fine(fb):
    if fb==len(F)-1: return D[-1]['fine']
    if F[fb+1]['seg0']>F[fb]['seg1']:
        s=F[fb]['seg1']; gap=D[s+1]['inizio']-D[s]['fine']; return D[s]['fine']+min(PAD,gap-0.05)
    return CUT[(fb,fb+1)]
