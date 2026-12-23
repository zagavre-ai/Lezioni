import json,re
MATERIA="Ideazione, progettazione e industrializzazione dei prodotti di moda"
TITOLO="Il costume alto medievale"
GROUPS=json.load(open('/work/build/groups.json'))
GT={0:19.1,1:30.2,2:44.9,3:57.9,4:69.3,5:101.2,6:132.0,7:149.6,8:172.4,9:188.7,10:199.7,11:227.6,
12:236.6,13:247.3,14:294.8,15:311.1,16:356.2,17:None,18:375.6,19:398.9,20:424.4,21:477.9,22:490.1,23:533.8,24:548.7,25:555.8,26:618.3,27:636.6,
28:721.7,29:737.1,30:746.2,31:791.4,32:831.5,33:860.2,34:None,35:873.3,36:901.3,37:None,38:927.2,39:957.7,40:990.3,41:1012.3,42:None,
43:1057.1,44:1088.5,45:1126.4,46:1147.2,47:1166.0,48:1202.9,49:1219.9,50:1228.4,51:1251.8,52:1288.5,
53:1312.4,54:1379.2,55:None,56:1393.2,57:1435.5,58:1480.6,59:1497.6,60:1577.5,
61:1595.4,62:1629.1,63:1640.5,64:1660.2,65:1678.9,66:1710.2,67:1725.1,68:1750.3,69:1767.6,70:1791.8,71:1830.4,72:1879.6,73:1888.6,74:1917.8,75:1965.6,76:2001.8,77:2046.2,
78:2086.7,79:2119.1}
FIX=[("bibbia di Noailles","Bibbia di Noailles"),("evangeliario di Ottone","Evangeliario di Ottone"),("vangeli di Ottone III","Vangeli di Ottone III"),("san Martino","San Martino")]
def fix(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
# argomenti
ARG=[ # n, titolo breve, parole chiave
 (1,"I Longobardi in Italia",["Alboino","Pavia","Teodolinda","Liutprando","Cividale del Friuli"]),
 (2,"L'abbigliamento dei Longobardi",["Tibialia","Subucula","Crocina","Exercitalis","Scramasax"]),
 (3,"Carlo Magno e i Carolingi",["Sacro Romano Impero","Legge suntuaria","Sago veneto","Glizzum","Dalmatica"]),
 (4,"Soldato, corte e donne",["Brunìa","Umbone","Dignitario","Monaca","Badessa"]),
 (5,"La dinastia ottoniana",["Incastellamento","Ottoni","Pallio","Mitata","Clamide"]),
 (6,"Dal Medioevo alla moda di oggi",["Cividale del Friuli","Penulae","Paco Rabanne","Figurini","Cartelle colori"]),
]
# immagini (pptx media) : (file, gruppo_inizio, gruppo_fine, tempo di comparsa(None=al gruppo)) per argomento
IMG={
 'image2.jpeg':(20,23,None),'image3.png':(25,26,None),'image4.png':(27,27,None),
 'image5.png':(38,38,None),'image6.png':(39,41,None),'image7.png':(48,49,None),'image8.png':(51,52,None),
 'image9.png':(53,54,None),'image10.jpeg':(56,57,None),'image11.jpeg':(59,60,None),
 'image12.png':(72,75,None),'image13.png':(76,77,2014.8),'image14.png':(76,77,2023.5),'image15.png':(76,77,2046.2),'image16.png':(76,77,2046.5),
 'image17.jpeg':(78,78,None),'image18.png':(79,79,2108.2),'image19.jpeg':(79,79,2119.1),
}
