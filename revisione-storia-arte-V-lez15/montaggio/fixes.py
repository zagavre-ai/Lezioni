import re
REP=[(r"\b(?:[Ll]e )?(?:Corbousier|Corbusiere|Corbusi|Cousier|Corbuseir)\b","Le Corbusier"),(r"\bNies van der Roo?ghe\b","Mies van der Rohe"),(r"\bNies\b","Mies"),
 (r"Hearts of This Century","Art of This Century"),(r"Google (?:Night Muse\w*|Nine Museum)|Guggen Eye Museum|Gura Museum","Guggenheim Museum"),(r"Frank Cloud Wright","Frank Lloyd Wright"),
 (r"fondazione di Brasile","fondazione di Brasilia"),(r"\bBurry\b","Burri"),(r"\b(?:Fauter|Fautrie)\b","Fautrier"),(r"Bartel Bouquet Fleury","Bertelé, bouquet fleuri"),(r"Candinsky","Kandinsky"),
 (r"Velasquez","Velázquez"),(r"ghernica","Guernica"),(r"\bJacks Pollock","Jackson Pollock"),(r"Harald Rosenberg","Harold Rosenberg"),(r"Vinaville","Vinavil"),(r"Fan de Vinis","Femme de Venise"),
 (r"L'Omky Marge|l'Omky Marge","L'homme qui marche"),(r"Fernaleger","Fernand Léger"),(r"\bEstigi\b","De Stijl"),(r"\bNiemer\b","Niemeyer"),(r"\b[Pp]iano (?:in a casa|Vina casa|Vin a casa)\b","piano INA-Casa"),
 (r"\b(?:Uh|Um|uh|um)\b,?\s*",""),(r"arte informale","Arte Informale"),(r"espressionismo astratto","Espressionismo astratto"),(r"action painting","Action Painting"),(r"color fiel painting","Color Field Painting")]
DROP=re.compile(r"^\s*(Uh|Um|Mm\.?|Yeah\.?|Ehm\.\.\.|Get|Right\?|Or so\.?|Eh)\s*$",re.I)
def fix(t):
    for a,b in REP:t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
