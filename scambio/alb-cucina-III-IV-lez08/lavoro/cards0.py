import zipfile,re,json,html
from xml.etree import ElementTree as ET
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
z=zipfile.ZipFile('/tmp/claude-0/s/954063192707/scratchpad/lez8/mat/Lezione 8/Lezione 8 - Men#U00f9.pptx')
sl=sorted([n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$',n)],key=lambda n:int(re.findall(r'\d+',n)[0]))
runs=[]  # (text,bold)
for n in sl[1:]:
    r=ET.fromstring(z.read(n))
    for p in r.iter('{%s}p'%ns['a']):
        for rr in p.findall('a:r',ns):
            t=rr.find('a:t',ns); rp=rr.find('a:rPr',ns)
            if t is None or t.text is None: continue
            runs.append((t.text,bool(rp is not None and rp.get('b')=='1')))
        runs.append(('\n',False))
txt=''.join(t for t,b in runs)
print(len(txt)); print(txt[:600].replace('\n','¶'))
json.dump(runs,open('runs.json','w'))
