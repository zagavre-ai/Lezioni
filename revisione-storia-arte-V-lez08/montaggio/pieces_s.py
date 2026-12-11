from pieces_k import *
from PIL import ImageDraw, ImageFilter
import slides_lez8 as S

def src_img(key):
    f, aut, tit, dett = S.IMG[key]
    return S.carica(key), aut, tit, dett

def call_img(label, big, small, a=1.0, kicker='APPROFONDIMENTO'):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    im.alpha_composite(logo(True, 200), (90, 60))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    text_sp(od, (110, 170), kicker, font('figb', 28), GIALLO, sp=5)
    od.text((110, 250), label, font=font('figb', 46), fill=(170, 195, 235))
    f = font('brico', 100); y = 340
    for l in wrap(od, big, f, 1650):
        od.text((110, y), l, font=f, fill=BIANCO); y += 118
    od.rounded_rectangle((110, y + 8, 250, y + 16), 4, fill=GIALLO); y += 60
    if small:
        for l in wrap(od, small, font('fig', 52), 1600):
            od.text((110, y), l, font=font('fig', 52), fill=(225, 233, 250)); y += 70
    if a < 1.0:
        al = ov.getchannel('A').point(lambda v: int(v * a)); ov.putalpha(al)
    im.alpha_composite(ov)
    return im

class ImgScene:
    def __init__(self, key, focus=(0.5, 0.5), z0=1.0, z1=1.12, kicker='APPROFONDIMENTO', det=None):
        self.key = key; self.focus = focus; self.z0 = z0; self.z1 = z1; self.kicker = kicker
        im, self.aut, self.tit, self.dett = src_img(key)
        self.src = im.convert('RGB')
        bw, bh = 1030, 770
        asp = self.src.width / self.src.height
        if asp >= bw / bh: self.w = bw; self.h = int(bw / asp)
        else: self.h = bh; self.w = int(bh * asp)
        self.x = 110 + (bw - self.w) // 2; self.y = 235 + (bh - self.h) // 2
        # strato fisso: logo, didascalia, cornice
        base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
        base.alpha_composite(logo(True, 200), (90, 60))
        text_sp(d, (110, 150), kicker, font('figb', 28), GIALLO, sp=5)
        pad = 12
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((self.x - pad, self.y - pad + 10, self.x + self.w + pad, self.y + self.h + pad + 10), 14, fill=(0, 0, 0, 120))
        base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((self.x - pad, self.y - pad, self.x + self.w + pad, self.y + self.h + pad), 12, fill=(255, 255, 255))
        cx = 1250
        text_sp(d, (cx, 300), "L'OPERA", font('figb', 26), GIALLO, sp=5)
        y = 350
        text_sp(d, (cx, y), self.aut.upper(), font('figb', 28), (170, 195, 235), sp=2); y += 56
        tt = self.tit
        for l in wrap(d, tt, font('brico', 54), 580):
            d.text((cx, y), l, font=font('brico', 54), fill=BIANCO); y += 64
        y += 14
        for l in wrap(d, self.dett, font('fig', 32), 580):
            d.text((cx, y), l, font=font('fig', 32), fill=(225, 233, 250)); y += 44
        self.base = base
    def frame(self, t):
        a = min(1.0, t / 0.4)
        z = self.z0 + (self.z1 - self.z0) * min(1.0, t / 25.0)
        cw, ch = self.src.width / z, self.src.height / z
        fx = min(max(self.focus[0] * self.src.width, cw / 2), self.src.width - cw / 2)
        fy = min(max(self.focus[1] * self.src.height, ch / 2), self.src.height - ch / 2)
        crop = self.src.crop((int(fx - cw / 2), int(fy - ch / 2), int(fx + cw / 2), int(fy + ch / 2))).resize((self.w, self.h), Image.BILINEAR)
        im = self.base.copy(); im.paste(crop.convert('RGBA'), (self.x, self.y))
        return im

def anim_frames(scenes, total):
    """scenes: [(t_inizio, oggetto)] oggetto = ImgScene | (label,big,small); generatore di fotogrammi"""
    n = fr(total); prev = None
    for k in range(n):
        t = k / FPS
        i = max(j for j, (t0, _) in enumerate(scenes) if t0 <= t + 1e-6)
        t0, sc = scenes[i]; lt = t - t0
        def draw(sc, lt):
            if isinstance(sc, ImgScene): return sc.frame(lt)
            return call_img(*sc, a=min(1.0, lt / 0.35))
        im = draw(sc, lt)
        if i > 0 and lt < 0.25:
            pt0, psc = scenes[i - 1]
            pim = draw(psc, t0 - pt0)
            im = Image.blend(pim, im, lt / 0.25)
        yield im

