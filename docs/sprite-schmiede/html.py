import base64,json
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
o='/mnt/data/skruz-sprites/'
def schlank(f):
    d=json.load(open(o+f));return json.dumps({k:[a['zeile'],a['bilder'],a['fps']] for k,a in d['animationen'].items()})
h='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Skruz lebt</title><style>
*{box-sizing:border-box}body{margin:0;background:#0d0a08;color:#e6d8b8;font:16px/1.4 "Oswald","Arial Narrow",sans-serif}main{max-width:560px;margin:auto;padding:14px}
h1{font-size:24px;color:#e0a02c;text-align:center;margin:4px 0 10px;font-weight:500}h2{font-size:16px;color:#a8977a;font-weight:500;margin:18px 0 6px}
canvas{display:block;width:100%;image-rendering:pixelated;border:4px solid #4b413a;background:#15181a}
.t{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:10px}button{min-height:46px;background:#241d18;color:#e6d8b8;border:2px solid #5d5148;font:inherit;cursor:pointer}
button:hover{background:#30261f}button:focus-visible{outline:3px solid #e0a02c}button[aria-pressed=true]{border-color:#86b341;color:#c6e07c}.b{grid-column:1/-1}</style></head><body><main>
<h1>Skruz Gammelzeh</h1><canvas id="n" width="387" height="274" role="img" aria-label="Skruz in Nahansicht"></canvas>
<div class="t" id="t"></div><h2>Kampfgröße 96 × 128, links und rechts gespiegelt</h2><canvas id="k" width="387" height="140" role="img" aria-label="Skruz in Kampfgröße"></canvas></main><script>
const B={},Q={grund:"@G",nf:"@NF",nb:"@NB",kf:"@KF",kb:"@KB"},N=@JN,K=@JK;for(const k in Q){B[k]=new Image();B[k].src=Q[k]}
const ruhig=matchMedia('(prefers-reduced-motion: reduce)').matches;let akt='idle',seit=0,bio=true;
const L=[['idle','Stehen'],['walk','Laufen'],['melee','Kloppen'],['ranged','Werfen'],['hit','Treffer'],['death','Umfallen']],t=document.getElementById('t'),kn={};
const zeig=()=>{for(const k in kn)kn[k].setAttribute('aria-pressed',k===akt);bk.setAttribute('aria-pressed',bio);bk.textContent=bio?'Bionik: an':'Bionik: aus'};
for(const [k,n] of L){const b=kn[k]=document.createElement('button');b.textContent=n;b.onclick=()=>{akt=k;seit=performance.now();zeig()};t.append(b)}
const bk=document.createElement('button');bk.className='b';bk.onclick=()=>{bio=!bio;zeig()};t.append(bk);zeig();
const g=document.getElementById('n').getContext('2d'),h=document.getElementById('k').getContext('2d');
function mal(c,b,A,a,ms,w,H,x,y,sp){const [z,n,f]=A[a],i=ruhig&&a==='idle'?0:a==='death'?Math.min(n-1,Math.floor(ms/1000*f)):Math.floor(ms/1000*f)%n;c.save();c.translate(x,y);if(sp)c.scale(-1,1);c.drawImage(b,i*w,z*H,w,H,-w/2,-H+6*H/128,w,H);c.restore()}
function bild(now){const ms=Math.max(0,now-seit),dauer={melee:600,ranged:600,hit:500,death:2600}[akt];if(dauer&&ms>dauer){akt='idle';seit=now;zeig()}
const m=Math.max(0,now-seit);if(B.grund.complete)g.drawImage(B.grund,0,0);g.fillStyle='rgba(0,0,0,.4)';g.beginPath();g.ellipse(193,262,akt==='death'?80:52,7,0,0,7);g.fill();
const n=bio?B.nb:B.nf,k=bio?B.kb:B.kf;if(n.complete)mal(g,n,N,akt,m,192,256,193,262);
h.fillStyle='#2b2420';h.fillRect(0,0,387,140);if(k.complete){mal(h,k,K,akt,m,96,128,70,130);mal(h,k,K,akt,m,96,128,193,130,true);mal(h,B.kf,K,akt==='idle'?'walk':akt,m,96,128,316,130,true)}requestAnimationFrame(bild)}
requestAnimationFrame(bild);</script></body></html>'''
for k,v in {'@G':b('kulisse.png'),'@NF':b(o+'skruz-nah-fleisch.png'),'@NB':b(o+'skruz-nah-bionik.png'),'@KF':b(o+'skruz-kampf-fleisch.png'),'@KB':b(o+'skruz-kampf-bionik.png'),'@JN':schlank('skruz-nah.json'),'@JK':schlank('skruz-kampf.json')}.items(): h=h.replace('"'+k+'"','"'+v+'"') if k[1]!='J' else h.replace(k,v)
open('/mnt/data/Skruz-lebt.html','w').write(h)
# Hex-Prototyp: Grot nutzt den Atlas
p='/mnt/data/Krawallgotchi-Hex-Prototyp.html';s=open(p,encoding='utf-8').read()
assert 'ATLAS' not in s
def r(a,c):
    global s
    assert s.count(a)==1,a;s=s.replace(a,c)
r('function figur(x, y, s, pose, fr, flash) {\n','''// Einheiten mit fertigem Atlas nach Sprite-Vertrag v2. Neue Einheit = ein Eintrag mehr.
const ATLAS = { grot: { src: "'''+b(o+'skruz-kampf-fleisch.png')+'''", anim: '''+schlank('skruz-kampf.json')+''' } };
for (const k in ATLAS) { const a = ATLAS[k]; a.bild = new Image(); a.bild.onload = () => { a.da = true; }; a.bild.src = a.src; }
const POSE = { idle: 'idle', gehen: 'walk', angriff: 'melee', schuss: 'ranged', treffer: 'hit' };
function atlasFigur(a, x, y, pose, now, dir, flash, p) {
  const [z, n, f] = a.anim[POSE[pose] || 'idle'], i = p === undefined ? Math.floor(now / 1000 * f) % n : Math.min(n - 1, Math.floor(p * n));
  const h = S * 2.9, w = h * 0.75;
  g.save(); g.translate(x, y); if (dir < 0) g.scale(-1, 1); if (flash > 0) g.globalAlpha = 1 - flash * 0.4;
  g.drawImage(a.bild, i * 96, z * 128, 96, 128, -w / 2, -h * 122 / 128, w, h); g.restore();
}
function figur(x, y, s, pose, fr, flash, dir, p0) {
  const at = ATLAS[s.typ.id]; if (at && at.da) return atlasFigur(at, x, y, pose, performance.now() + s.id * 137, dir, flash, p0);
''')
r("pose: p < 0.35 ? 'angriff' : 'idle', dir","pose: ATLAS[byId(e.von).typ.id] ? 'schuss' : p < 0.35 ? 'angriff' : 'idle', p, dir")
r("pose: 'angriff', dir: Math.sign(Z.q - A.q) || 1 };\n      if (p > 0.5)","pose: 'angriff', p, dir: Math.sign(Z.q - A.q) || 1 };\n      if (p > 0.5)")
r("v.flash || 0);","v.flash || 0, v.dir || (s.seite === 'ork' ? 1 : -1), v.p);")
open(p,'w',encoding='utf-8').write(s)
