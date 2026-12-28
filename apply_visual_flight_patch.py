from pathlib import Path
import sys

root = Path(sys.argv[1]).parent.parent
js_path = root / "src" / "main.js"
js = js_path.read_text()

marker = 'function pilotScore(m){'
if 'function drawFlightVisual()' not in js:
    visual = r'''let flightVisualCanvas=null,flightVisualCtx=null,flightVisualTick=0;
function setupFlightVisual(){
 const wrap=$("scene").parentElement;
 wrap.style.position="relative";wrap.style.isolation="isolate";
 flightVisualCanvas=document.createElement("canvas");flightVisualCanvas.id="flightVisual";
 flightVisualCanvas.style.cssText="position:absolute;inset:0;width:100%;height:100%;z-index:2;display:block;pointer-events:none";
 wrap.appendChild(flightVisualCanvas);flightVisualCtx=flightVisualCanvas.getContext("2d");
 const style=document.createElement("style");style.textContent="#scene{display:none!important} .scene-wrap:after{display:none!important} .scene-overlay{z-index:3} #flightVisual{display:block!important;visibility:visible!important;opacity:1!important}";document.head.appendChild(style);
 drawFlightVisual();
}
function drawFlightVisual(){
 if(!flightVisualCanvas||!flightVisualCtx)return;
 const c=flightVisualCanvas,ctx=flightVisualCtx,w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;
 const dpr=Math.min(2,window.devicePixelRatio||1);if(c.width!==Math.floor(w*dpr)||c.height!==Math.floor(h*dpr)){c.width=Math.floor(w*dpr);c.height=Math.floor(h*dpr)}
 ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,w,h);
 const f=flight,alt=f?Math.max(0,f.y):80,ground=h*.79,planeX=w*.31,planeY=ground-18-Math.min(alt,6500)*.045,pitch=f?f.pitch:0;
 const sky=ctx.createLinearGradient(0,0,0,h);sky.addColorStop(0,"#07182b");sky.addColorStop(.62,"#34708d");sky.addColorStop(1,"#b4d4d8");ctx.fillStyle=sky;ctx.fillRect(0,0,w,h);
 const sun=ctx.createRadialGradient(w*.78,h*.2,2,w*.78,h*.2,Math.min(w,h)*.23);sun.addColorStop(0,"#fff4cf88");sun.addColorStop(1,"#fff4cf00");ctx.fillStyle=sun;ctx.fillRect(0,0,w,h);
 const travel=f?f.x:0;for(let layer=0;layer<2;layer++){
  ctx.fillStyle=layer?"#d7e8ed55":"#e9f4f455";
  for(let i=0;i<7;i++){let x=((i*173-travel*(layer?.014:.028))%(w+220)+w+220)%(w+220)-100,y=h*(.16+layer*.17)+(i%3)*13,r=17+(i%4)*9;ctx.beginPath();ctx.ellipse(x,y,r*1.7,r*.55,0,0,Math.PI*2);ctx.ellipse(x-r*.7,y+3,r,r*.65,0,0,Math.PI*2);ctx.ellipse(x+r*.65,y+2,r*1.05,r*.7,0,0,Math.PI*2);ctx.fill();}
 }
 ctx.fillStyle="#284d4d";ctx.beginPath();ctx.moveTo(0,ground);for(let x=0;x<=w+10;x+=10){const y=ground-18-Math.sin((x+travel*.018)*.012)*13-Math.sin((x-travel*.009)*.027)*7;ctx.lineTo(x,y)}ctx.lineTo(w,h);ctx.lineTo(0,h);ctx.closePath();ctx.fill();
 ctx.fillStyle="#365b43";ctx.fillRect(0,ground,w,h-ground);
 for(let i=0;i<42;i++){const x=((i*71-travel*.11)%(w+40)+w+40)%(w+40),y=ground+7+(i%5)*7;ctx.fillStyle=i%2?"#66865a":"#496e4b";ctx.fillRect(x,y,3,2)}
 if(f){const rx=planeX+(5400-f.x)*.075,rEnd=planeX+(8500-f.x)*.075,ry=ground-2;
  if(rEnd>-20&&rx<w+30){const left=Math.max(-20,rx),right=Math.min(w+30,rEnd);ctx.fillStyle="#293746";ctx.beginPath();ctx.moveTo(left,ry-2);ctx.lineTo(right,ry-2);ctx.lineTo(right+Math.max(0,right-left)*.09,ry+22);ctx.lineTo(left-Math.max(0,right-left)*.09,ry+22);ctx.closePath();ctx.fill();
   ctx.strokeStyle="#d9e4e7";ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(left,ry-2);ctx.lineTo(left-Math.max(0,right-left)*.09,ry+22);ctx.moveTo(right,ry-2);ctx.lineTo(right+Math.max(0,right-left)*.09,ry+22);ctx.stroke();
   ctx.fillStyle="#f4f3dc";for(let x=left+10;x<right-3;x+=24)ctx.fillRect(x,ry+7,12,2);
   if(rx<w*.9&&rEnd>0){ctx.fillStyle="#fff";ctx.fillRect(rx+2,ry-7,3,8);ctx.fillRect(rx+10,ry-7,3,8)}
  }
 }
 ctx.save();ctx.translate(planeX,clamp(planeY,20,ground-8));ctx.rotate(-pitch);
 ctx.shadowColor="#07131d";ctx.shadowBlur=12;ctx.fillStyle="#dce9ef";ctx.strokeStyle="#102b40";ctx.lineWidth=1.4;
 ctx.beginPath();ctx.moveTo(-39,0);ctx.lineTo(-22,-4);ctx.lineTo(19,-3);ctx.lineTo(39,0);ctx.lineTo(20,4);ctx.lineTo(-24,4);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle="#6fc9df";ctx.beginPath();ctx.moveTo(-5,-3);ctx.lineTo(4,-13);ctx.lineTo(12,-13);ctx.lineTo(8,-3);ctx.closePath();ctx.fill();
 ctx.fillStyle="#4b8ca6";ctx.beginPath();ctx.moveTo(-23,-2);ctx.lineTo(-9,-20);ctx.lineTo(1,-20);ctx.lineTo(-4,-2);ctx.closePath();ctx.fill();
 ctx.beginPath();ctx.moveTo(-24,2);ctx.lineTo(-9,15);ctx.lineTo(1,15);ctx.lineTo(-4,2);ctx.closePath();ctx.fill();
 ctx.fillStyle="#a8d9e6";ctx.beginPath();ctx.moveTo(8,-2);ctx.lineTo(22,-7);ctx.lineTo(31,-6);ctx.lineTo(20,0);ctx.closePath();ctx.fill();ctx.restore();
 ctx.fillStyle="#061421aa";ctx.fillRect(12,h-35,Math.min(w-24,230),23);ctx.fillStyle="#bceaf1";ctx.font="10px monospace";
 const phase=!f?"READY · AIRCRAFT ON STANDBY":f.done?(f.landingStatus||"FLIGHT COMPLETE"):f.x>=2500?"FINAL APPROACH · LANDING":"AIRBORNE · AUTONOMOUS PILOT";ctx.fillText(phase,20,h-20);
}
'''
    if marker not in js: raise SystemExit("pilotScore marker missing")
    js = js.replace(marker, visual + marker, 1)

needle = '  drawScene();\n  if(f.done)'
if needle not in js: raise SystemExit("flight drawScene anchor missing")
js = js.replace(needle, '  drawScene();drawFlightVisual();\n  if(f.done)', 1)
needle = 'setupCanvas();drawScene();drawChart();updateWeights();'
if needle not in js: raise SystemExit("startup anchor missing")
js = js.replace(needle, 'setupCanvas();setupFlightVisual();drawScene();drawFlightVisual();drawChart();updateWeights();', 1)
js_path.write_text(js)
print("Added live side-view aircraft flight visualization.")