def build_anim(nome, voices, scenes, off=0.5, tail=0.9, extra=None):
    vend = max(o + dur(f) for f, o in voices)
    total = vend + tail; nfr = fr(total)
    au = mix([(f, o, 0) for f, o in voices] + (extra or []), nfr / FPS, B + f'a_{nome}.wav')
    compose(B + nome + '.mkv', nfr, au, base='bg', fg_gen=anim_frames(scenes, nfr / FPS))

def sc_times(vn, off, lst, pre=0.1):
    out = []; pos = 0
    for sub, obj in lst:
        i = TESTI[vn].find(sub, pos)
        if i < 0: raise KeyError((vn, sub))
        pos = i
        out.append((0.0 if sub is None else off + voce_tempi(vn, sub, i) - pre, obj))
    return out

SCENE = {
 1: [("La metropoli e la mente", ('Approfondimento', 'La metropoli e la mente', '')),
     ('Nei primi quindici', ("L'Impero tedesco", '67 milioni di abitanti', 'Berlino: centro di filosofi, artisti e architetti')),
     ('Ma la vita', ('La metropoli', "Iperstimola l'individuo", '')),
     ('I cittadini', ('Vicinanza forzata', 'Nei tram e nelle vie affollate', 'Si perde lo spazio personale')),
     ("Nasce l'agorafobia", ('Agorafobia', 'La paura delle folle e degli spazi aperti', '')),
     ('A Vienna', ('Sigmund Freud', 'Piantine per collegare le fobie agli spazi', 'Cura i pazienti affetti da nevrosi')),
     ('Nel millenovecentotré', ('Georg Simmel · Dresda, 1903', 'Tante relazioni superficiali', "L'abitante della metropoli scivola nella solitudine")),
     ('Gli espressionisti', ('Gli espressionisti', 'Portavoce di questa angoscia', ''))],
 2: [("Dalle Secessioni", ('Approfondimento', "Dalle Secessioni all'Espressionismo", '')),
     ('Gruppi di artisti', ('Le Secessioni', 'Artisti dissidenti contro le accademie ufficiali', '')),
     ('a Monaco', ('Le Secessioni', 'Monaco 1892 · Vienna 1897 · Berlino 1898', 'Tre città, un solo movimento di ribellione')),
     ("L'Impressionismo", ('Impressionismo', "Parte da ciò che l'artista vede fuori", 'e lo trasforma in un\'impressione')),
     ("L'Espressionismo sposta", ('Espressionismo', "Dall'estetica esteriore all'interiorità emotiva e spirituale", 'Una reazione molto violenta e personale')),
     ('Reagisce così', ('Contro il conformismo borghese', 'Forme distorte e colori antinaturalistici', 'Una forte carica polemica'))],
 3: [("Munch: la pittura", ('Approfondimento', "Munch: la pittura dell'anima", '')),
     ('Nel milleottocentoottantacinque', ImgScene('bambina', (0.5, 0.5), 1.0, 1.1)),
     ('Qui le proporzioni', ImgScene('bambina', (0.5, 0.35), 1.15, 1.3)),
     ('Nel milleottocentonovantatré', ImgScene('urlo', (0.5, 0.5), 1.0, 1.1)),
     ('Il cielo', ImgScene('urlo', (0.5, 0.2), 1.5, 1.7)),
     ('Al centro', ImgScene('urlo', (0.4, 0.55), 1.6, 1.8)),
     ('La diagonale', ImgScene('urlo', (0.5, 0.65), 1.2, 1.0))],
 4: [("Berlino secondo", ('Approfondimento', 'Berlino secondo Kirchner', '')),
     ('Nel millenovecentocinque', ('Die Brücke', 'In tedesco: il ponte', 'Dresda, 1905 · studenti di architettura come Ernst Ludwig Kirchner')),
     ('Nel millenovecentoquattordici', ImgScene('potsdamer', (0.5, 0.5), 1.0, 1.1)),
     ('Sullo sfondo', ImgScene('potsdamer', (0.5, 0.25), 1.6, 1.8)),
     ('In primo piano', ImgScene('potsdamer', (0.5, 0.75), 1.6, 1.8)),
     ('I colori lividi', ImgScene('potsdamer', (0.5, 0.5), 1.15, 1.0))],
 5: [("Il colore diventa", ('Approfondimento', 'Il colore diventa musica', '')),
     ('Der Blaue Reiter', ('Der Blaue Reiter', 'Il Cavaliere Azzurro · Monaco, 1911', 'Fondato da Vasilij Kandinskij e Franz Marc')),
     ('Nei Grandi cavalli azzurri', ImgScene('grandi', (0.5, 0.5), 1.0, 1.12)),
     ('Kandinskij, invece', ImgScene('imp3', (0.5, 0.5), 1.0, 1.12)),
     ('Con le improvvisazioni', ImgScene('comp7', (0.5, 0.5), 1.0, 1.15))],
 6: [("La sposa del vento", ('Approfondimento', 'La sposa del vento', '')),
     ('Tra il millenovecentotredici', ImgScene('sposa', (0.5, 0.5), 1.0, 1.1)),
     ('La donna dorme', ImgScene('sposa', (0.5, 0.5), 1.4, 1.6)),
     ('Egon Schiele', ImgScene('schiele', (0.5, 0.45), 1.0, 1.15))],
}
def build_S(n):
    vn = vname(f'A{n}_APPROF'); vf = voce(vn)
    scenes = [(0.0, SCENE[n][0][1])] + [(t, o) for t, o in sc_times(vn, 0.5, SCENE[n][1:])]
    # evita scene troppo lunghe senza cambiare: ok
    build_anim(f'S{n}', [(vf, 0.5)], scenes)

