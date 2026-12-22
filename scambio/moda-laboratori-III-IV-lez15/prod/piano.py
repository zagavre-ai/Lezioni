import sys, json; sys.path.insert(0,'/home/user/w/prod')
import prof, frasi as F
ORDINE = ['C','A','T1','D1','I1','D2','M1','R1','Q1','T2','D3','I2','D4','M2','R2','Q2','T3','D5','I3','M3','R3','Q3','T4','D6','I4','D7','M4','R4','Q4','G','RF','MF','V','CPI','CP']
NPAG = {'C':1,'A':1,'T1':1,'T2':1,'T3':1,'T4':1,'I1':1,'I2':1,'I3':1,'I4':1,'M1':1,'M2':1,'M3':1,'M4':1,'R1':1,'R2':1,'R3':1,'R4':1,'Q1':5,'Q2':5,'Q3':5,'Q4':5,'G':3,'RF':1,'MF':1,'V':12,'CPI':1,'CP':1}
def calcola():
    pag = {}; n = 1
    for u in ORDINE:
        pag[u] = n
        if u.startswith('D'):
            if u == 'D0': k = 1
            else:
                pl = prof.piano_pezzo(u); sl, _ = prof.slides_da_cards(pl, 1, pl['arg'], lambda f: 'x'); k = len(sl)
            n += k
        else: n += NPAG[u]
    pag['TOT'] = n - 1
    return pag
if __name__ == '__main__':
    p = calcola(); json.dump(p, open('/home/user/w/out/pagine.json','w')); print(p)
