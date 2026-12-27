# Aggiunge i bottoni ad anello (cerchio esterno, anello interno grigio, punto) alla fig21
import re
B=[(63.2,130.6),(81.8,130.6),(63.2,146.1),(81.8,146.1),(63.2,164.7),(81.8,164.7),(73.1,400.3)]
g='<g class="bottoni">'
for x,y in B:
    g+=(f'<circle cx="{x}" cy="{y}" r="2.7" fill="none" stroke="#111" stroke-width="0.8"/>'
        f'<circle cx="{x}" cy="{y}" r="1.4" fill="none" stroke="#777" stroke-width="0.35"/>'
        f'<circle cx="{x}" cy="{y}" r="0.5" fill="#111"/>')
g+='</g>'
p='../fig21.svg'; s=open(p).read()
s=re.sub(r'<g class="bottoni">.*?</g>','',s)
s=s.replace('</svg>',g+'</svg>'); open(p,'w').write(s)
# etichette: misura dell'originale (inchiostro DAVANTI x58-90 y310-315, DIETRO x61-87 y609-615)
s=open(p).read()
s=re.sub(r'<text x="[\d.]+" y="[\d.]+" font-size="[\d.]+"( font-weight="400" fill="#6f6f6e")( textLength="[\d.]+" lengthAdjust="spacing")?>DAVANTI',
 r'<text x="58" y="315.5" font-size="7.6"\1 textLength="32" lengthAdjust="spacing">DAVANTI',s)
s=re.sub(r'<text x="[\d.]+" y="[\d.]+" font-size="[\d.]+"( font-weight="400" fill="#6f6f6e")( textLength="[\d.]+" lengthAdjust="spacing")?>DIETRO',
 r'<text x="61" y="615.5" font-size="7.6"\1 textLength="26" lengthAdjust="spacing">DIETRO',s)
open(p,'w').write(s)
