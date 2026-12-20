import sys,subprocess
sys.path.insert(0,'/tmp/w/b')
from lib import *; from slides import S; from prof import cover_body,PAGES
from maps import MAPS,map_html,CSSM
import re,html as H
HC='''.argc{display:none}.pg{position:relative;width:1920px;height:1358px;padding-top:139px;page-break-after:always;overflow:hidden}.pgi{position:relative;width:1920px;height:1080px}
.cam,.band,.kw{display:none!important}.card{width:1760px!important;opacity:1!important}.card.on{border:2px solid #dfe6f0!important;padding:12px 40px 12px 52px!important}.dot{display:none!important}
.title{width:1700px!important}@page{size:297mm 210mm;margin:0}body{height:auto!important;overflow:visible!important}'''
def doc(pages,css=''):
    return f'<!doctype html><meta charset=utf-8><style>{CSS}{HC}{css}</style><body>'+''.join(f'<div class=pg><div class=pgi>{p}</div></div>' for p in pages)+'</body>'
def cover_dispensa():
    h=cover_body(False,1)
    return h
def run(name,pages,css=''):
    p=f'{B}/html/{name}.html';open(p,'w').write(doc(pages,css))
    subprocess.run(['node',f'{B}/pdfgen.js',p,f'{B}/out/{name}.pdf'],check=True)
if __name__=='__main__':
    pg=[cover_dispensa()]
    e=H.escape
    ag=chrome(2)+'<div class=lab>DI COSA PARLIAMO</div><div class=title style="top:196px;font-size:68px">Gli argomenti della lezione</div><div class=bar style="top:285px"></div>'
    y=330
    for k,tt in TOPICS.items():
        ag+=f'<div class=card style="top:{y}px;width:1760px;font-size:38px;padding:8px 40px"><b>{k}</b> &nbsp; {e(tt)}</div>';y+=96
    pg.append(ag)
    for sid in S: pg.append(slide_body(sid,S,-1,PAGES[sid]))
    import json
    VT={v['nome']:v['testo'] for v in json.load(open(f'{B}/testi_voci.json'))}
    items=re.split(r'(?<=[.!?])\s+',VT['GLOSSARIO'])[1:]
    for p in range(2):
        g=chrome(3+len(S)+p)+'<div class=lab>GLOSSARIO</div><div class=title style="top:196px;font-size:68px">Le parole della lezione</div><div class=bar style="top:285px"></div>'
        y=330
        for it in items[p*5:p*5+5]:
            term,_,de=it.partition(':')
            g+=f'<div class=card style="top:{y}px;width:1760px;font-size:36px;line-height:1.35;padding:10px 40px"><b>{e(term)}:</b> {e(de.strip())}</div>';y+=112
        pg.append(g)
    cp=json.load(open(f'{B}/out/compiti.json'))
    g=chrome(5+len(S))+'<div class=lab>COMPITI</div><div class=title style="top:196px;font-size:68px">I compiti</div><div class=bar style="top:285px"></div>'
    y=330
    for i,es in enumerate(cp['esercizi']):
        g+=f'<div class=card style="top:{y}px;width:1760px;font-size:32px;line-height:1.35;padding:10px 40px"><b>{i+1})</b> {e(es["testo"])}</div>';y+=150
    pg.append(g)
    run('Scienze_umane_Dispensa',pg)
    # mappe: copertina identica + MAPPE
    c=cover_body(False,1).replace('SCIENZE UMANE · VIDEOLEZIONE','MAPPE')
    mp=[c]
    for n in MAPS:
        ids={'c','c1'}|{f'b{i}{l}' for i in range(len(MAPS[n]['br'])) for l in (1,2,3)}
        mp.append(map_html(n,ids,None)+'')
    run('Scienze_umane_Mappe',mp,CSSM.replace('body{background:#fff}',''))
