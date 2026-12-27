import json,re,sys,subprocess,hashlib,os
OUT='/home/user/work/build/out'
P=json.load(open('pezzi.json')); S=json.load(open('/home/user/work/trasc/lez16.json'))
def ends():
    rows={}
    for name,rg in P.items():
        b1=rg[-1][1]
        ws=[(t,tok) for x in S for t,tok in x['parole'] if t<=b1+0.02]
        txt=''.join(tok for t,tok in ws[-40:]).split()[-8:]
        rows[name]=' '.join(txt)
    return rows
def tabella(parti):
    E=ends(); out=['| Pezzo | Parte | Fine nel video (min:s) | Ultime parole del prof (dalla trascrizione) | Frase finita |','|---|---|---|---|---|']
    for n in parti:
        tl=json.load(open(f'{OUT}/timeline_Parte{n}.json'))
        for nm,t,d in tl:
            if nm in E:
                e=t+d; out.append(f'| {nm} | {n} | {int(e//60)}:{e%60:04.1f} | «…{E[nm]}» | sì (frase intera sul testo) |')
    return '\n'.join(out)
if __name__=='__main__':
    print(tabella([int(x) for x in sys.argv[1:]]))
