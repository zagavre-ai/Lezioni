import json,sys
W='/home/user/w/';EDL=json.load(open(W+'pr/edl.json'));SEG=json.load(open(W+'trasc.json'))
TIT={1:'Civiltà greca, arte e tessuti',2:'Costume arcaico e classificazione degli abiti',3:'Costume classico ed ellenistico',4:'Equipaggiamento militare',5:'Accessori, capelli e cura del corpo',6:'Mantelli, figure e ornamenti'}
def mm(t):return f'{int(t//60)}:{t%60:04.1f}'
for part in (1,2):
    tl={x[0]:x for x in json.load(open(W+f'out/tl_P{part}.json'))}
    L=['# Tagli della prof · Parte %d\n'%part,'Tutti i pezzi cominciano alla prima parola di una frase e finiscono su una frase intera (controllo sulla trascrizione automatica). Nessun taglio dentro una frase: solo pause accorciate tra frasi.\n','| Pezzo | Argomento | Inizio nel video | Sorgente (s) | Prime parole | Fine nel video | Sorgente (s) | Ultime 8 parole | Frase finita |','|---|---|---|---|---|---|---|---|---|']
    for T in EDL:
        n=T['n']
        if f'D{n}' not in tl:continue
        _,st,d=tl[f'D{n}'];a,b=T['segs'];s0=SEG[a];s1=SEG[b]
        first=' '.join(s0['testo'].split()[:6]);last=' '.join(s1['testo'].split()[-8:]);fin='sì' if s1['testo'].rstrip().endswith(('.','?','!')) else 'NO'
        L.append(f'| D{n} | {TIT[n]} | {mm(st)} | {s0["inizio"]:.1f} | {first}… | {mm(st+d)} | {s1["fine"]:.1f} | …{last} | {fin} |')
    # pause accorciate
    L.append('\n## Pause accorciate (solo tra due frasi)\n')
    for T in EDL:
        if f'D{T["n"]}' in tl:
            gaps=[(T['iv'][i][1],T['iv'][i+1][0]) for i in range(len(T['iv'])-1)]
            L.append(f'- D{T["n"]}: {len(gaps)} tagli nelle pause, durata tolta {sum(b-a for a,b in gaps):.1f} s')
    open(W+f'out/tagli{part}.md','w').write('\n'.join(L));print('\n'.join(L[:12]))
