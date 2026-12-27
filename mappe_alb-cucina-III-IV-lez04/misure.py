import json,sys
for n in sys.argv[1:]:
    c=json.load(open(f'uscita_{n}/controllo.json'))
    print('mappa',n,c['problemi'])
    for k,r in c['box'].items(): print(f"  {k:3} x={r['x']:.0f} y={r['y']:.0f} w={r['w']:.0f} h={r['h']:.0f} dx={r['x']+r['w']:.0f} dy={r['y']+r['h']:.0f}")
