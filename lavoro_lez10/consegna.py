import json, sys
from anim import *; from maps import MAPS
import contenuti as C, scene, quiz as Qm
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
OUT = sys.argv[1] if len(sys.argv) > 1 else f'{W}/consegna'
os.makedirs(OUT, exist_ok=True)
def pdf(path, pagine, testi):
    pw, ph = landscape(A4); c = canvas.Canvas(path, pagesize=(pw, ph))
    for img, tx in zip(pagine, testi):
        h = pw * 1080 / 1920; c.drawImage(img, 0, (ph - h) / 2, pw, h)
        t = c.beginText(40, ph - 60); t.setTextRenderMode(3); t.setFont('Helvetica', 12)
        for r in tx: t.textLine(r)
        c.drawText(t); c.showPage()
    c.setTitle(C.MATERIA + ' · ' + C.TITOLO); c.save()
def dispensa():
    pag = []; tx = []
    p = f'{IMG}/disp_cover.png'; cover(p, C.TITOLO, C.ARG, False); pag.append(p); tx.append([C.MATERIA, C.TITOLO] + C.ARG)
    for i, s in enumerate(scene.T):
        p = f'{IMG}/disp_{s["tag"]}.png'; slide(f'ARGOMENTO {s["arg"]:02d}', s['titolo'], s['cards'], None, 3 + i, p, cam=False); pag.append(p); tx.append([s['titolo']] + s['cards'])
    pdf(f'{OUT}/Dispensa_psicologia-I-II-lez10.pdf', pag, tx)
def mappe_pdf():
    p0 = f'{IMG}/map_cover.png'
    body = chrome(1, False) + f"""<div class="abs" style="left:80px;top:170px;font-weight:700;font-size:26px;letter-spacing:5px;color:{BLU}">PSICOLOGIA · VIDEOLEZIONE</div>
<div class="abs" style="left:80px;top:226px;font-family:Bricolage Grotesque;font-weight:800;font-size:150px;color:{BLU}">MAPPE</div>
<div class="abs" style="left:80px;top:420px;width:1250px;font-family:Bricolage Grotesque;font-weight:800;font-size:92px;line-height:1.02">{esc(C.TITOLO)}</div>
<div class="abs" style="left:80px;top:640px;width:100px;height:8px;border-radius:4px;background:{NOTTE}"></div>"""
    shot(body, p0)
    pag = [p0]; tx = [['MAPPE', C.MATERIA, C.TITOLO]]
    from maps import nsteps
    for k in ('M1', 'M2', 'M4', 'M5', 'MF'):
        t_, root = MAPS[k]; p = f'{IMG}/{k}_fin.png'
        if not os.path.exists(p): mappa(p, t_, root, 99)
        def txt(n, a):
            a.append(n['t'].replace('|', ' '))
            for g in n['ch']:
                for c in g['nodes']: txt(c, a)
            return a
        pag.append(p); tx.append([t_] + txt(root, []))
    pdf(f'{OUT}/Mappe_psicologia-I-II-lez10.pdf', pag, tx)
def jsons():
    json.dump({"titolo": "Compiti · " + C.TITOLO, "esercizi": [{"testo": t} for t in C.COMPITI[:4]]}, open(f'{OUT}/compiti.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(Qm.Q, open(f'{OUT}/quiz_argomenti.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(json.load(open(ROOT + '/verifica.json')), open(f'{OUT}/verifica_finale.json', 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    jsons(); dispensa(); mappe_pdf(); print('ok', os.listdir(OUT))
