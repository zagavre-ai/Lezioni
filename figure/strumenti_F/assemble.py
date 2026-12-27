import re,sys
GAP=40
def dims(s):
    m=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s); return float(m.group(1)),float(m.group(2))
def inner(s):
    s=re.sub(r'^<svg[^>]*>\n?','',s.strip()); return re.sub(r'</svg>$','',s)
def assemble(out,files):
    parts=[open(f).read() for f in files]; D=[dims(p) for p in parts]
    W=max(d[0] for d in D); H=sum(d[1] for d in D)+GAP*(len(D)-1)
    body=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}" width="{W:g}" height="{H:g}" font-family="Figtree, sans-serif">','<rect width="100%" height="100%" fill="#ffffff"/>']
    y=0
    for i,(p,d) in enumerate(zip(parts,D),1):
        body.append(f'<svg id="fig{i}" x="0" y="{y:g}" width="{d[0]:g}" height="{d[1]:g}" viewBox="0 0 {d[0]:g} {d[1]:g}" overflow="hidden">{inner(p)}</svg>'); y+=d[1]+GAP
    body.append('</svg>'); open(out,'w').write('\n'.join(body)+'\n')
    return W,H
if __name__=='__main__':
    for n,k in [(11,3),(12,2),(13,2),(14,2)]:
        print(n,assemble(f'capo{n}.svg',[f'capo{n}_fig{i}.svg' for i in range(1,k+1)]))
