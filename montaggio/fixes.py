import re
REP=[(r"\bPelizza\b|\bPeliz\b|\bPellizzi\b","Pellizza"),(r"\bSant'? ?Elia\b|\bSantelia\b|\bSan Telia\b","Sant'Elia"),(r"Mowbridge|Muibridge|Moibridge","Muybridge"),(r"\bBlau Rider\b","Blaue Reiter"),
 (r"\bKokoshka\b","Kokoschka"),(r"\bCampana\b","Campari"),(r"Giacomo Dottori","Gerardo Dottori"),(r"\bMarinetti\b","Marinetti"),(r"\b(Uh|Um|uh|um)\b,?\s*","")]
DROP=re.compile(r"^\s*(See|Yeah|Eccolo qua|Uh|Um)\.?\s*$",re.I)
def fix(t):
    for a,b in REP:t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
