import math,subprocess
from playwright.sync_api import sync_playwright
H='''<html><body style="margin:0;width:1920px;height:1080px;overflow:hidden;background:linear-gradient(135deg,#0B1530,#14306b)">
<div id=a style="position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,#2060AF88,#2060AF00 70%)"></div>
<div id=b style="position:absolute;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,#FFE60044,#FFE60000 70%)"></div>
<div id=c style="position:absolute;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,#4F8FE055,#4F8FE000 70%)"></div>
<script>function render(t){const w=t/12*2*Math.PI;
const P=(id,x,y,ax,ay,ph)=>{const e=document.getElementById(id);e.style.left=(x+ax*Math.sin(w+ph))+'px';e.style.top=(y+ay*Math.cos(w*1+ph))+'px'};
P('a',-100,-200,260,160,0);P('b',1250,500,220,180,2);P('c',700,420,300,140,4)}</script></body></html>'''
open('/work/build/bg.html','w').write(H)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','/work/build/bg_blue.mp4'],stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080});pg.goto('file:///work/build/bg.html')
    for i in range(360):
        pg.evaluate(f'render({i/30})'); ff.stdin.write(pg.screenshot(type='png'))
ff.stdin.close();ff.wait()
