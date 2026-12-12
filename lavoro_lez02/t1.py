from core import Browser
import json
d={'dark':1,'kick':'ARGOMENTO','title':'Struttura e composizione della lana','sub':'Chimica applicata'}
with Browser() as B:
    B.load('scene/kscene.html'); 
    B.pg.on('pageerror',lambda e:print('ERR',e))
    B.pg.evaluate("d=>setData(d)",d); B.pg.evaluate("render(2)"); B.pg.screenshot(path='/tmp/t1.png')
