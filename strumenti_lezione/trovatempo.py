import json,re,unicodedata
tr=json.load(open('/tmp/claude-0/w/t/tr.json'))
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
chars=[];times=[]
for s in tr:
    for t,p in s['parole']:
        for c in norm(p): chars.append(c);times.append(t)
txt=''.join(chars)
def trova(t0,t1,needle):
    n=norm(needle).replace(' ','')
    # testo senza spazi dentro la finestra
    idx=[i for i,t in enumerate(times) if t0<=t<=t1 and chars[i]!=' ']
    s=''.join(chars[i] for i in idx);k=s.find(n)
    return times[idx[k]] if k>=0 else None
if __name__=='__main__':
    for a in [(223,245,'definizion'),(240,252,'radici'),(255,262,'origini'),(260,266,'primi'),(409,418,'promozione'),(428,437,'organizz'),(433,440,'spazidilavoro'),(441,450,'spazischolastici'),(950,958,'contesto'),(958,964,'fattori'),(965,972,'necessit'),(985,992,'origini'),(995,1000,'tecnica'),(1003,1008,'modelloeuropeo'),(1017,1022,'carosello'),(1055,1060,'meccanismi'),(1067,1072,'daiconsumi'),(1074,1078,'ruolo'),(1080,1085,'profilazione'),(1090,1096,'problema'),(1104,1109,'sviluppo'),(1110,1114,'circolare'),(1116,1120,'quattro'),(700,725,'carosello'),(776,785,'modello'),(790,800,'sviluppo'),(845,856,'quattro'),(748,752,'oggi')]:
        print(a,trova(*a))
