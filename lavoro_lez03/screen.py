import json,re
TXT=json.load(open('/home/user/w/wt_voci/scambio/moda-chimica-III-IV-lez03/testi_voci.json'))
R=[("Bombix","Bombyx"),("dal settanta all'ottanta per cento","dal 70 all'80%"),("dal venti al ventotto per cento","dal 20 al 28%"),
("da quattordici a venti micron","da 14 a 20 micron"),("seicento-settecento metri","600-700 metri"),("millecinquecento","1500"),
("intorno al venti per cento","intorno al 20%"),("fino a centotrenta gradi","fino a 130 °C"),("a centosettanta","a 170 °C"),
("fino al novanta per cento","fino al 90%"),("fino al trenta per cento","fino al 30%"),("fino a novanta gradi","fino a 90 °C"),
("a circa ottanta gradi","a circa 80 °C"),("al venti per cento","al 20%"),("zero virgola zero cinque grammi per quattrocentocinquanta metri","0,05 grammi per 450 metri"),
("da ottocento a 1500 metri","da 800 a 1500 metri"),("in circa quattro giorni","in circa 4 giorni"),("cento chili","100 chili"),("quindici-venti chili","15-20 chili"),("sedici chili","16 chili"),
("dodici ore","12 ore"),("fino a novanta gradi","fino a 90 °C"),("a 100 gradi","a 100 °C")]
def scr(name):
    out=[]
    for s in TXT[name]:
        for a,b in R: s=s.replace(a,b)
        out.append(s)
    return out
