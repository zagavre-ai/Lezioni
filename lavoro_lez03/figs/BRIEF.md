# Brief: cartamodelli in vettoriale (Lezione «Gonna», Laboratori tecnologici ed esercitazioni)

Regola della master (Sara, §8): tutti i cartamodelli e gli schemi della prof si RIDISEGNANO a mano in vettoriale (SVG con linee vere e testo vero),
scritte IDENTICHE a quelle della prof (stesse lettere dei punti, stesse diciture), colori originali, grandi, leggibili, mai tagliati.
VIETATO: usare come immagine l'originale della prof, ricalco automatico (vtracer, potrace ecc.), immagini raster dentro l'SVG.

## Materiale (sola lettura, non modificare nulla qui)
- Testo del PDF della prof, per pagina: /home/user/work/pdf.txt (righe «=== pN imgs=k»). Le misure e i passi di costruzione sono lì: usa SOLO quelle,
  riportale come le dice la prof (nessun calcolo tuo; se un numero non torna con un altro, riportalo com'è e scrivilo nel tuo rapporto).
- Immagini originali della prof (per vedere forma, lettere, colori): /home/user/work/img/p-PPP-NNN.png. Sono capovolte in verticale: aprile con PIL (ImageOps.flip) e guardale con Read.
  Le immagini 364x273 sono solo intestazioni: ignorale. Le figure da rifare sono i tracciati/mappe di trasformazione, le sagome e gli schemi di dettaglio (cintura, volant, passanti, dime...).
  Il «plat» (disegno piatto davanti/dietro) e il figurino acquerello NON vanno rifatti.
- Libreria: /home/user/work/figs/figlib.py (leggila: classe Fig, coordinate in CENTIMETRI, x a destra, y in basso, curve morbide, quote, auto-adattamento a 880x820 px,
  scritte dei punti 30 px). Esempio: /home/user/work/figs/fig_demo.py. Modello già fatto (vecchio, senza figlib): /home/user/work/b/fig_tubo.py.
- Anteprima: `cd /home/user/work/figs && python3 preview.py fig_tN [slug]` scrive /home/user/work/figs/prev/<slug>.png (tutti i passi visibili); guardala con Read e CONFRONTALA con l'originale
  della prof (forma, proporzioni, curve, lettere, colori, tratteggi). Iterare finché coincide. Una sola anteprima alla volta (c'è un blocco): non lanciare altri processi pesanti
  (ffmpeg, browser): la memoria è condivisa con altre sessioni.

## Cosa consegni, per ogni argomento assegnato N
File /home/user/work/figs/fig_tN.py con:
    from figlib import *
    FIGS=[dict(slug='TN_dietro', title='Il tracciato del dietro', build=fn, voice='FIG_N_DIETRO'), ...]
dove fn() ritorna f.build() = (steps, fr, say). Un FIG per ogni disegno distinto della prof (tracciato dietro, davanti, mappa di trasformazione, sagome, cintura/volant/passanti/dime
se disegnati da lei). Ogni figura: da 3 a 10 passi (f.step(chip, say) apre un passo; poi le primitive di quel passo). Il «chip» è la scritta sullo schermo (HTML breve, i numeri in cifre,
sigle rispiegate: «UA, cioè unità antropometrica»). «say» è la frase che la voce legge in quel passo: italiano semplice, frasi brevi, NUMERI IN LETTERE, nomi di punti come lettere
dette per esteso solo se serve («punto A»), nessun nome della docente, solo contenuti del PDF/della lezione. La voce di una figura dura circa 30-70 s.
Le figure devono essere ESATTE sulle misure (in cm reali, geometria fedele: perpendicolari, parallele, punti medi, archi con raggio vero). Lo stile segue la prof: contorni neri (INK),
trasformazioni in rosso (RED) se lei le disegna rosse, guide azzurre tratteggiate (CEL), punti e lettere in BLU, sagome nei colori della sua immagine.
Alla fine scrivi /home/user/work/figs/rapporto_tN.md: per ogni figura i punti verificati (coordinate in cm confrontate con il testo), le differenze residue rispetto alla prof, le anomalie
del materiale (numeri che non tornano, refusi nei punti). Non inventare: nel dubbio scrivi la domanda nel rapporto.
Non toccare altri file (nemmeno figlib.py, preview.py, scene.html). Lavora solo sui tuoi argomenti.
