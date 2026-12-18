import sys, json
sys.path.insert(0,'/tmp/w/eng')
import spec
MAPS = {1:'MAP1', 2:'MAP2'}
PARTI = {1:[1,2,3,4,5], 2:[6,7,8]}
def manifest(parte):
    """elenco ordinato dei pezzi della Parte con numero di pagina"""
    M = []; p = 0
    def pg(): 
        nonlocal p; p += 1; return p
    if parte == 1:
        M.append(('sigla', None, None)); M.append(('cover', None, pg())); M.append(('prof0', 0, None)); M.append(('argomenti', None, pg()))
    else:
        M.append(('sigla', None, None)); M.append(('spiegone', None, pg()))
    for a in PARTI[parte]:
        M.append(('titolo', a, pg()))
        sl = [i for i, x in enumerate(spec.S) if x[0] == a]
        pages = {}
        for si, gi in enumerate(sl): pages[si] = pg()
        M.append(('prof', a, pages))
        M.append(('ap', a, pg()))
        if a in MAPS: M.append(('mappa', a, pg()))
        M.append(('pillola', a, pg()))
        M.append(('quiz', a, pg()))
    if parte == 2:
        M += [('glossario', None, pg()), ('ripasso', None, pg()), ('verifica', None, pg()), ('sigla_finale', None, None)]
    else:
        M += [('chiusura1', None, pg())]
    return M
if __name__ == '__main__':
    pag = {}
    for parte in (1,2):
        for kind, a, pp in manifest(parte):
            if kind == 'prof':
                for si, n in pp.items(): pag[f'{a}.{si}'] = n   # NB: stesso numero se riusato? valori per parte
    json.dump(pag, open('/tmp/w/pagine.json','w'))
    print(pag)
