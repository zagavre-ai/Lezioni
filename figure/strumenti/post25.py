# fig25: quadrettatura come rette vere (misurata sull'originale) + bottoni del collo ad anello
import re
H=(51.2,109.1,168.95,227.65,287.2,348.65,405.85,465.35,526.8); V=(312.8,416.3,519.9)
g='<g class="griglia" stroke="#000" fill="none">'
for y in H: g+=f'<line x1="312.8" y1="{y}" x2="519.9" y2="{y}" stroke-width="1.7"/>'
for x,w in zip(V,(2.2,2.4,2.1)): g+=f'<line x1="{x}" y1="51.2" x2="{x}" y2="526.8" stroke-width="{w}"/>'
g+='</g><g class="bottoni">'
for cx,cy in ((134.1,107.5),(133.4,118.1)):
    g+=f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="none" stroke="#333" stroke-width="0.6"/>'
g+='</g>'
p='../fig25.svg'; s=open(p).read()
s=re.sub(r'<g class="griglia".*?</g><g class="bottoni">.*?</g>','',s,flags=re.S)
s=s.replace('</svg>',g+'</svg>'); open(p,'w').write(s)
