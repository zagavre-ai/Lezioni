# Figure della prof ridisegnate in vettoriale (geometria misurata sugli originali). get(nome) -> HTML/SVG
PEACH = '#FEE8D5'; VIO = '#B97FC8'; VIOB = '#4F2459'; ORA = '#E8832A'
# (larghezza, altezza immagine, [(x,y,w,h,[(offset_x,'etichetta'),...]),...])
PIAZ = {
 'mono':  (241, 279, [(5, 5, 41, 80, [(4, '40')]), (57, 5, 79, 80, [(4, '42')]), (5, 99, 156, 80, [(4, '44')]), (5, 193, 229, 80, [(4, '46')])]),
 'cont':  (245, 290, [(6, 11, 41, 79, [(4, '40')]), (53, 11, 41, 79, [(4, '40')]),
                      (6, 105, 41, 79, [(4, '40')]), (53, 105, 41, 79, [(4, '40')]), (100, 105, 41, 79, [(4, '40')]),
                      (6, 199, 41, 79, [(4, '40')]), (53, 199, 41, 79, [(4, '40')]), (100, 199, 41, 79, [(4, '40')]), (147, 199, 41, 79, [(4, '40')]), (194, 199, 41, 79, [(4, '40')])]),
 'multicapo': (245, 188, [(5, 4, 156, 79, [(4, '42'), (80, '42')]), (5, 98, 229, 80, [(4, '44'), (80, '44'), (157, '44')])]),
 'multitaglia': (245, 194, [(11, 9, 156, 80, [(4, '40'), (80, '42')]), (11, 103, 229, 80, [(4, '40'), (80, '48')])]),
 'totale': (327, 99, [(6, 8, 306, 79, [(4, '40'), (60, '42'), (133, '44'), (206, '46')])]),
 'multicapo_multitaglia': (409, 103, [(11, 10, 387, 79, [(4, '40'), (60, '40'), (121, '42'), (193, '42'), (266, '44')])]),
}
def piaz(n):
    W, H, R = PIAZ[n]; s = ''; sc = min(2.0, 470 / W)
    for i, (x, y, w, h, labs) in enumerate(R):
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{VIO}" stroke="{VIOB}" stroke-width="1.6"/>'
        for ox, t in labs:
            fs = 27 / sc; bw = fs * 1.5; bh = fs * 1.15
            s += f'<rect x="{x + ox - 1}" y="{y + h - bh - 3}" width="{bw:.1f}" height="{bh:.1f}" fill="#fff"/><text x="{x + ox - 1 + bw / 2:.1f}" y="{y + h - 3 - bh * 0.22:.1f}" text-anchor="middle" font-family="FigB" font-weight="700" font-size="{fs:.1f}" fill="#B45A0C">{t}</text>'

    return f'<svg viewBox="0 0 {W} {H}" width="{W * sc:.0f}" height="{H * sc:.0f}" xmlns="http://www.w3.org/2000/svg"><rect width="{W}" height="{H}" fill="{PEACH}"/>{s}</svg>'

