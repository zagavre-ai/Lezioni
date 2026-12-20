import ui
sp=dict(kick='01 · ECONOMIA DI ACQUISIZIONE',title="La nascita dell'agricoltura e la rivoluzione neolitica",kw=['Mezzaluna fertile','Domesticazione','Economia produttiva'],cards=[('Il passaggio chiave:',"circa 10.000 anni fa, nel Vicino Oriente (nella Mezzaluna fertile), l'umanità è passata da un'economia di acquisizione a un'economia produttiva."),('La domesticazione:',"l'agricoltura si è sviluppata insieme alla selezione e domesticazione di specie vegetali (come i cereali) e animali."),('Un processo lungo:',"non è stato un cambiamento improvviso, ma una trasformazione graduale avvenuta in tempi diversi anche in altre aree del mondo (Cina, America centrale e meridionale).")])
with ui.R() as r:
    print(r.slide(sp,1,4,'/home/user/lav/build/t1.png'))
