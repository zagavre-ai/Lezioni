import re
from main import *
REPL = [("Bellelu","Benelux"),("bacalau","bacalhau"),("baccalau","baccalà"),("Ciuriko","chouriço"),("Si salpicao","salpicão"),("Cheio Serra dei Streia","queijo Serra da Estrela"),("Cheio Serra d\\w+ \\w+","queijo Serra da Estrela"),
 ("Keio di Azetau","queijo de Azeitão"),("Hamon iberico deboyota","jamón ibérico de bellota"),("Soriso","chorizo"),("tabreless","cabrales"),("mancego","manchego"),("pen chucalate","pain au chocolat"),
 ("Alkembert","camembert"),("al Roquef e al Robloxon","al roquefort e al reblochon"),("Fourgras","foie gras"),("Cedar, Silton, Sed Derby e Glust Gluster","cheddar, stilton, sage derby e gloucester"),
 ("Sun Roast","Sunday roast"),("boustel","wurstel"),("frit and soup","Frittatensuppe"),("Tough Spitz","Tafelspitz"),("Weiner Schnijzel","Wiener Schnitzel"),("Smorbroad","smørrebrød"),
 ("tentazione di Json","tentazione di Jansson"),("Skyre","skyr"),("Astar Pumpungur","astapurpungur"),("krauti","crauti"),("borst","borscht"),("Culiebac","kulibiac"),("Poiowski","pojarski"),
 ("sarmal\\b","sarmale"),("cevacci","ćevapčići"),("Mesedes","mezedes"),("suflachi","souvlaki"),("gheros kebab","gyros kebab"),("humus","hummus"),("tagin\\b","tajine"),("macrund","makroud"),
 ("baclavas","baklavas"),("pokchoi","pak choi"),("chiake","shiitake"),("Pepe Sician","pepe di Sichuan"),("involchini","involtini"),("Iaosi","jiaozi"),("onzen","honzen"),("acchitorie","yakitori"),
 ("Gardamomo","cardamomo"),("\\bghe\\b","ghee"),("l'Asi\\b","il lassi"),("panerro","paneer"),("Pacora","pakora"),("tandori","tandoori"),("ticamasala","tikka masala"),("ocra","okra"),
 ("Cevi C","ceviche"),("Feijoda","feijoada"),("Dulce Delèche","dulce de leche"),("picania","picanha"),("ciarrasco","churrasco"),("cimiciurri","chimichurri"),("alapegno e abanero","jalapeño e habanero"),
 ("inche e azteca","inca e azteca"),("casiario","caseario"),("Melle Prugne","mele e prugne"),("bacalao","baccalà"),("Nordic cuisine","Nordic cuisine"),("mitelle","Mitteleuropa"),("Trozio","")]
def fix(t):
    for a, b in REPL: t = re.sub(a, b, t, flags=re.I)
    t = re.sub(r'\s+', ' ', t).strip()
    return t
def vt(t): h, r = divmod(t, 3600); m, r = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, m, r)
def blocks(text, t0, t1, maxc=42):
    w = text.split(); lines = []; cur = ''
    for x in w:
        if len(cur) + len(x) + 1 > maxc and cur: lines.append(cur); cur = x
        else: cur = (cur + ' ' + x).strip()
    if cur: lines.append(cur)
    out = []
    for i in range(0, len(lines), 2): out.append('\n'.join(lines[i:i + 2]))
    tot = sum(len(b) for b in out) or 1; acc = 0; res = []
    for b in out:
        a = t0 + (t1 - t0) * acc / tot; acc += len(b); res.append((a, t0 + (t1 - t0) * acc / tot, b))
    return res
def make(starts_s, CLv, outp):
    cues = []
    S = trasc()
    for k, c in enumerate(CLv):
        s0 = starts_s[k] / FPS
        if 'iv' in c:
            for i in range(c['a'], c['b'] + 1):
                sg = S[i]; txt = fix(sg['testo'])
                if len(re.sub(r'[^A-Za-zÀ-ÿ]', '', txt)) < 4: continue
                a = s0 + chunk_t(c['iv'], sg['inizio']); b = s0 + chunk_t(c['iv'], sg['fine'])
                if b - a < 0.3: continue
                cues += blocks(txt, a, b)
    for k, c in enumerate(CLv):   # voci Kore (testo noto)
        s0 = starts_s[k] / FPS
        for a_, off in c['audio']:
            pass
    return cues
