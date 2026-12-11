import re
REP=[(r"\b(Osman|Ossman|Hausman|Oussmann)\b","Haussmann"),(r"\b(Serà|Sera|Sorat|Soha|Sourat|Seurà|Sur|Serat|Sorà)\b","Seurat"),(r"\bGogin\b","Gauguin"),(r"\bGogan\b","Gauguin"),(r"\bGogh\b","Gogh"),
 (r"\b(Sesone|Sezan|Sésant|Sesan|Sezanne|Sazan|Cesan|Sean|Sezanna)\b","Cézanne"),(r"\b(Clomone|Colmone|Clomonet|Clomon|Clod Monet)\b","Monet"),(r"\bMon ?[Mm]art[ei]?\b","Montmartre"),(r"\bMomad\b","Montmartre"),(r"\bMomatra\b","Montmartre"),(r"\bMomart\b","Montmartre"),
 (r"\b(Mulé en Rouge|Mulin Rouge|Mule Rouge|Mulle Rouge|Mole Rose|Mulé Rouge|Moule Rouge|Mullein rouge|Mulein Rouge|Mullein Rouge|Mulin rouge)\b","Moulin Rouge"),(r"\bLe Chanoir\b","Le Chat Noir"),(r"\bChanoir\b","Chat Noir"),
 (r"\b(Talus Lutrek|Tolus Lutrek|Toulouse Lutrek|Tulus Lutrek)\b","Toulouse-Lautrec"),(r"\bToulouse\b","Toulouse-Lautrec"),(r"\b(Plaspigal|Pla spigare|Place Pigal|Plas Pigal)\b","Place Pigalle"),
 (r"\bVillumière\b","Ville lumière"),(r"\bVillumier\b","Ville lumière"),(r"\bVille lumière\b","Ville lumière"),(r"\bTorre Eifel\b","Torre Eiffel"),(r"\bTurrifel\b","Tour Eiffel"),
 (r"\bPintamp\b","Printemps"),(r"\bChevreux\b","Chevreul"),(r"\bAsmere\b","Asnières"),(r"\bGrand Jat\b","Grande-Jatte"),(r"\bGrande Jat\b","Grande-Jatte"),(r"\bSignac\b","Signac"),(r"\bSigna\b","Signac"),
 (r"\bMaupassant\b","Maupassant"),(r"\bsutemp\b","Le Temps"),(r"\bsullatamp\b","su Le Temps"),(r"\bnell'Osman\b","nell'Haussmann"),
 (r"\bNuenen\b","Nuenen"),(r"\bSaint Remy\b","Saint-Rémy"),(r"\bSaint-Remy\b","Saint-Rémy"),(r"\bSaint Victor\b","Sainte-Victoire"),(r"\bSaint-Victoire\b","Sainte-Victoire"),(r"\bAix en Provence\b","Aix-en-Provence"),
 (r"\bBernard\b","Bernard"),(r"\bMedardo Rosso\b","Medardo Rosso"),(r"\bMetardo Rosso\b","Medardo Rosso"),(r"\bMardardo Rosso\b","Medardo Rosso"),(r"\bMetardo\b","Medardo"),(r"\bpost[ -]?impressionisti\b","post-impressionisti"),
 (r"\b(Uh|Um|uh|um|Mm|mm|Mmm)\b,?\s*",""),(r"\bBull\.?\b","")]
DROP=re.compile(r"^\s*(Mm+|Yeah\.?|Um|Uh|Oh call me|Cordum|Pueta|But|Bull|Luminoso|Un tempo)\.?\s*$",re.I)
def fix(t):
    for a,b in REP:t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
