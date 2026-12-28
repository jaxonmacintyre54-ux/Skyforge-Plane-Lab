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
# Switch to a live 3D rendering of the evolved aircraft.
js = js.replace(
 'style.textContent="#scene{display:none!important} .scene-wrap:after{display:none!important} .scene-overlay{z-index:3} #flightVisual{display:block!important;visibility:visible!important;opacity:1!important}"',
 'style.textContent="#scene{display:block!important;visibility:visible!important;opacity:1!important} .scene-wrap:after{display:none!important} .scene-overlay{z-index:3} #flightVisual{display:none!important}"'
)
old='gl.useProgram(drawScene.program);const d=best?best.design:defaults(),scale=flight?clamp(1+flight.y/6000,.8,2.2):1;'
new='gl.useProgram(drawScene.program);const d=flight?flight.d:(best?best.design:defaults()),altitude=flight?clamp(flight.y/1200,0,6):0,pitchAngle=flight?flight.pitch:0;'
if old not in js: raise SystemExit('design selection anchor missing')
js=js.replace(old,new,1)
old='function tri(a,b,c,color){[...a,...b,...c].forEach(v=>vertices.push(v));for(let i=0;i<3;i++)colors.push(...color)}'
new='''function transformPlanePoint(p){const c=Math.cos(pitchAngle),s=Math.sin(pitchAngle);return [p[0]*c-p[1]*s,p[0]*s+p[1]*c+altitude,p[2]]}
 function tri(a,b,c,color){[...transformPlanePoint(a),...transformPlanePoint(b),...transformPlanePoint(c)].forEach(v=>vertices.push(v));for(let i=0;i<3;i++)colors.push(...color)}
 function worldQuad(a,b,c,d0,color){[...a,...b,...c,...a,...c,...d0].forEach(v=>vertices.push(v));for(let i=0;i<6;i++)colors.push(...color)}'''
if old not in js: raise SystemExit('triangle helper anchor missing')
js=js.replace(old,new,1)
needle=' // main wing with taper\n'
runway=''' // 3D runway approaches the plane as the aircraft travels.
 const runwayX=flight?clamp((5400-flight.x)/500,-8,28):8;
 worldQuad([runwayX,0,-3],[runwayX+18,0,-3],[runwayX+18,0,3],[runwayX,0,3],[.18,.22,.25]);
 for(let rx=runwayX+1;rx<runwayX+18;rx+=3)worldQuad([rx,.012,-.08],[rx+1.2,.012,-.08],[rx+1.2,.012,.08],[rx,.012,.08],[.88,.88,.78]);
'''
if needle not in js: raise SystemExit('wing anchor missing')
js=js.replace(needle,runway+needle,1)

