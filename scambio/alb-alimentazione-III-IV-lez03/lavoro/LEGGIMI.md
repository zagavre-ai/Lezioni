Lavoro lez03 Alimentazione (18/12). Pipeline in /home/work (ricreabile):
1 estrai_da_release.py -> mat/ (2 video, pdf, xlsx); 2 trascrivi.py -> trasc/v1,v2; aud/a1,a2.wav 16k mono
3 taglia.py (tagli pause) ; master.py (tondo ripulito 268px + audio) ; 4 topics.py, cards.py, align.py, render_slides.py (slide PNG), compose.py (segmento per argomento)
5 blu.py (schede titolo/quiz/verifica), kore.py (scene con voce Kore: pillola, approfondimento, glossario...)
Mancano: voci Kore (richieste alla master), acquerelli, montaggio finale, dispensa, controlli.

STATO 18/12 11:15: segmenti prof nel tondo con card (t0..t9, ~54 min) FATTI in /home/work/seg (ricreabili: compose.py, uno alla volta: ffmpeg usa molta RAM se parallelo).
Schede blu titolo/quiz/verifica in /home/work/blu (blu.py). Scena Kore (kore.py) provata con voce vecchia.
Da fare quando arrivano voci e immagini: copertina+INTRO1, approfondimenti AP1-9, pillole PIL1-9, quiz (jingle +0,5 s), glossario, ripasso finale, SPIEGONE (apre Parte 2), verifica (xlsx prof, 11 domande; nel foglio «Saccarosio» ripetuto due volte), sigla, assemblaggio 2 Parti (Parte 1 fino al riso), dispensa+PDF, vtt, timeline, controllo_rapido, agente separato, RAPPORTO.
