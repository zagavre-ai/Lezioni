import re
KW=[
(r'cellula germinale','cellula germinale'),(r'carbonato di calcio','carbonato di calcio'),(r'albume','albume'),(r'tuorlo','tuorlo'),(r'calaze','calaze'),
(r"camera d.aria",'camera d’aria'),(r'avidina','avidina'),(r'lisozima','lisozima'),(r'ovoalbumina','ovoalbumina'),(r'fosvitina','fosvitina'),(r'colesterolo','colesterolo'),
(r'luteina','luteina'),(r'rintracciabilit','rintracciabilità'),(r'speratura','speratura'),(r'soluzione salina','soluzione salina'),(r'solfuro ferroso','solfuro ferroso'),
(r'ovoprodotti','ovoprodotti'),(r'pastorizzazione','pastorizzazione'),(r'essiccazione','essiccazione'),(r'congelazione','congelazione'),(r'potere schiumogeno','potere schiumogeno'),
(r'potere emulsionante','potere emulsionante'),(r'potere coagulante','potere coagulante'),(r'potere colorante','potere colorante'),
(r'prolattina','prolattina'),(r'ossitocina','ossitocina'),(r'caseina','caseina'),(r'lattosio','lattosio'),(r'sieroproteine','sieroproteine'),(r'micelle','micelle'),
(r'omogeneizzazione','omogeneizzazione'),(r'degasatura','degasatura'),(r'standardizzazione','standardizzazione'),(r'risanamento','risanamento'),
(r'HTST','HTST = alta temperatura, breve tempo'),(r'UHT','UHT = ultra alta temperatura'),(r'ESL','ESL = lunga conservazione'),(r'H\.D\.','HD = alta digeribilità'),
(r'fosfatasi alcalina','fosfatasi alcalina'),(r'perossidasi','perossidasi'),(r'reazione di Maillard','reazione di Maillard'),
(r'starter','starter'),(r'probiotic','probiotico'),(r'prebiotic','prebiotico'),(r'simbiotic','simbiotico'),(r'coagulo intero','coagulo intero'),(r'coagulo omogeneo','coagulo omogeneo'),
(r'cagliata','cagliata'),(r'caglio','caglio'),(r'coagulazione presamica','coagulazione presamica'),(r'coagulazione acida','coagulazione acida'),
(r'DOP','DOP = Denominazione d’Origine Protetta'),(r'STG','STG = Specialità Tradizionale Garantita'),(r'Slow Food','Presìdi Slow Food'),(r'ricotta','ricotta'),(r'mascarpone','mascarpone'),
(r'siero','siero'),(r'AIS','AIS = Associazione Italiana Sommeliers'),(r'kefir|Kefir','kefir'),
]
def kws(text):
    found=[]
    for pat,disp in KW:
        m=re.search(pat,text)
        if m: found.append((m.start(),disp))
    found.sort()
    out=[]
    for _,d in found:
        if d not in out: out.append(d)
    return out[:5]
