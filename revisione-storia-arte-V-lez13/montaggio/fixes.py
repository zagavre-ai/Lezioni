import re
REP=[(r"\bpian rosso\b","Biennio rosso"),(r"Giacomatte che ha denunciato","Giacomo Matteotti, che ha denunciato"),(r"Giacomatte","Giacomo Matteotti"),
 (r"\b(Terrani|Terragni|Peter Ragni|Pirranni|Terrag)\b","Terragni"),(r"Peter Ragni","Terragni"),(r"De Kirch\b|De Kirrico|De Kirico|Giorgio Chiri\b|Giorgio Chirico|De Chirico|Kirrico","de Chirico"),
 (r"Giorgio de Chirico","Giorgio de Chirico"),(r"\bCarrat\b|\bCarrà\b","Carrà"),(r"apollo del bel vedere|La pollo del bel vedere|apollo del Belvedere","Apollo del Belvedere"),
 (r"musoliniana","mussoliniana"),(r"bulvar di Osman","boulevard di Haussmann"),(r"boulevard a Parigi","boulevard a Parigi"),(r"\bEur\b","EUR"),(r"\bE 42\b","E42"),
 (r"patti lateranensi","Patti Lateranensi"),(r"Mars Roma|marzo su Roma","Marcia su Roma"),(r"marcia su Roma","Marcia su Roma"),(r"fasci italiani di combattimento","Fasci italiani di combattimento"),
 (r"\bcasa del fascio\b","Casa del Fascio"),(r"\bVia Principe Umber\.?","via Principe Umberto."),(r"\bbotticino\b","Botticino"),(r"\bAntonio Gramsci\b","Antonio Gramsci"),
 (r"\bsarfatti\b","Sarfatti"),(r"\bfelice Casorati\b","Felice Casorati"),(r"\bErnesto Treccani\b","Ernesto Treccani"),(r"\bpiazza della Loggia\b","piazza della Loggia"),
 (r"\bsalto un attimo la metafisica\b","salto un attimo la metafisica"),(r"\b(Uh|Um|uh|um|Mm-hmm|Mm|Yeah)\b[,.]?\s*",""),(r"\bPiacentini\b","Piacentini"),(r"\bBorgo Pioce\b","Borgo Pio"),
 (r"\bLittoria\b","littoria"),(r"Savinio","Savinio"),(r"Caprutta","Ca' Brutta"),(r"nella caprutta","nella Ca' Brutta"),(r"\bin Sant'Angelo\b","Sant'Angelo"),(r"Castel Sant'Angelo","Castel Sant'Angelo")]
DROP=re.compile(r"^\s*(Uh|Um|Mm|Mm-hmm|Yeah|Okay|Ecco|Bene|The|Fori|Qui|Giusto per capire|D|Eccolo qua)\.?\s*$",re.I)
def fix(t):
    for a,b in REP:t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
