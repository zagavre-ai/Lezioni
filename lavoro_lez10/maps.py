from tpl import *
def bul(*x): return '|'.join('• '+a for a in x)
MAPS = {
 'M1': ("Il linguaggio verbale: una specificità umana",
   N("IL LINGUAGGIO VERBALE",'root',0,
     G("è", N("la capacità|di comunicare|con le parole",'key',1), N("una specificità|dell'essere|umano",'key',2)),
     G("è reso possibile da", N("laringe",'key',3,G(None,N("l'emissione|di suoni",'leaf',3,lab="per")),lab=None), N("cervello",'key',4,G(None,N("la produzione|linguistica e la|comprensione|dei significati",'leaf',4,lab="per")))),
     G("è alla base di", N("tutte le lingue",'key',5,G(None,N("sistemi|comunicativi fatti|di parole|e di regole",'leaf',5,lab="che sono")))))),
 'M2': ("Le caratteristiche del linguaggio verbale",
   N("IL LINGUAGGIO VERBALE",'root',0,
     G("è costituito da",
       N("fonemi",'key',0,G(None,N("emissioni sonore|semplici",'leaf',0,lab="che sono"))),
       N("morfemi",'key',1,G(None,N("unità minime|di significato",'leaf',1,lab="che sono"))),
       N("parole",'key',2,G(None,N("insiemi di morfemi|dotati di|significato",'leaf',2,lab="che sono"))),
       N("frasi",'key',3,G(None,N("insiemi di parole|dotati di|significato",'leaf',3,lab="che sono")))))),
 'M4': ("Come si sviluppa il linguaggio verbale?",
   N("LO SVILUPPO DEL LINGUAGGIO VERBALE",'root',0,
     G("segue", N("tre tappe",'key',0,G(None,N(bul("lo sviluppo fonetico","lo sviluppo morfologico","lo sviluppo semantico"),'seq',0,lab="che sono")))),
     G("può essere generato da",
       N("sollecitazioni|dell'ambiente",'key',1,G(None,N("la teoria|comportamentista|di Skinner",'leaf',1,lab="secondo"))),
       N("un “programma”|innato",'key',2,G(None,N("la teoria|generativista|di Chomsky",'leaf',2,lab="secondo")))))),
 'M5': ("Quali sono i principali disturbi del linguaggio verbale?",
   N("I DISTURBI DEL LINGUAGGIO",'root',0,
     G("possono essere",
       N("disturbi|centrali",'key',0,G(None,N("le afasie",'key',0,G(None,N("la produzione|o la|comprensione",'leaf',0,lab="che compromettono")),lab="come"))),
       N("disturbi della|produzione",'key',1,G(None,N("la balbuzie",'key',1,lab="come"))),
       N("disturbi della|comprensione",'key',2,G("come",N("le agnosie",'key',2,G(None,N("i suoni",'leaf',2,lab="che riguardano"))),N("le asemie",'key',2,G(None,N("i segni",'leaf',2,lab="che riguardano"))))),
       N("conseguenza|di una|deprivazione|linguistica",'cons',3)))),
 'MF': ("Lo sviluppo del linguaggio",
   N("LO SVILUPPO DEL LINGUAGGIO",'root',0,
     G(None, N("una serie|di fasi",'key',0,G(None,N(bul("vocalizzazioni","lallazione","olofrasi","frasi binarie","frasi telegrafiche"),'seq',0,lab="che è caratterizzata da")),lab="avviene attraverso")),
     G("è stato studiato da",
       N("Skinner",'key',1,G(None,N("si impara a parlare|per effetto delle|sollecitazioni|dell'ambiente",'leaf',1,lab="secondo cui"))),
       N("Chomsky",'key',2,G(None,N("esiste un|“programma” innato|per l'acquisizione|del linguaggio",'leaf',2,lab="secondo cui")))),
     G(None, N("disturbi|del linguaggio",'key',3,G(None,N(bul("centrali","della produzione|  linguistica","della comprensione|  di suoni e segni"),'cons',3,lab="che si distinguono in")),lab="può essere|compromesso da")))),
}
def nsteps(root):
    m=[0]
    def w(n):
        m[0]=max(m[0],n['m'])
        for g in n['ch']:
            for c in g['nodes']: w(c)
    w(root); return m[0]+1
if __name__=="__main__":
    import sys
    for k,(t,r) in MAPS.items():
        print(k, mappa(f'/tmp/claude-0/s/lav/out/map_{k}.png',t,r,99))