SPIEGONE = [
 ('S_SPIEGONE_1', [("Prima di ripartire", ('Ripasso', 'Cosa abbiamo visto nella Parte precedente', '')),
     ("Abbiamo cominciato", ("L'Impero tedesco", '67 milioni di abitanti', 'Berlino: filosofi, artisti e architetti')),
     ('La metropoli moltiplica', ('La metropoli', 'Disagio, alienazione e agorafobia', '')),
     ('Freud e Georg Simmel', ('Freud e Simmel', "Le nevrosi e la solitudine dell'individuo iperstimolato", '1907: nasce il Deutscher Werkbund')),
     ('Poi le Secessioni', ('Le Secessioni', 'Monaco, Vienna e Berlino', "L'Espressionismo: dall'estetica esteriore all'interiorità emotiva"))]),
 ('S_SPIEGONE_2', [("Poi i precursori", ('I precursori', 'James Ensor: maschere e scheletri', '')),
     ('Edvard Munch', ImgScene('bambina', (0.5, 0.5), 1.0, 1.1, 'RIPASSO')),
     ('L\'urlo', ImgScene('urlo', (0.5, 0.5), 1.0, 1.1, 'RIPASSO')),
     ('Pubertà', ImgScene('pubertà', (0.5, 0.5), 1.0, 1.1, 'RIPASSO')),
     ('Infine il gruppo', ('Die Brücke', 'Dresda, 1905 · Ernst Ludwig Kirchner', '')),
     ('Potsdamer Platz', ImgScene('potsdamer', (0.5, 0.5), 1.0, 1.1, 'RIPASSO')),
     ('Strada a Berlino', ImgScene('strada', (0.5, 0.5), 1.0, 1.1, 'RIPASSO')),
     ('Cinque donne', ImgScene('cinque', (0.5, 0.5), 1.0, 1.1, 'RIPASSO'))]),
]
def build_SP():
    v1 = voce('S_SPIEGONE_1'); v2 = voce('S_SPIEGONE_2'); o2 = 0.5 + dur(v1) + 0.8
    sc = [(0.0, SPIEGONE[0][1][0][1])]
    sc += sc_times('S_SPIEGONE_1', 0.5, SPIEGONE[0][1][1:])
    sc += sc_times('S_SPIEGONE_2', o2, SPIEGONE[1][1])
    build_anim('SP', [(v1, 0.5), (v2, o2)], sc)

if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a == 'SP': build_SP()
        else: build_S(int(a[1:]))
        print('ok', a, flush=True)
