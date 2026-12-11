from eng import *
from cuts import piece, orig2out, durata
import slides_lez8 as S

# (tempo originale, spec)  spec: ('card',k,act[,zoom]) ('img',key[,det]) ('img2',act) ('cover',)
SPEC = {
 'D0': [(0, ('cover',))],
 'D1': [(120.18, ('card','s2',None)), (132, ('card','s2',0)), (158, ('card','s2',1)), (232, ('card','s2',2)),
        (290, ('card','s3',1)), (317, ('card','s3',0)), (344, ('card','s3',2)), (369, ('card','s3',0)), (405, ('card','s3',2)),
        (439, ('card','s5',0)), (466, ('card','s5',1)), (490, ('card','s5',2)),
        (507, ('card','s6',2)), (536, ('card','s6',1)),
        (552, ('card','s7a',1)), (559, ('card','s7a',0)), (564, ('card','s7b',0)),
        (582, ('card','s3',None)), (594, ('card','s3',0)), (613, ('card','s3',1)), (632, ('card','s3',2)),
        (641, ('card','s4',None)), (674, ('card','s4',0)), (782, ('card','s4',1)), (802, ('card','s4',2)),
        (913, ('card','s5',None)), (939, ('card','s5',0)), (955, ('card','s5',1)), (973, ('card','s5',2))],
 'D2': [(1012.78, ('card','s8',0)), (1037, ('card','s8',1)), (1234, ('card','s8',2)),
        (1291, ('img2','both')), (1358, ('img2','poster')), (1420, ('img2','det')), (1470, ('img2','poster')), (1520, ('img2','alm')), (1556, ('img2','both'))],
 'D3': [(1684.94, ('card','s10',None)), (1694, ('card','s10',0)), (1759, ('card','s10',1)), (1780, ('card','s10',2)),
        (1791, ('img','bambina')), (1893, ('img','bambina','d1')), (1921, ('img','urlo')), (2003, ('img','urlo','d1')), (2040, ('img','urlo')),
        (2084, ('img','pubertà')), (2101, ('img','pubertà','d1')), (2150, ('img','pubertà')), (2190, ('img','pubertà','d1')), (2225, ('img','pubertà')), (2279, ('img','pubertà','d2')), (2312, ('img','pubertà')), (2335, ('img','pubertà','d1'))],
 'D4': [(2365.17, ('card','s13',None)), (2374, ('card','s13',0)), (2395, ('card','s13',1)), (2416, ('card','s13',2)),
        (2428, ('img','potsdamer')), (2513, ('img','potsdamer','d1')), (2580, ('img','potsdamer')),
        (2606, ('img','strada')), (2658, ('img','cinque'))],
 'D5': [(2732.05, ('img','grandi')), (2802, ('img','grandi','d1')), (2840, ('img','grandi')), (2852, ('img','piccoli')),
        (2920, ('img','imp3')), (3005, ('img','imp3','d1')), (3021, ('img','improv')), (3066, ('img','studio2')), (3095, ('img','comp7')),
        (3151, ('img','senecio')), (3226, ('img','macchina'))],
 'D6': [(3285.23, ('card','s18',0)), (3368, ('card','s18',1)), (3379, ('card','s18',2)),
        (3393, ('img','sposa')), (3469, ('img','schiele')), (3545, ('img','abbraccio')), (3565, ('img','abbraccio','d1')), (3600, ('img','abbraccio'))],
}
ZOOM_MAX = 75   # secondi: oltre, la card attiva si alterna con una versione ingrandita

def render(sp):
    t = sp[0]
    if t == 'cover': return S.cover_fg(True)
    if t == 'card': return S.slide_card(sp[1], sp[2])
    if t == 'img': return S.slide_img(sp[1], sp[2] if len(sp) > 2 else None)
    if t == 'img2': return S.slide_img2(sp[1])

def stati(nome, p):
    iv = p['iv']; tot = durata(iv); spec = SPEC[nome]
    out = []
    for i, (t, sp) in enumerate(spec):
        t0 = orig2out(iv, max(t, p['start']))
        t1 = orig2out(iv, spec[i+1][0]) if i + 1 < len(spec) else tot
        out.append((t0, t1, sp))
    # divisione per schermate uguali troppo lunghe: alterna card normale/ingrandita
    res = []
    for t0, t1, sp in out:
        if t1 - t0 > ZOOM_MAX and sp[0] == 'card' and sp[2] is not None:
            n = int((t1 - t0) // 50) + 1
            for j in range(n):
                a = t0 + j * (t1 - t0) / n
                res.append((a, sp if j % 2 == 0 else ('zoom', sp[1], sp[2])))
        elif t1 - t0 > ZOOM_MAX and sp[0] == 'img' and len(sp) == 2:
            n = int((t1 - t0) // 50) + 1
            for j in range(n):
                res.append((t0 + j * (t1 - t0) / n, sp if (j % 2 == 0 or sp[1] not in S.DET) else (sp[0], sp[1], 'd1')))
        else: res.append((t0, sp))
    return res

def build(nome):
    p = piece(nome); iv = p['iv']; tot = durata(iv)
    ac = prof_audio(iv, B + f'a_{nome}.wav')
    nfr = fr(dur(ac))
    st = stati(nome, p); imgs = []
    cache = {}
    for t, sp in st:
        key = repr(sp)
        if key not in cache:
            cache[key] = S.slide_card(sp[1], None, sp[2]) if sp[0] == 'zoom' else render(sp)
        imgs.append((fr(t), cache[key]))
    if nome == 'D0':
        lst = stills_list([(0, S.cover_fg(True))], nfr, nome, blend=False, rgba=True)
        compose(B + nome + '.mkv', nfr, ac, base='bg', fg=lst, cam_iv=iv)
    else:
        lst = stills_list(imgs, nfr, nome)
        compose(B + nome + '.mkv', nfr, ac, fg=lst, cam_iv=iv)
    return B + nome + '.mkv'

if __name__ == '__main__':
    for n in sys.argv[1:]: print(build(n), flush=True)
