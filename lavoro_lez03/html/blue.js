const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function bg(t){const a=t*0.18;const x1=30+25*Math.sin(a),y1=30+20*Math.cos(a*0.8),x2=75+20*Math.cos(a*0.7),y2=70+22*Math.sin(a*0.9);
 document.getElementById('bg').style.background=`radial-gradient(ellipse 60% 70% at ${x1}% ${y1}%,rgba(32,96,175,.55),rgba(11,21,48,0) 70%),radial-gradient(ellipse 50% 60% at ${x2}% ${y2}%,rgba(32,96,175,.35),rgba(11,21,48,0) 70%),#0B1530`}
const MATERIA_FOOT='';
