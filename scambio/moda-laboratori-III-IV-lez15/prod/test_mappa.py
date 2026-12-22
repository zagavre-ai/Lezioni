import sys, json; sys.path.insert(0,'/home/user/w/prod')
import contenuti as C, layout_mappe as LM
from engine import *
def params_mappa(i, pagina, tempi=None):
    m = C.MAPPE[i]; nodi = []
    for k, (id_, tp, righe, padre, voce) in enumerate(m['nodi']):
        lay = LM.LAY[i][id_]; x, y, w, cols = lay[:4]; bot = len(lay) > 4 and lay[4] == 'b'; free = len(lay) > 5
        t0, t1 = (tempi[k] if tempi else (1 + k * 3, 4 + k * 3))
        nodi.append(dict(id=id_, tipo=tp, righe=righe, padre=padre, x=x, y=y, w=w, cols=cols, bot=bot, free=free, t0=t0, t1=t1))
    return dict(label=('MAPPA · ' + C.ARG[i][0]).upper(), domanda=m['domanda'], nodi=nodi, pagina=pagina)
if __name__ == '__main__':
    with Browser() as br:
        for i in range(4):
            P = params_mappa(i, 1); pg = br.page(); pg.add_init_script('window.P=' + json.dumps(P)); pg.goto('file:///home/user/w/prod/mappa.html'); pg.wait_for_timeout(300); pg.evaluate(FONTS); pg.evaluate('init()'); pg.evaluate('render(999)'); pg.wait_for_timeout(200)
            pg.screenshot(path=f'/home/user/w/out/map{i+1}.png'); print(i+1, [o for o in pg.evaluate('window.OVER') if o[4] > 1060 or o[3] > 1900]); pg.close()