# Add solid 3D aircraft volume plus a low-poly world around the flight path.
const marker = ' // main wing with taper\\n';
const scenery = ` // Rolling 3D terrain surrounding the runway.
 const terrainShift=flight?flight.x*.012:0;
 for(let side of [-1,1]){
  for(let i=0;i<8;i++){
   const x=-10+i*4-terrainShift%4,z=side*(5+i%3*1.4),h=.25+(i%4)*.22;
   worldQuad([x,0,z],[x+4,0,z],[x+4,h,z+side*2],[x,h,z+side*2],[.20+(i%2)*.035,.34+(i%3)*.025,.20]);
   worldQuad([x,0,z],[x,h,z+side*2],[x+4,h,z+side*2],[x+4,0,z],[.24,.39,.23]);
  }
 }
 // Distant layered hills give the camera a real horizon and depth.
 for(let i=0;i<9;i++){
  const x=-15+i*4-(flight?flight.x*.004:0),z=sideSign(i)*18,y=.4+(i%4)*.35;
  worldQuad([x,0,z],[x+5,0,z],[x+3,y,z],[x+1,y+.45,z],[.20,.32,.30]);
  worldQuad([x+1,y+.45,z],[x+3,y,z],[x+5,0,z],[x+5,0,z+1],[.27,.39,.34]);
 }
 // Puffy low-poly clouds, built from multiple 3D facets.
 for(let i=0;i<7;i++){
  const cx=-12+i*4.3-(flight?flight.x*.006:0),cy=4.1+(i%3)*1.15,cz=(i%2? -1:1)*(7+(i%3)*2);
  const puff=(x,y,z,r)=>{
   const top=[x,y+r,z],bottom=[x,y-r,z],front=[x,y,z+r],back=[x,y,z-r],left=[x-r,y,z],right=[x+r,y,z];
   const white=[.78,.88,.91];
   worldQuad(top,left,front,right,white);worldQuad(top,right,back,left,[.68,.80,.85]);
   worldQuad(bottom,front,left,back,[.63,.76,.81]);worldQuad(bottom,right,front,back,[.73,.84,.88]);
  };
  puff(cx,cy,cz,1.0);puff(cx+1.05,cy+.18,cz,.78);puff(cx-.9,cy+.08,cz,.72);
 }
 // A rounded, tapered fuselage with visible side, top and underside faces.
 const bodyRings=[[-1.85,.025],[-1.45,.105],[.85,.14],[1.45,.085],[1.72,.018]];
 for(let k=0;k<bodyRings.length-1;k++){
  const [xa,ra]=bodyRings[k],[xb,rb]=bodyRings[k+1],N=8;
  for(let j=0;j<N;j++){
   const a=j*Math.PI*2/N,b=(j+1)*Math.PI*2/N;
   const p1=[xa,Math.cos(a)*ra,Math.sin(a)*ra],p2=[xa,Math.cos(b)*ra,Math.sin(b)*ra];
   const p3=[xb,Math.cos(b)*rb,Math.sin(b)*rb],p4=[xb,Math.cos(a)*rb,Math.sin(a)*rb];
   tri(p1,p2,p3,[.58,.68,.74]);tri(p1,p3,p4,[.72,.80,.84]);
  }
 }
 // Raised cockpit canopy and a thicker, cambered wing core.
 tri([.38,.135,-.09],[.94,.105,-.08],[.83,.25,0],[.20,.55,.70]);
 tri([.38,.135,.09],[.83,.25,0],[.94,.105,.08],[.30,.68,.80]);
 const halfSpan=Math.max(1.4,Math.min(4.2,(d.span||8)*.22));
 const wingFront=-.48,wingBack=.12,wingTop=.035,wingBottom=-.075;
 for(let side of [-1,1]){
  const z0=0,z1=side*halfSpan;
  tri([wingFront,wingTop,z0],[wingBack,wingTop,z0],[wingBack,wingTop*.65,z1],[.66,.75,.80]);
  tri([wingFront,wingTop,z0],[wingBack,wingTop*.65,z1],[wingFront-.08,wingTop*.7,z1],[.77,.84,.88]);
  tri([wingFront,wingBottom,z0],[wingBack,wingBottom,z1],[wingBack,wingBottom,z0],[.32,.42,.49]);
  tri([wingFront,wingBottom,z0],[wingFront-.08,wingBottom,z1],[wingBack,wingBottom,z1],[.43,.54,.61]);
  tri([wingFront,wingTop,z0],[wingFront-.08,wingTop*.7,z1],[wingFront-.08,wingBottom,z1],[.50,.61,.68]);
  tri([wingBack,wingTop,z0],[wingBack,wingBottom,z0],[wingBack,wingBottom,z1],[.38,.49,.56]);
 }
`;
if (!js.includes(marker)) throw new Error("main wing marker missing in game source");
js=js.replace(marker,scenery+marker,1);
old='const view=(yaw,pitch,dist)=>{let cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);let eye=[cy*cp*dist,sp*dist,sy*cp*dist];let z=eye.map(v=>v/Math.hypot(...eye)),x=[z[2],0,-z[0]],xl=Math.hypot(...x);x=x.map(v=>v/xl);let y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]];return new Float32Array([x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(z[0]*eye[0]+z[1]*eye[1]+z[2]*eye[2]),1])};'
new='const view=(yaw,pitch,dist,centerY=0)=>{let cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);let rel=[cy*cp*dist,sp*dist,sy*cp*dist],z=rel.map(v=>v/Math.hypot(...rel)),x=[z[2],0,-z[0]],xl=Math.hypot(...x);x=x.map(v=>v/xl);let y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]],eye=[rel[0],centerY+rel[1],rel[2]];return new Float32Array([x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-(x[0]*eye[0]+x[1]*eye[1]+x[2]*eye[2]),-(y[0]*eye[0]+y[1]*eye[1]+y[2]*eye[2]),-(z[0]*eye[0]+z[1]*eye[1]+z[2]*eye[2]),1])};'
if old not in js: raise SystemExit('camera function anchor missing')
js=js.replace(old,new,1)
js=js.replace('v=view(orbit.yaw,orbit.pitch,11/orbit.zoom),mvp=mat(proj,v)','v=view(orbit.yaw,orbit.pitch,11/orbit.zoom,altitude),mvp=mat(proj,v)',1)
js=js.replace('drawGrid(gl,drawScene.program,pLoc,cLoc,mat,proj,v);','drawGrid(gl,drawScene.program,pLoc,cLoc,mat,proj,v,0);',1)
js=js.replace('function drawGrid(gl,program,pLoc,cLoc,mat,proj,v){','function drawGrid(gl,program,pLoc,cLoc,mat,proj,v,groundY=0){',1)
js=js.replace('verts.push(-12,-1.8,i,12,-1.8,i,i,-1.8,-12,i,-1.8,12)','verts.push(-12,groundY,i,12,groundY,i,i,groundY,-12,i,groundY,12)',1)
js_path.write_text(js)
print("Added live side-view aircraft flight visualization.")
