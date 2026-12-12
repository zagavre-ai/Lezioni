# -*- coding: utf-8 -*-
# Frasi della prof (dal PDF) agganciate ai tempi del parlato (trascrizione). Mappatura fatta a mano sul testo parlato.
import json, re, unicodedata
S=json.load(open('trasc.json')); S=S if isinstance(S,list) else S['segmenti']
FR=json.load(open('frasi_pdf.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); return ''.join(c for c in w if c.isalnum())
def parole(seg):
    out=[]
    for t,w in S[seg]['parole']:
        if not out or w.startswith(' ') : out.append([t,w.strip()])
        else: out[-1][1]+=w
    return out
def tword(seg,kw=None,off=-0.2):
    if kw:
        for t,w in parole(seg):
            if norm(w).startswith(kw): return round(t+off,2)
        print('!! kw non trovata',seg,kw,[w for t,w in parole(seg)][:40])
    return round(S[seg]['inizio'],2)
# idx frase -> (seg, kw)  ; frasi non pronunciate dalla prof: non compaiono (elenco nel rapporto)
M={2:(1,),4:(8,),5:(14,),6:(20,),7:(20,'giarra'),8:(21,),9:(21,'come'),10:(23,'da'),11:(25,'follicolo'),12:(28,),13:(31,),15:(36,),16:(40,),17:(43,),18:(45,),19:(46,'centro'),
20:(48,),21:(54,),22:(58,),23:(64,),24:(66,),25:(71,),26:(75,),27:(77,),28:(77,'nei'),29:(78,'tra'),30:(80,),31:(83,),32:(86,),33:(87,),34:(89,),35:(94,'infatti'),36:(95,),37:(97,),
38:(100,'spaziale'),39:(102,),40:(103,),41:(109,),42:(113,),43:(115,),44:(120,),45:(122,),46:(128,),47:(130,),48:(132,),49:(134,),50:(137,),51:(138,),52:(139,),53:(142,),
54:(143,),55:(144,),56:(148,),57:(150,),58:(156,),59:(156,'infine'),60:(160,),61:(162,),62:(167,),63:(169,),64:(172,),65:(173,),66:(175,),67:(179,),68:(184,'laltr'),69:(186,),70:(187,),
71:(194,),72:(195,),73:(196,),74:(197,),75:(197,'lazio'),76:(198,'nel'),78:(201,),81:(203,'unaltr'),82:(207,),85:(210,),86:(211,),87:(214,),90:(225,),91:(228,),
93:(231,),94:(234,),95:(237,),96:(240,),97:(244,),98:(245,),99:(249,),100:(253,),101:(254,),103:(257,),104:(260,),105:(262,),106:(264,),107:(267,),109:(270,),110:(274,),111:(275,),112:(279,),114:(282,),115:(283,),116:(286,),117:(290,)}
FIX=[("polipeppetidica","polipeptidica"),("può essere ottenute","può essere ottenuta"),("autaccensione","autoaccensione"),("α- amminoacidi","α-amminoacidi"),("sulfonati","solfonati"),("sgrassaggio","sgrassatura"),
     (" 80 C"," 80 °C"),(" 50 C"," 50 °C"),(" 40 C"," 40 °C"),("Na2CO3","Na₂CO₃"),("Na2​CO3","Na₂CO₃")]
def testo(i):
    t=FR[i]
    if i==2: t='Ogni tessuto possiede delle particolari proprietà estetiche, diverse origini, reazioni chimiche o proprietà tecniche.'
    t=t.replace('​','')
    for a,b in FIX: t=t.replace(a,b)
    t=re.sub(r'\s+',' ',t).strip()
    if t[0].islower(): t=t[0].upper()+t[1:]
    # la prima parte "giarra:" ecc. restano così; frasi che finiscono con ':' o ';' -> '.'
    t=re.sub(r'[;:]$','.',t) if re.search(r'[;]$',t) else t
    return t
KW={2:["Proprietà estetiche","Proprietà chimiche","Proprietà tecniche"],4:["Lana","Origine animale","Costituzione proteica","Ovis aries"],5:["90% delle fibre naturali animali"],
6:["Vello"],7:["Giarra"],8:["Borra"],9:["Tosa","Lana bistosa"],10:["Punta","Stelo o fusto","Radice"],11:["Follicolo","Cheratizzazione"],12:["Cuticola","Cortice","Canale midollare"],13:["Scaglie","Epicuticola"],
15:["Cortice","90% del peso"],16:["Ortocortice","Paracortice"],17:["Cistina","Arricciatura naturale"],19:["Midollo"],20:["Cheratina","85%","Lanolina","Sali minerali"],21:["Amminoacidi"],22:["α-amminoacidi","Legami peptidici"],
23:["Zolfo","Cistina","Corno bruciato"],24:["Radicali (R)","R = radicale amminoacidico"],25:["Radicali apolari","Radicali polari","Radicali cationici","Radicali anionici"],27:["Legami intercatena","Legami intracatena"],
29:["Ponti salini","COO− = residuo anionico","NH3+ = residuo cationico"],30:["Ponti cistinici","S-S = ponte a disolfuro"],31:["Legami a idrogeno","Zone cristalline"],32:["Legami intracatena"],33:["Ponti cistinici intracatena"],34:["Legami a idrogeno intracatena","Struttura α-elica"],
36:["Zone cristalline","Zone amorfe"],37:["Forma α","Forma β","Fibroina della seta"],38:["Forma α (ad elica)"],39:["Forma β (a foglio pieghettato)"],40:["Protofilamenti","Microfibrille","Fibrille"],
41:["Lana sucida"],42:["Ciocche"],43:["Sabbia, terriccio, paglia","Secrezioni biologiche"],44:["Solubilità"],45:["Suint","Sostanze idrosolubili"],46:["Lanolina","Tensioattivi"],47:["Lanolina"],48:["Acido palmitico","Acido cerotico"],49:["Frazione insaponificabile","Steroli"],
50:["Agente emulsionante"],51:["Assorbe oltre il doppio del proprio peso"],54:["Proprietà fisiche"],55:["Tenacità","g/dtex = grammi per decitex"],56:["Elasticità"],57:["Curva di allungamento","Legge di Hooke"],58:["Vitalità e nerbo"],59:["Resistenza alla torsione"],
60:["Igroscopicità","Fino al 30%"],61:["Calore di condensazione"],62:["Tasso di ripresa","18,25% pettinata","17% cardata"],63:["Coibenza"],65:["Feltrabilità"],66:["Scaglie cuticolari"],68:["Plasticità"],70:["Proprietà elettriche"],
71:["Anfoterismo"],72:["−COOH = gruppi carbossilici","−NH2 = gruppi amminici"],73:["pH = misura dell'acidità"],74:["Punto isoelettrico","pH 4,8 - 5"],75:["Acidi"],76:["Acidi diluiti","Acidi deboli"],78:["Acido solforico"],81:["Basi"],82:["Soda caustica","NaOH = soda caustica"],
85:["Ossidanti","Stabilizzanti"],86:["Acqua ossigenata","pH 7 - 8"],87:["Permanganato di potassio"],90:["Solventi organici"],91:["Fenolo","Dimetilformammide"],93:["Manutenzione"],94:["Detergenti delicati","Acqua fredda o tiepida"],95:["Acqua e aceto"],
96:["Stoccaggio","Tignole e tarme"],97:["Naftalina","Canfora"],98:["Autoaccensione"],99:["Classificazioni commerciali"],100:["Merino"],101:["Sarda","Gentile di Puglia","Sopravissana"],103:["Mohair","Cashmere","Alpaca","Vigogna","Cammello","Angora"],
104:["Lana vergine","Lana rigenerata"],105:["Carbonizzazione","Acido solforico al 70%"],106:["Sucida","Saltata","Lavata"],107:["Annuale","Bistosa","Morta"],109:["Analisi qualitativa","Microscopia"],110:["Merino","Lana ordinaria"],111:["Comportamento al calore"],
112:["Lampada di Wood","Fluorescenza azzurrognola"],114:["Analisi quantitativa","Dosaggio"],115:["Soda o potassa caustica"],116:["Acido solforico al 75%"],117:["Percentuale di fibra nel misto"]}
def carte():
    out=[]
    for i,v in sorted(M.items()):
        seg=v[0]; kw=v[1] if len(v)>1 else None
        out.append({'i':i,'t':tword(seg,kw),'testo':testo(i),'kw':KW.get(i,[])})
    out.sort(key=lambda c:c['t'])
    return out
if __name__=='__main__':
    C=carte()
    for c in C: print(c['i'],c['t'],c['testo'][:70])
    json.dump(C,open('carte.json','w'),ensure_ascii=False,indent=1)
