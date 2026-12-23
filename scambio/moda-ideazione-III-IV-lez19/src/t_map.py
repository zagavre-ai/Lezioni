import sys; from scenes import *
key=sys.argv[1]; n={'M1':6,'M2':6,'M3':6}[key]
voci=[f'{key}_C']+[f'{key}_B{i}' for i in range(1,6)]
T=json.load(open('/work/voci/testi_voci.json')); T={x['nome']:x['testo'] for x in T}
testi=[T[v] for v in voci]
he=[min(2.0,max(0.8,len(t.split('.')[0])/14)) for t in testi[1:]]
h,steps,D,aud=mappa(key,voci,testi,he,99)
# solo anteprima ultimo frame
open('/work/build/pg_test.html','w').write(h)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080});pg.goto('file:///work/build/pg_test.html');pg.wait_for_timeout(300)
    pg.evaluate(f"setSteps({json.dumps(steps)},{D})");pg.evaluate(f"render({D-1})");pg.screenshot(path=f'/work/build/fr/map_{key}.png');br.close()
print(D)
