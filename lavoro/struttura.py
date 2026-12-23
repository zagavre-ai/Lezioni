# Sequenza delle schede della lezione e numeri di pagina della dispensa
import json
from lezione import *
piano=json.load(open(f'{W}/piano_prof.json'))
def idx_pezzo(arg,k):
    return [i for i,p in enumerate(piano) if p['arg']==arg and p['pezzo']==k][0]
PAG={}   # chiave -> numero pagina
_n=[0]
def pg(key): _n[0]+=1; PAG[key]=_n[0]
SEQ=[]   # (parte, tipo, id)
for parte,args in enumerate(PARTI,1):
    SEQ.append((parte,'sigla','sigla'))
    if parte==1: SEQ.append((parte,'cover','cover'))
    else:
        SEQ.append((parte,'spiegone','SP'))
        for n in PARTI[0]: pg(f'SP{n}')
    for n in args:
        a=[x for x in ARG if x['n']==n][0]
        SEQ.append((parte,'titolo',f'T{n}'))
        for k,(da,aa) in enumerate(a['pezzi']):
            i=idx_pezzo(n,k)
            for s in range(len(piano[i]['slides'])): pg(f'D{i}_{s}')
            SEQ.append((parte,'prof',f'D{i}'))
            if a['ins'][k]:
                pg(a['ins'][k]); SEQ.append((parte,'ins',a['ins'][k]))
                if k<len(a['pezzi'])-1: SEQ.append((parte,'ponte','B1'))
        if a['map']: pg(a['map']); SEQ.append((parte,'mappa',a['map']))
        pg(a['rip']); SEQ.append((parte,'pillola',a['rip']))
        SEQ.append((parte,'quiz',f'Q{n}'))
    if parte==len(PARTI):
        pg('GL1'); SEQ.append((parte,'glossario','GL1'))
        pg('RF1'); SEQ.append((parte,'ripasso','RF1'))
        pg('MF'); SEQ.append((parte,'mappafinale','MF'))
        SEQ.append((parte,'verifica','VER'))
        SEQ.append((parte,'fine','FIN'))
        pg('CMP'); SEQ.append((parte,'compiti','CMP'))
json.dump(dict(PAG=PAG,SEQ=SEQ),open(f'{W}/struttura.json','w'),indent=1)
if __name__=='__main__':
    print(len(SEQ),'schede;',_n[0],'pagine'); print([s[2] for s in SEQ])
