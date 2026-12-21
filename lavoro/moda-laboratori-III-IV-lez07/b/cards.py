import json,re
W='/home/user/w/'
FR=json.load(open(W+'frasi.json'))
FIX={r'\besagome\b':'sagome',r'\bsopragitto\b':'sopraggitto',r'\bsopragetto\b':'sopraggitto',r'\bsopra oggetto\b':'sopraggitto',
 r'\blago\b':'ago',r'\bcuscitura\b':'cucitura',r'\bcugitura\b':'cucitura',r'\bcusciture\b':'cuciture',r'\bscucitura\b':'cucitura',
 r'\bcenture\b':'cinture',r'\bfassioni\b':'fascioni',r'\bfascioncini\b':'fascioni',r'\bacchiello\b':'occhiello',r'\baffiletto\b':'a filetto',
 r'\bcanella\b':'catenella',r'\bcontravetta\b':'travetta',r'\bnuodato\b':'annodato',r'\bornimentale\b':'ornamentale',r'\bfantasio\b':'fantasia',
 r'\bfettuccie\b':'fettucce',r'\bsoffittate\b':'soffiettate',r'\bsorfilando\b':'surfilando',r'\bsurflatura\b':'surfilatura',r'\bsorfilatura\b':'surfilatura',
 r'\btagliacci\b':'tagliacuci',r'\btagliacuce\b':'tagliacuci',r'\btravettratrici\b':'travettatrici',r'\bprincile\b':'principale',
 r'\bproceditura\b':'procedura',r'\bcremaglieria\b':'cremagliera',r'\bsaccata\b':'staccata',r'\bsartuia\b':'sartoria',r'\bsospessore\b':'spessore',
 r'\belorare\b':'lavorare',r'\bassemblaccio\b':'assemblaggio',r'a pino\b':'a piedino',r'\bfigli\b':'fili',r'\brovesso\b':'rovescio',r'\basolo\b':'asola',
 r'\bcurucino\b':'cucirino',r'\bcuricino\b':'cucirino',r'\bJersey\b':'jersey',r'\bjerse\b':'jersey',r'\bmacchinaria\b':'macchinari',r'\bconfezionatura\b':'confezione',
 r'\bcucitura avvista\b':'cucitura a vista',r'\bcuscire\b':'cucire',r'\bbreh di\b':'',r'\bUm\b':'',r'\bUh\b':'',r'\bHmm\b':'',r'\bScusatemi,?\b':''}
def clean(t):
    t=re.sub(r'[^\x00-\u024F\u2010-\u2027\u20AC]+',' ',t)   # via non latini
    for k,v in FIX.items(): t=re.sub(k,v,t)
    t=re.sub(r'\.\.\.|…',' ',t); t=re.sub(r'\s+',' ',t).strip(' ,;')
    t=re.sub(r'\s+([.,;:?!])',r'\1',t)
    t=re.sub(r'([.?!])\s+(?=[a-zàèéìòù])',r'\1 ',t)
    P='Stati|Uniti|Novecento|Firenze|Italia|Jersey|Classe'
    t=re.sub(r'(?<![.?!]) (?!(?:Stati|Uniti|Novecento|Firenze|Italia)\b)([A-ZÀÈÉÌÒÙ])(?=[a-zàèéìòù])',lambda m:' '+m.group(1).lower(),t)
    return t
def cards(i0,i1,minc=38):
    """frasi i0..i1 incluse -> lista di card [a,b,testo] (tempi sorgente)"""
    out=[]
    for f in FR[i0:i1+1]:
        t=clean(f['t'])
        if len(re.findall(r'\w+',t))<2: continue
        if out and (len(out[-1][2])<minc or t[:1].islower()) and f['a']-out[-1][1]<3.0 and len(out[-1][2])+len(t)<420:
            out[-1][1]=f['b']; out[-1][2]=(out[-1][2].rstrip('.')+' '+t[:1].lower()+t[1:]) if out[-1][2].endswith('.') and t[:1].islower() else out[-1][2]+' '+t
        else: out.append([f['a'],f['b'],t])
    for c in out:
        c[2]=c[2][:1].upper()+c[2][1:]
        if not re.search(r'[.?!]$',c[2]): c[2]+='.'
    return out
if __name__=='__main__':
    for c in cards(0,8): print(c)
