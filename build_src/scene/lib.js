const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
window.EV=[];            // istanti in cui qualcosa si muove
window.ACT=function(t){ if(window.ALWAYS) return true; for(const e of window.EV){ const a=Array.isArray(e)?e[0]:e, d=Array.isArray(e)?e[1]:0.75; if(t>=a-0.05 && t<=a+d) return true;} return false; };
function bgDark(cv,t){ // fondo blu scuro animato (onde morbide), cheap
  const c=cv.getContext('2d'); c.fillStyle='#0B1530'; c.fillRect(0,0,1920,1080);
  for(let i=0;i<4;i++){ const x=960+Math.cos(t*0.25+i*1.7)*700, y=540+Math.sin(t*0.21+i*2.3)*380, r=520+60*Math.sin(t*0.3+i);
    const g=c.createRadialGradient(x,y,0,x,y,r); g.addColorStop(0,i%2?'rgba(32,96,175,0.38)':'rgba(255,230,0,0.10)'); g.addColorStop(1,'rgba(11,21,48,0)'); c.fillStyle=g; c.fillRect(0,0,1920,1080);} }
