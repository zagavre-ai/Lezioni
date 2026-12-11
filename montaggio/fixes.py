import re
REP=[(r"\bNies van der Ro?he\b","Mies van der Rohe"),(r"\bMies van der (Roe|Rue)\b","Mies van der Rohe"),(r"Sus Corbusier et\.*","Le Corbusier"),(r"\b[Ll]e [Cc]our?busier?e?\b","Le Corbusier"),(r"\b[Ll]e [Cc]orbus(e|ee|ie|iere)\b","Le Corbusier"),(r"\b[Ll]e [Cc]orbusier\b","Le Corbusier"),
 (r"\bAlvaralto\b","Alvar Aalto"),(r"\bAlvar Alto\b","Alvar Aalto"),(r"\bAlvaro Alto\b","Alvar Aalto"),(r"\b[Aa]rvar [Aa]lto\b","Alvar Aalto"),(r"\b[Aa]l [Vv]aralto\b","Alvar Aalto"),(r"\bAlto\b(?= (finlandese|e il))","Aalto"),
 (r"\bBruno Taud\b","Bruno Taut"),(r"\bTugend ?[Hh]ut\b","Tugendhat"),(r"\bTugend that\b","Tugendhat"),(r"\bTugend\b","Tugendhat"),(r"[Pp]aviglione","padiglione"),
 (r"\bSavo[ai]e?\b","Savoye"),(r"\bSavoyo\b","Savoye"),(r"\bSavoie\b","Savoye"),(r"\bSavoa\b","Savoye"),(r"\bPussy\b","Poissy"),
 (r"\bFalling Water\b","Fallingwater"),(r"\bThe Falling Water\b","Fallingwater"),(r"\bRobby House\b","Robie House"),(r"\b[Pp]ray Houses\b","Prairie Houses"),(r"\bMilran\b","Mill Run"),(r"\bKaufman\b","Kaufmann"),
 (r"\bGulliksing\b","Gullichsen"),(r"\bMairea a non Marco\b","Mairea a Noormarkku"),(r"Mondrian del D'estige","Mondrian, De Stijl"),(r"Destiny Mondial","De Stijl"),(r"\bFrank Lodwright\b","Frank Lloyd Wright"),(r"\bFrank Lod Wright\b","Frank Lloyd Wright"),(r"\bBright scelse\b","Wright scelse"),
 (r"\bTrascendalismo\b","Trascendentalismo"),(r"\b(Uh|Um|Uh|Mm-hmm)\b[,.]?\s*",""),(r"\bTaud\b","Taut"),(r"Zien Zien Lung","Hufeisensiedlung")]
DROP=re.compile(r"^\s*(We fin|So it|He's more|Okay|Dictum|Ora|Um|Uh|Mm-hmm|Y no|Che vogliamo|i soma)[.?]?\s*$",re.I)
def fix(t):
    for a,b in REP:t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
