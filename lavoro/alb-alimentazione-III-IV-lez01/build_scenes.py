# -*- coding: utf-8 -*-
import os, sys, json, subprocess, re
sys.path.insert(0, '/tmp/w/eng')
import spec, slides, scene as S, parts
from scene import *

P = f'{W}/pezzi'; os.makedirs(P, exist_ok=True)
ACQ = f'{W}/img_acq'

def jdur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

def finish(name, htmlstr, dur, audio_parts, fade='white'):
    v = render_video(htmlstr, name, dur, fade)
    a = mix_audio(name, audio_parts, dur)
    json.dump({'durata': dur, 'v': v, 'a': a}, open(f'{P}/{name}.json', 'w'))
    return dur

def done(name): return os.path.exists(f'{P}/{name}.json')

AP_ITEMS = {
1: [("Sai che", "Alimentazione e nutrizione non sono la stessa cosa."), ("L'alimentazione è l'atto", "Alimentazione: atto volontario e consapevole, influenzato da fattori biologici, psicologici e socio-culturali."),
    ("La nutrizione, invece", "Nutrizione: processi involontari e fisiologici con cui l'organismo digerisce, assorbe e utilizza i nutrienti."), ("Leonardo", "Leonardo da Vinci consigliava: «non mangiar senza voglia e cena leve».")],
2: [("Le piante sono", "Piante: organismi autotrofi, producono sostanze organiche da materia inorganica."), ("Noi siamo", "Noi: organismi eterotrofi, ricaviamo energia consumando altri organismi."),
    ("Il novantasette", "97% del corpo: ossigeno, carbonio, idrogeno e azoto."), ("Per funzionare", "Glucidi e protidi: 4 kcal/g · Lipidi: 9 kcal/g"),
    ("I micronutrienti", "Micronutrienti (vitamine e sali minerali): funzioni bioregolatrici e protettive.")],
3: [("Nel Neolitico", "Neolitico (circa 10.000-5.000 a.C.): da cacciatore-raccoglitore a produttore, con agricoltura e allevamento."),
    ("Nel millequattro", "1492: arrivano in Europa mais, pomodoro, patate, peperoni e fagioli."),
    ("Con la Rivoluzione", "Appert ideò l'appertizzazione, chiusura ermetica in contenitori riscaldati; Pasteur la pastorizzazione."),
    ("Nel Duemila", "2000: produzione sperimentale degli OGM, organismi geneticamente modificati.")],
4: [("Deve rispondere", "4 requisiti: principio nutritivo · commestibile · caratteristiche organolettiche accettabili · non tossico."),
    ("Per origine", "Per origine: minerale, vegetale, fungina, animale."), ("Dal punto", "Per tecnica: freschi, conservati, trasformati."),
    ("Per funzione", "Per funzione: energetici, plastici, regolativi protettivi."), ("Nel duemilatré", "2003: INRAN e MiPAAF propongono cinque gruppi di alimenti.")],
5: [("Il fabbisogno", "FE (fabbisogno energetico) = MB (metabolismo basale) × LAF (livello di attività fisica)"),
    ("L'indice", "IMC (indice di massa corporea) = peso (kg) ÷ altezza (m)²"), ("La giornata", "Colazione 20% · spuntino 5% · pranzo 40% · merenda 5% · cena 30%"),
    ("Gli adolescenti", "Adolescenti: glucidi 55%, lipidi 30%, protidi 15%"), ("Negli adulti", "Adulti: protidi 12%, glucidi 60%")],
6: [("proteine, zero", "Proteine: 0,9 g per kg di peso corporeo al giorno"), ("lipidi dal venti", "Lipidi: 20-30% delle calorie; grassi saturi sotto il 10%; colesterolo sotto 300 mg al giorno"),
    ("glucidi dal quarantacinque", "Glucidi: 45-60%; glucidi semplici sotto il 15%"), ("Le Linee Guida", "CREA: 13 direttive in 4 blocchi")],
7: [("riconosciuta", "Dieta Mediterranea: patrimonio immateriale dell'umanità UNESCO (2010)"), ("Privilegia", "Privilegia alimenti vegetali, cereali integrali, pesce e olio di oliva"),
    ("La dieta vegetariana", "Vegetariana: latte ovo, latto, ovo vegetariana"), ("Più dure", "Più dure: vegana, crudista, fruttariana"), ("Le diete drastiche", "Le diete drastiche vanno evitate: effetto yo-yo")],
8: [("In Italia", "In Italia: CREA, SINU e diversi ministeri"), ("il MASAF", "MASAF (ex MIPAAF) · MIMIT (ex MISE)"),
    ("EFSA", "EFSA: Autorità Europea per la Sicurezza Alimentare, sede a Parma"), ("l'OMS", "OMS · FAO (Roma) · FDA (Stati Uniti) · UNICEF")],
}
MAPM = {1: ["L'alimentazione ha", "un aspetto qualitativo", "e un aspetto quantitativo", "La nutrizione può", "eccessiva", "equilibrata", "carente"],
        2: ["Nutrienti ricchi", "Con il processo ossidativo", "diventano prodotti", "Questi diventano molecole", "Con l'anabolismo", "formano le macromolecole", "acidi nucleici", "Al centro"]}

