from pathlib import Path
import sys

root = Path(sys.argv[1]).parent.parent
js_path = root / "src" / "main.js"
html_path = root / "index.html"
js = js_path.read_text()
html = html_path.read_text()

replacements = [
('function pilotControl(p,speed,vy,pitch,omega,fuelPct){if(!p)return {pitchAccel:-.8*(pitch-Math.atan2(vy,Math.max(1,speed))),throttle:1};const desiredPitch=clamp(.035+(p.climbRate-vy)*p.climbGain+(p.cruiseSpeed-speed)*p.speedGain,-.12,.24);const pitchAccel=(desiredPitch-pitch)*p.pitchGain-omega*p.pitchDamp;const speedError=p.cruiseSpeed-speed;const throttle=clamp(p.throttleBias+speedError*.012-p.fuelSave*(1-fuelPct),.38,1.12);return {pitchAccel,throttle}}',
'''function pilotControl(p,speed,vy,pitch,omega,fuelPct,x=0,y=80){
 const landing=x>=2500,targetSpeed=landing?32:(p?p.cruiseSpeed:62);
 if(landing){const remaining=Math.max(1,6500-x),targetVy=-clamp(y/remaining*speed,.45,2.2),desiredPitch=clamp((targetVy-vy)*.035+(targetSpeed-speed)*.004,-.16,.10);return {pitchAccel:(desiredPitch-pitch)*2.8-omega*1.8,throttle:clamp(.52+(targetSpeed-speed)*.022,.22,.82),landing:true};}
 if(!p)return {pitchAccel:-.8*(pitch-Math.atan2(vy,Math.max(1,speed))),throttle:1,landing:false};
 const desiredPitch=clamp(.035+(p.climbRate-vy)*p.climbGain+(p.cruiseSpeed-speed)*p.speedGain,-.12,.24),pitchAccel=(desiredPitch-pitch)*p.pitchGain-omega*p.pitchDamp,speedError=p.cruiseSpeed-speed,throttle=clamp(p.throttleBias+speedError*.012-p.fuelSave*(1-fuelPct),.38,1.12);return {pitchAccel,throttle,landing:false}
}
function landingResult(x,y,vx,vy,pitch){if(y>2||y<-.8)return null;const speed=Math.hypot(vx,vy),sink=-vy;return x>=5400&&x<=8500&&speed>=18&&speed<=48&&sink>=-1&&sink<=3.2&&pitch>=-.16&&pitch<=.16?'LANDED':'CRASHED'}'''),
('const mass=empty+fuel,control=pilotControl(pilot,speed,vy,pitch,omega,fuel/fuel0),thrust=', 'const mass=empty+fuel,control=pilotControl(pilot,speed,vy,pitch,omega,fuel/fuel0,x,y),thrust='),
('if(y<0||vx<2||fuel<=0||!Number.isFinite(y)||!Number.isFinite(vx))break;', "const touchdown=landingResult(x,y,vx,vy,pitch);if(touchdown){var landingStatus=touchdown;break;}if(y<0||vx<2||fuel<=0||x>8500||!Number.isFinite(y)||!Number.isFinite(vx)){landingStatus='CRASHED';break;}"),
('return {distance,maxAlt,maxSpeed,fuelLeft:fuel,fuelUsed,efficiency,time:t,stallTime,peakLift,peakDrag,forces:lastForces,empty,mass:empty+fuel0,stability};', "return {distance,maxAlt,maxSpeed,fuelLeft:fuel,fuelUsed,efficiency,time:t,stallTime,peakLift,peakDrag,forces:lastForces,empty,mass:empty+fuel0,stability,landed:landingStatus==='LANDED',landingStatus:landingStatus||'NO LANDING'};"),
('const fitness=score(m)*100 + stability*2.5+structural*1.5;', 'const fitness=score(m)*100 + (m.landed?18:-18) + stability*2.5+structural*1.5;'),
('flight={d,entry,pilot:pilotBest,x:0,y:80,vx:42,vy:2.0,pitch:d.incidence*Math.PI/180,omega:0,fuel:d.fuel,t:0,maxAlt:80,maxSpeed:32,range:0,done:false,forces:', 'flight={d,entry,pilot:pilotBest,x:0,y:80,vx:42,vy:2.0,pitch:d.incidence*Math.PI/180,omega:0,fuel:d.fuel,t:0,maxAlt:80,maxSpeed:32,range:0,done:false,landingStatus:null,forces:'),
('const control=pilotControl(f.pilot,speed,f.vy,f.pitch,f.omega,f.fuel/f.d.fuel);', 'const control=pilotControl(f.pilot,speed,f.vy,f.pitch,f.omega,f.fuel/f.d.fuel,f.x,f.y);'),
('if(f.y<0||f.vx<2||f.fuel<=0||!Number.isFinite(f.y)){f.done=true;break}', "const touchdown=landingResult(f.x,f.y,f.vx,f.vy,f.pitch);if(touchdown){f.done=true;f.landingStatus=touchdown;break;}if(f.y<0||f.vx<2||f.fuel<=0||f.x>8500||!Number.isFinite(f.y)){f.done=true;f.landingStatus='CRASHED';break}"),
('if(f.done){$("flightState").textContent="FLIGHT COMPLETE";$("flightNote").textContent=`Flight ended after ${f.t.toFixed(1)} seconds. Range: ${f.range.toFixed(0)} m.`;', 'if(f.done){$("flightState").textContent=f.landingStatus||"FLIGHT COMPLETE";$("flightNote").textContent=`${f.landingStatus||"Flight ended"} after ${f.t.toFixed(1)} s · ${f.range.toFixed(0)} m traveled.`;'),
('function pilotScore(m){return score(m)*100-Math.min(22,m.stallTime*.22)+Math.min(5,m.time*.015)}', 'function pilotScore(m){return score(m)*100+(m.landed?35:-35)-Math.min(22,m.stallTime*.22)+Math.min(5,m.time*.015)}'),
('const f=flight;updateFlightUI({altitude:', 'const f=flight;if(!f.done&&f.x>=2500){$("flightState").textContent="FINAL APPROACH";$("flightNote").textContent="AI landing sequence: reducing speed, controlling descent, flaring, and targeting the runway.";}updateFlightUI({altitude:'),
('Autonomous AI pilot is controlling pitch and throttle · drag to orbit the camera.', 'AI pilot is flying the route, then must approach and touch down inside the runway · drag to orbit.')
]
for old, new in replacements:
    if old not in js:
        raise SystemExit("Patch anchor missing in main.js: " + old[:100])
    js = js.replace(old, new, 1)

html = html.replace(
'Watch one AI evolve aircraft designs while a separate AI pilot learns how to control pitch, climb, speed, and throttle in the flight simulator.',
'Watch one AI evolve aircraft designs while a second AI learns to fly the route, manage its approach, flare, and land on the runway. A missed or unsafe landing counts as a crash.'
)
html = html.replace(
'The pilot will evolve its own control strategy as aircraft generations are tested.',
'The pilot must complete the flight and make a safe runway landing. Crashes and missed runways reduce its fitness.'
)
html = html.replace(
'Learns pitch control, climb rate, cruise speed, throttle use, and fuel conservation.',
'Learns cruise flight, then switches to approach speed, descent control, flare, and safe touchdown.'
)
html = html.replace(
'Simplified, deterministic flight dynamics: 2D translational and pitch motion, stall limits, induced drag, fuel burn, and CG-dependent stability. The 3D view visualizes the simulated aircraft.',
'Simplified flight dynamics with lift, drag, thrust, gravity, fuel burn, stall limits, CG stability, final-approach descent, landing-speed control, flare, and a defined runway touchdown zone. Unsafe touchdowns and missed runways count as crashes.'
)
html_path.write_text(html)
js_path.write_text(js)
print("Applied autonomous landing patch.")