def consumo(w=1000):
    A = '#B5B98E'; ln = '#1d1d1d'; ar = '#1E9AD6'; f = 'font-family="FigB" font-weight="700" fill="#0B1530"'
    return (f'<svg viewBox="0 0 835 640" width="{w}" height="{w * 640 / 835:.0f}" xmlns="http://www.w3.org/2000/svg"><rect width="835" height="640" fill="#fff"/>'
      f'<rect x="113" y="150" width="598" height="253" fill="{A}" stroke="{ln}" stroke-width="3"/>'
      f'<line x1="157" y1="150" x2="157" y2="403" stroke="{ln}" stroke-width="3"/><line x1="626" y1="150" x2="626" y2="403" stroke="{ln}" stroke-width="3"/><line x1="668" y1="150" x2="668" y2="403" stroke="{ln}" stroke-width="3"/>'
      f'<text x="135" y="290" text-anchor="middle" font-size="34" {f}>B</text><text x="392" y="262" text-anchor="middle" font-size="36" {f}>Lunghezza netta</text><text x="392" y="304" text-anchor="middle" font-size="36" {f}>piazzamento (A)</text>'
      f'<text x="647" y="290" text-anchor="middle" font-size="34" {f}>B</text><text x="690" y="290" text-anchor="middle" font-size="34" {f}>C</text>'
      f'<text x="135" y="52" text-anchor="middle" font-size="32" {f}>Centimetri di</text><text x="135" y="90" text-anchor="middle" font-size="32" {f}>sicurezza</text>'
      f'<line x1="135" y1="104" x2="135" y2="142" stroke="{ar}" stroke-width="5"/><path d="M135 146 l-10 -16 h20z" fill="{ar}"/>'
      f'<text x="690" y="52" text-anchor="middle" font-size="32" {f}>Percentuale</text><text x="690" y="90" text-anchor="middle" font-size="32" {f}>difettosità</text>'
      f'<line x1="690" y1="104" x2="690" y2="142" stroke="{ar}" stroke-width="5"/><path d="M690 146 l-10 -16 h20z" fill="{ar}"/>'
      f'<line x1="647" y1="480" x2="647" y2="414" stroke="{ar}" stroke-width="5"/><path d="M647 410 l-10 16 h20z" fill="{ar}"/>'
      f'<text x="647" y="522" text-anchor="middle" font-size="32" {f}>Centimetri di sicurezza</text>'
      f'<text x="8" y="590" font-size="36" {f}>B + A + B + C = tessuto da acquistare</text><text x="8" y="632" font-size="36" {f}>per ogni capo da produrre</text></svg>')

def simboli():
    f = 'font-family="FigB" font-weight="700" fill="#0B1530"'
    rows = ''
    for i, (cap, extra) in enumerate([('segmento: strato di tessuto', ''), ('piccolo cerchio: diritto dello strato', '<circle cx="123" cy="{y}" r="11" fill="none" stroke="#1d1d1d" stroke-width="2.4"/>'), ('segmento obliquo: verso del tessuto', '<circle cx="123" cy="{y}" r="11" fill="none" stroke="#1d1d1d" stroke-width="2.4"/><line x1="113" y1="{y2}" x2="133" y2="{y3}" stroke="#1d1d1d" stroke-width="2.4"/>')]):
        y = 36 + i * 90
        rows += f'<line x1="5" y1="{y + 12}" x2="242" y2="{y + 12}" stroke="#1d1d1d" stroke-width="2.4"/>' + extra.format(y=y - 0, y2=y + 10, y3=y - 10)
        a, b = cap.split(': ')
        rows += f'<text x="123" y="{y + 34}" text-anchor="middle" font-size="15.5" {f}>{a}:</text><text x="123" y="{y + 52}" text-anchor="middle" font-size="15.5" {f}>{b}</text>'
        if i < 2: rows += f'<line x1="0" y1="{y + 62}" x2="247" y2="{y + 62}" stroke="#F5C9A8" stroke-width="1.2"/>'
    return f'<svg viewBox="0 0 247 290" width="470" height="552" xmlns="http://www.w3.org/2000/svg"><rect width="247" height="290" fill="{PEACH}"/>{rows}</svg>'

def get(n):
    if n is None: return None
    if n in PIAZ: return piaz(n)
    if n == 'consumo': return consumo()
    if n == 'simboli': return simboli()
    raise KeyError(n)

# ancora della frase -> figura
FIGMAP = {
 '62': 'mono', '64': 'mono', '65': 'mono', '67': 'cont', '68': 'cont', '69': 'multicapo', '69:mentre': 'multitaglia', '69:In questo caso': 'multitaglia',
 '70': 'totale', '71': 'multicapo_multitaglia', '85': 'simboli', '86': 'simboli'}