def build(kind, a, pag, force=False):
    nm = f'{kind}{a if a is not None else ""}'
    if done(nm) and not force: return json.load(open(f'{P}/{nm}.json'))['durata']
    tr = f'{SUON}/trans.wav'
    if kind == 'titolo':
        d = 3.6
        return finish(nm, titolo_html(a, pag), d, [(f'{SUON}/titolo.wav', 0.3, 0)], 'white')
    if kind == 'quiz':
        d = 4.3
        return finish(nm, quiz_html(a, pag), d, [(f'{SUON}/quiz.wav', 0.5, 0)])
    if kind == 'pillola':
        n = f'PI{a}'; vd = vdur(n); v0 = 3.6
        L = sentences(TXT[n])[1:]
        marks = [x for x in L]
        ts = [v0 + (TXT[n].find(x) / len(TXT[n])) * vd * 0.96 for x in L]
        d = v0 + vd + 1.2
        h = dark_lines('Ripasso', spec.ARG[a][0], None, [esc(x) for x in L], ts, pag, y0=300, fs=40)
        return finish(nm, h, d, [(f'{SUON}/repaso.wav', 0.2, 0), (vpath(n)[0], v0, 0)])
    if kind == 'ap':
        n = f'AP{a}'; vd = vdur(n); v0 = 1.7
        its = AP_ITEMS[a]; tl = marker_times(n, [m for m, _ in its], v0)
        tl[0] = max(tl[0], v0 + 0.4)
        imgf = f'{ACQ}/IMG_A{a}.png'
        h = ap_html(a, imgf if os.path.exists(imgf) else None, [t for _, t in its], tl, pag)
        d = v0 + vd + 1.5
        return finish(nm, h, d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])
    if kind == 'mappa':
        n = f'MAP{a}'; vd = vdur(n); v0 = 1.7
        tl = marker_times(n, MAPM[a], v0)
        end = v0 + vd + 0.3
        h = mappa_html(a, tl, pag).replace(f'const END={tl[-1]+3.0};', f'const END={end:.2f};')
        d = end + 4.0
        return finish(nm, h, d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])

    if kind == 'cover':
        n = 'BENVENUTO'; vd = vdur(n); v0 = 1.2
        imgf = f'{ACQ}/IMG_COPERTINA.png'; imgf = imgf if os.path.exists(imgf) else None
        d = v0 + vd + 2.5
        return finish(nm, cover_html(pag, imgf), d, [(vpath(n)[0], v0, 0)])
    if kind == 'argomenti':
        n = 'ARGOMENTI'; vd = vdur(n); v0 = 1.7
        mk = ["Alimentazione e nutrizione.", "Nutrienti e metabolismo.", "La storia dell'alimentazione.", "Gli alimenti e le loro", "Il fabbisogno energetico e", "I LARN, cioè", "La Dieta Mediterranea", "Gli enti"]
        tl = marker_times(n, mk, v0)
        lines = [f'<b>{i+1}</b> · {esc(t)}' for i, t in enumerate(ARG_TXT)]
        d = v0 + vd + 2.0
        h = dark_lines('Gli argomenti', 'Che cosa vedremo', None, lines, tl, pag, y0=300, fs=34)
        return finish(nm, h, d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])
    if kind == 'spiegone':
        n = 'SPIEGONE'; vd = vdur(n); v0 = 1.7
        mk = ["Alimentazione e nutrizione:", "Nutrienti e metabolismo:", "La storia dell'alimentazione:", "Gli alimenti:", "Il fabbisogno energetico, cioè FE"]
        tl = marker_times(n, mk, v0)
        lines = ["Alimentazione e nutrizione: l'alimentazione è volontaria e consapevole; la nutrizione è involontaria e fisiologica.",
                 "Nutrienti e metabolismo: macronutrienti energetici, micronutrienti non energetici; catabolismo e anabolismo.",
                 "La storia dell'alimentazione: dal fuoco e dall'agricoltura alla pastorizzazione, fino agli OGM (organismi geneticamente modificati).",
                 "Gli alimenti: quattro requisiti e classificazioni per origine, tecnica e funzione; i cinque gruppi.",
                 "Il fabbisogno energetico (FE) = metabolismo basale (MB) × livello di attività fisica (LAF); IMC (indice di massa corporea); la distribuzione dei pasti."]
        imgs = [f'{SC}/mappa1_fine.png', f'{SC}/mappa2_fine.png', f'{slides.IMGD}/img16.png', f'{slides.IMGD}/img27.png', f'{slides.IMGD}/img35.png']
        d = v0 + vd + 2.0
        return finish(nm, spiegone_html(lines, imgs, tl, pag), d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])
    if kind == 'glossario':
        n = 'GLOSSARIO'; vd = vdur(n); v0 = 1.7; t = TXT[n]
        mk = ["Alimentazione:", "Nutrizione:", "Organismi eterotrofi:", "Macronutrienti:", "Micronutrienti:", "Metabolismo:", "Catabolismo:", "Anabolismo:", "Alimento:", "Fabbisogno energetico:", "Indice di massa corporea:", "LARN:", "OGM:"]
        pos = [t.find(m) for m in mk] + [len(t)]
        terms = []
        names = ["Alimentazione", "Nutrizione", "Organismi eterotrofi", "Macronutrienti", "Micronutrienti", "Metabolismo", "Catabolismo", "Anabolismo", "Alimento", "Fabbisogno energetico (FE)", "Indice di massa corporea (IMC)", "LARN", "OGM"]
        defs = {"LARN": "Livelli di Assunzione di Riferimento di Nutrienti ed energia", "OGM": "Organismi geneticamente modificati"}
        for i, m in enumerate(mk):
            body = t[pos[i] + len(m): pos[i + 1]].strip().rstrip('.')
            body = body[0].upper() + body[1:]
            terms.append([names[i], body + '.'])
        terms[9][1] = "Metabolismo basale (MB) per livello di attività fisica (LAF)."
        terms[10][1] = "Peso in chilogrammi diviso altezza in metri al quadrato."
        tl = marker_times(n, mk, v0)
        d = v0 + vd + 2.0
        return finish(nm, gloss_html(terms, tl, pag), d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])
    if kind == 'ripasso':
        n = 'RIPASSO_FINALE'; vd = vdur(n); v0 = 1.7
        mk = ["Alimentazione e nutrizione:", "Nutrienti e metabolismo:", "Storia:", "Alimenti:", "Fabbisogno energetico e", "LARN e Linee", "Dieta Mediterranea e", "Infine gli enti"]
        tl = marker_times(n, mk, v0)
        lines = ["<b>Alimentazione e nutrizione</b> · volontaria e consapevole / involontaria e fisiologica",
                 "<b>Nutrienti e metabolismo</b> · macronutrienti, micronutrienti, catabolismo e anabolismo",
                 "<b>Storia</b> · dal Neolitico agli OGM (organismi geneticamente modificati)",
                 "<b>Alimenti</b> · quattro requisiti; origine, tecnica e funzione",
                 "<b>Fabbisogno energetico</b> e distribuzione dei pasti",
                 "<b>LARN</b> (Livelli di Assunzione di Riferimento di Nutrienti ed energia) e Linee Guida del CREA",
                 "<b>Dieta Mediterranea</b> e diete vegetariane", "<b>Gli enti</b> che si occupano di alimentazione"]
        d = v0 + vd + 2.5
        h = dark_lines('Ripasso finale', 'Argomento per argomento', None, lines, tl, pag, y0=300, fs=34)
        return finish(nm, h, d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])
    if kind == 'verifica':
        n = 'VERIFICA'; vd = vdur(n); v0 = 1.7
        h = dark_lines('Verifica di sbarramento', 'Verifica finale', 'Per continuare serve almeno l\'80% di risposte giuste', [], [], pag)
        d = v0 + vd + 4.0
        return finish(nm, h, d, [(tr, 0.0, -6), (vpath(n)[0], v0, 0)])
    if kind == 'chiusura1':
        h = dark_lines('Fine della Parte 1', 'Continua nella Parte 2', 'I LARN, le Linee guida, la Dieta Mediterranea, gli enti, il glossario e la verifica finale', [], [], pag)
        return finish(nm, h, 6.0, [(f'{SUON}/finale.wav', 0.3, 0)])
    if kind in ('sigla', 'sigla_finale'):
        src = f'{W}/caputi/scambio/caputi/sigle/Sigla_Scienza_alimentazione_15s.mp4' if kind == 'sigla' else '/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
        v = f'{SC}/{nm}.mp4'; a = f'{SC}/{nm}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'scale=1920:1080:flags=lanczos,fps=30,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', v], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', a], check=True)
        d = jdur(v); json.dump({'durata': d, 'v': v, 'a': a}, open(f'{P}/{nm}.json', 'w')); return d
    raise SystemExit('tipo sconosciuto ' + kind)

if __name__ == '__main__':
    kind = sys.argv[1]; a = int(sys.argv[2]) if sys.argv[2] != '-' else None; pag = int(sys.argv[3])
    print(nm := f'{kind}{a}', round(build(kind, a, pag, force=len(sys.argv) > 4), 1))
