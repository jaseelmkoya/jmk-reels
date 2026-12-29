// 3D surroundings. Floor / table top is always y = 0, hero objects stand at z ≈ 0, camera looks towards −z.
// The upper part of every scene is kept calm because the hook text sits there.
import { T, V, M, E, rnd, seed, mesh, rbox, glass, glow, bokeh, tex, sky, sun } from './base.js';
const hemi = (s, a, b, k) => s.add(new T.HemisphereLight(a, b, k));
function woodTex(base, dark, planks = 5) {
  const t = tex(2048, 1024, (x, w, h) => { x.fillStyle = base; x.fillRect(0, 0, w, h); const ph = h / planks;
    for (let p = 0; p < planks; p++) { x.save(); x.beginPath(); x.rect(0, p * ph, w, ph); x.clip(); x.globalAlpha = rnd(0, .16); x.fillStyle = dark; x.fillRect(0, p * ph, w, ph);
      for (let i = 0; i < 46; i++) { x.globalAlpha = rnd(.05, .22); x.strokeStyle = dark; x.lineWidth = rnd(1, 4); const y = p * ph + rnd(0, ph), a = rnd(2, 9), f = rnd(.001, .004), q = rnd(0, 6); x.beginPath(); for (let u = 0; u <= w; u += 24) x.lineTo(u, y + a * Math.sin(u * f * 6.28 + q)); x.stroke(); }
      x.restore(); x.globalAlpha = .55; x.fillStyle = '#1a0d05'; x.fillRect(0, p * ph - 2, w, 4); } x.globalAlpha = 1; });
  t.wrapS = t.wrapT = T.RepeatWrapping; return t;
}
const shadowless = o => { o.traverse(c => { c.castShadow = false; }); return o; };
export const ENV = {
  // Classroom green board with wooden frame, chalk tray and a teacher's desk in front
  board(s, o = {}) {
    seed(o.seed || 3); hemi(s, 0xfff3dc, 0x3a2a1c, 1.1); sun(s, [-6, 13, 12], 2.3, 0xffe9c8);
    s.add(mesh(new T.PlaneGeometry(90, 40), M(0xb98f62, .95, 0), 0, 8, -4.4));
    const w = o.w || 11.6, h = o.h || 11.6, cy = o.cy || 7.75;
    const bt = tex(2048, 1740, (x, W, H) => { const g = x.createRadialGradient(W * .4, H * .3, 60, W / 2, H / 2, W * .75); g.addColorStop(0, '#245843'); g.addColorStop(1, '#113226'); x.fillStyle = g; x.fillRect(0, 0, W, H);
      x.filter = 'blur(26px)'; for (let i = 0; i < 34; i++) { x.strokeStyle = `rgba(255,255,255,${rnd(.015, .06)})`; x.lineWidth = rnd(40, 120); x.beginPath(); const y = rnd(0, H), a = rnd(0, W); x.moveTo(a, y); x.quadraticCurveTo(a + rnd(100, 400), y + rnd(-160, 160), a + rnd(400, 900), y + rnd(-90, 90)); x.stroke(); }
      x.filter = 'none'; for (let i = 0; i < 1400; i++) { x.fillStyle = `rgba(255,255,255,${rnd(.02, .1)})`; x.fillRect(rnd(0, W), rnd(0, H), rnd(1, 3), rnd(1, 3)); } });
    s.add(mesh(new T.PlaneGeometry(w, h), new T.MeshStandardMaterial({ map: bt, roughness: .95 }), 0, cy, -4.1));
    const fr = new T.MeshStandardMaterial({ map: woodTex('#8a5527', '#4a2a10', 1), roughness: .55 });
    for (const [a, b, x, y] of [[w + 1, .5, 0, cy + h / 2 + .2], [w + 1, .5, 0, cy - h / 2 - .2], [.5, h + .9, -w / 2 - .25, cy], [.5, h + .9, w / 2 + .25, cy]]) s.add(mesh(rbox(a, b, .55, .1), fr, x, y, -3.95));
    if (o.tray !== false) { s.add(mesh(rbox(w * .7, .14, .8, .05), fr, 0, cy - h / 2 + .05, -3.4)); [[-3.4, 0xffffff], [-2.5, 0xffe27a], [2.6, 0xff9fb8], [3.5, 0x9fe3ff]].forEach(([x, c]) => { const k = mesh(new T.CylinderGeometry(.1, .1, .75, 16), M(c, .95, 0), x, cy - h / 2 + .23, -3.3); k.rotation.z = Math.PI / 2 + rnd(-.15, .15); s.add(k); }); }
    const wt = woodTex('#a86a35', '#5a3414', 4); wt.repeat.set(1.6, 2); s.add(mesh(rbox(46, 1, 28, .15), new T.MeshStandardMaterial({ map: wt, roughness: .38 }), 0, -.5, 10.1));
  },
  // Lab bench, warm lamps and glassware out of focus behind it
  lab(s, o = {}) {
    seed(o.seed || 5); hemi(s, 0xdfeaff, 0x33241a, .95); sun(s, [7, 12, 10], 2.5, 0xfff0d8);
    const wall = tex(2048, 1024, (x, W, H) => { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0d1a2b'); g.addColorStop(.55, '#17324a'); g.addColorStop(1, '#2b4a5e'); x.fillStyle = g; x.fillRect(0, 0, W, H); x.filter = 'blur(13px)';
      for (const y of [.66, .9]) { x.fillStyle = 'rgba(94,58,30,.95)'; x.fillRect(0, H * y, W, 20);
        for (let u = 20; u < W; u += rnd(58, 104)) { const c = ['120,220,235', '255,170,90', '240,110,140', '150,230,150', '190,160,255'][Math.floor(rnd(0, 5))], bh = rnd(70, 140), bw = rnd(30, 54), k = rnd(); x.fillStyle = `rgba(${c},.28)`;
          if (k < .5) { x.beginPath(); x.moveTo(u + bw * .35, H * y - bh); x.lineTo(u + bw * .65, H * y - bh); x.lineTo(u + bw, H * y); x.lineTo(u, H * y); x.fill(); x.fillStyle = `rgba(${c},.75)`; x.fillRect(u + 6, H * y - bh * .38, bw - 12, bh * .38); }
          else { x.fillRect(u, H * y - bh, bw * .6, bh); x.fillStyle = `rgba(${c},.75)`; x.fillRect(u, H * y - bh * .55, bw * .6, bh * .55); } } } });
    wall.wrapS = T.MirroredRepeatWrapping; wall.repeat.set(3, 1); wall.offset.set(-1, 0); s.add(new T.Mesh(new T.PlaneGeometry(192, 32), new T.MeshBasicMaterial({ map: wall, toneMapped: false }))); s.children.at(-1).position.set(0, 9.5, -15);
    for (let i = 0; i < 21; i++) { const b = bokeh('255,196,110', rnd(.12, .3), rnd(1.1, 2.4)); b.position.set(-44 + i * 4.4 + rnd(-1, 1), rnd(6.2, 8.2), -12); s.add(b); }
    const wt = woodTex('#7b4a26', '#36200f', 5); wt.repeat.set(3.6, 2); s.add(mesh(rbox(120, 1, 34, .15), new T.MeshStandardMaterial({ map: wt, roughness: .3, metalness: .05 }), 0, -.5, 7));
    if (o.props !== false) for (const [x, z, c, k] of o.at || [[-6.2, -5, 0x38d0e0, 1.1], [6.4, -5.4, 0xff8a4a, 1.25]]) { const p = [[.02, 0], [1, 0], [1.05, .15], [.35, 1.7], [.35, 2.4], [.45, 2.5]].map(q => new T.Vector2(q[0] * k, q[1] * k)); s.add(mesh(new T.LatheGeometry(p, 48), glass(0xffffff, .26), x, .02, z)); const l = [[.02, .04], [.94, .04], [.98, .16], [.66, .95], [.02, .95]].map(q => new T.Vector2(q[0] * k, q[1] * k)); s.add(mesh(new T.LatheGeometry(l, 48), M(c, .15, 0, { emissive: c, emissiveIntensity: .25 }), x, .02, z)); }
  },
  // Bright colour studio with glossy floating shapes; o.a / o.b = left / right colours for this-or-that
  studio(s, o = {}) {
    seed(o.seed || 9); hemi(s, 0xffffff, 0xffe2c0, 1.5); sun(s, [-5, 14, 11], 2.2);
    const P = []; const R = 5, zb = -9; for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI / 2; P.push([zb + R - R * Math.sin(a), R - R * Math.cos(a)]); } P.unshift([22, 0]); P.push([zb, 40]);
    const sweep = (x0, x1, c) => { const pos = [], idx = []; P.forEach(([z, y]) => pos.push(x0, y, z, x1, y, z)); for (let i = 0; i < P.length - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); const m = mesh(g, M(c, .85, 0, { side: T.DoubleSide })); m.castShadow = false; s.add(m); };
    if (o.b !== undefined) { sweep(-60, 0, o.a); sweep(0, 60, o.b); } else sweep(-60, 60, o.a ?? 0xffc24a);
    const cs = o.shapes || [0xe8336d, 0x1f6fd1, 0xffffff, 0x18b58a];
    for (const [i, [x, y, z, r]] of (o.at || [[-5.9, 6.2, -5, .75], [6.1, 5.2, -5, .85], [-6.3, 1.0, -4.5, .95], [6.6, .9, -4, .85], [5.4, 9.4, -6, .5], [-5.2, 10.4, -6, .5]]).entries()) { const c = M(cs[i % cs.length], .18, .05), g = [new T.TorusGeometry(r * .75, r * .32, 28, 60), new T.SphereGeometry(r, 48, 36), rbox(r * 1.6, r * 1.6, r * 1.6, .25), new T.CapsuleGeometry(r * .5, r * 1.1, 14, 32)][i % 4]; const m = mesh(g, c, x, y, z); m.rotation.set(rnd(0, 1), rnd(0, 1.5), rnd(0, 1)); if (y < 1.5) { m.rotation.set(0, .5, 0); m.position.y = i % 4 == 2 ? r * .8 : r * 1.05; } else m.castShadow = false; s.add(m); }
  },
  // Kerala road at dusk: hills, coconut palms, street lamps
  road(s, o = {}) {
    seed(o.seed || 21); s.fog = new T.Fog(0x6a3f63, 34, 150); hemi(s, 0xffc7a0, 0x2a2338, 1.1); sun(s, [-9, 9, 9], 2.6, 0xffd0a0); const fill = new T.DirectionalLight(0x8fa8ff, 1.5); fill.position.set(8, 5, 10); s.add(fill);
    sky(s, [[0, '#ffb36b'], [.09, '#f0786a'], [.22, '#8d4a86'], [.45, '#35295f'], [1, '#0c1030']]);
    const sg = glow('255,205,130', 1, 46); sg.position.set(o.sunx ?? 10, 7, -130); s.add(sg);
    const hill = (z, amp, y0, col, q) => { const sh = new T.Shape(); sh.moveTo(-150, -4); for (let x = -150; x <= 150; x += 2) sh.lineTo(x, y0 + amp * (Math.sin(x * .045 + q) + .5 * Math.sin(x * .11 + q * 2.3) + .22 * Math.sin(x * .27 + q))); sh.lineTo(150, -4); const m = new T.Mesh(new T.ShapeGeometry(sh), new T.MeshBasicMaterial({ color: col, fog: false })); m.position.z = z; s.add(m); };
    hill(-125, 3.4, 8, 0x7a4577, 1); hill(-105, 2.6, 4.6, 0x4e3160, 4); hill(-85, 1.4, 2.2, 0x2c2044, 2);
    const asp = tex(1024, 1024, (x, W, H) => { x.fillStyle = '#34333d'; x.fillRect(0, 0, W, H); for (let i = 0; i < 16000; i++) { const g = Math.floor(rnd(30, 95)); x.fillStyle = `rgba(${g},${g},${g + 8},.55)`; x.fillRect(rnd(0, W), rnd(0, H), rnd(1, 4), rnd(1, 4)); } }); asp.wrapS = asp.wrapT = T.RepeatWrapping; asp.repeat.set(6, 40);
    const road = mesh(new T.PlaneGeometry(24, 220), new T.MeshStandardMaterial({ map: asp, roughness: .82 }), 0, 0, -90); road.rotation.x = -Math.PI / 2; s.add(road);
    const gr = mesh(new T.PlaneGeometry(400, 260), M(0x2c3a2a, 1, 0), 0, -.06, -100); gr.rotation.x = -Math.PI / 2; s.add(gr);
    const paint = new T.MeshStandardMaterial({ color: 0xf6f0dc, roughness: .7, emissive: 0x8a8068, emissiveIntensity: .25 });
    for (const x of [-10.6, 10.6]) { const l = mesh(new T.PlaneGeometry(.35, 220), paint, x, .015, -90); l.rotation.x = -Math.PI / 2; s.add(l); }
    for (let z = 8; z > -150; z -= 9) { const l = mesh(new T.PlaneGeometry(.4, 4.6), paint, o.lane ?? 0, .015, z); l.rotation.x = -Math.PI / 2; s.add(l); }
    const dark = new T.MeshStandardMaterial({ color: 0x1b1a2c, roughness: 1 });
    for (let i = 0; i < 16; i++) { const side = i % 2 ? 1 : -1, x = side * rnd(17, 34), z = -14 - i * 6.2, h = rnd(9, 14), lean = rnd(-1.6, 1.6); const tr = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([V(x, 0, z), V(x + lean * .3, h * .5, z), V(x + lean, h, z)]), 20, .24, 8), dark); s.add(tr);
      for (let k = 0; k < 11; k++) { const a = k / 11 * 6.283 + rnd(0, .3), L = rnd(3.2, 4.6), top = V(x + lean, h, z), pts = []; for (let u = 0; u <= 1.001; u += .125) pts.push(V(top.x + Math.cos(a) * L * u, top.y + 1.5 * u - 3.4 * u * u, top.z + Math.sin(a) * L * u)); const pos = [], idx = []; pts.forEach((p, n) => { const w = .5 * Math.sin(Math.PI * Math.min(1, n / 8 + .12)); pos.push(p.x - Math.sin(a) * w, p.y - w * .55, p.z + Math.cos(a) * w, p.x, p.y, p.z, p.x + Math.sin(a) * w, p.y - w * .55, p.z - Math.cos(a) * w); if (n) { const b = (n - 1) * 3; idx.push(b, b + 3, b + 1, b + 1, b + 3, b + 4, b + 1, b + 4, b + 2, b + 2, b + 4, b + 5); } }); const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); s.add(new T.Mesh(g, new T.MeshStandardMaterial({ color: 0x1f2a2a, roughness: 1, side: T.DoubleSide }))); } }
    for (let i = 0; i < 6; i++) for (const sd of [-1, 1]) { const x = sd * 13, z = -10 - i * 17; s.add(mesh(new T.CylinderGeometry(.09, .13, 8.4, 10), M(0x2c2c3a, .5, .6), x, 4.2, z)); const arm = mesh(new T.CylinderGeometry(.07, .07, 2, 8), M(0x2c2c3a, .5, .6), x - sd, 8.4, z); arm.rotation.z = Math.PI / 2; s.add(arm); const g = glow('255,214,150', .95, 3.6); g.position.set(x - sd * 1.9, 8.25, z); s.add(g); }
  },
  // Deep space: nebula, stars, planet limb
  space(s, o = {}) {
    seed(o.seed || 13); hemi(s, 0xbfd0ff, 0x201838, .55); sun(s, [-8, 8, 9], 2.6, 0xfff4e6);
    const neb = o.neb || ['96,48,190', '30,96,200', '200,60,140', '20,140,170'];
    s.add(new T.Mesh(new T.SphereGeometry(170, 64, 48), new T.MeshBasicMaterial({ side: T.BackSide, fog: false, toneMapped: false, map: tex(4096, 2048, (x, W, H) => { x.fillStyle = '#04040d'; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'lighter'; for (let i = 0; i < 150; i++) { const c = neb[Math.floor(rnd(0, neb.length))], X = rnd(0, W), Y = H * .5 + (rnd() + rnd() - 1) * H * .34, r = rnd(60, 330), g = x.createRadialGradient(X, Y, 0, X, Y, r); g.addColorStop(0, `rgba(${c},${rnd(.05, .16)})`); g.addColorStop(1, `rgba(${c},0)`); x.fillStyle = g; x.fillRect(X - r, Y - r, 2 * r, 2 * r); } for (let i = 0; i < 5200; i++) { const r = rnd() ** 6 * 2.6 + .5; x.fillStyle = `rgba(${rnd() < .3 ? '190,215,255' : rnd() < .5 ? '255,232,200' : '255,255,255'},${rnd(.25, 1)})`; x.beginPath(); x.arc(rnd(0, W), rnd(0, H), r, 0, 7); x.fill(); } }) })));
    if (o.planet !== false) { const r = o.pr || 30, y = -(o.pr || 30) - (o.py ?? 2.2), z = -16; s.add(new T.Mesh(new T.SphereGeometry(r, 128, 96), new T.MeshStandardMaterial({ roughness: 1, map: tex(2048, 1024, (x, W, H) => { x.fillStyle = o.pc || '#1c4f8f'; x.fillRect(0, 0, W, H); x.filter = 'blur(5px)'; for (let i = 0; i < 420; i++) { x.fillStyle = `rgba(${rnd() < .55 ? '255,255,255' : '18,66,96'},${rnd(.05, .28)})`; x.beginPath(); x.ellipse(rnd(0, W), rnd(0, H), rnd(20, 190), rnd(3, 20), rnd(-.25, .25), 0, 7); x.fill(); } }) }))); s.children.at(-1).position.set(0, y, z);
      const at = new T.Mesh(new T.SphereGeometry(r * 1.035, 128, 96), new T.ShaderMaterial({ transparent: true, side: T.BackSide, depthWrite: false, blending: T.AdditiveBlending, uniforms: { c: { value: new T.Color(o.ac || 0x5fb4ff) } }, vertexShader: 'varying vec3 n;varying vec3 p;void main(){n=normalize(normalMatrix*normal);vec4 q=modelViewMatrix*vec4(position,1.);p=q.xyz;gl_Position=projectionMatrix*q;}', fragmentShader: 'uniform vec3 c;varying vec3 n;varying vec3 p;void main(){float f=pow(max(0.,dot(n,normalize(p))),1.6)*2.6;gl_FragColor=vec4(c,min(1.,f));}' })); at.position.set(0, y, z); s.add(at); }
  },
  // Dark glowing grid room for atoms, nuclei, semiconductors
  neon(s, o = {}) {
    seed(o.seed || 17); const c1 = o.c1 ?? 0x22d3ff, bg = o.bg || '#0a0a26'; s.fog = new T.Fog(o.hz || '#4a1f8f', 14, 58); s.background = new T.Color(bg); hemi(s, 0xcfd8ff, 0x20124a, .8); sun(s, [5, 12, 10], 2.2);
    sky(s, [[0, o.hz || '#4a1f8f'], [.1, '#24124f'], [.34, bg], [1, '#05051a']]);
    const fl = mesh(new T.PlaneGeometry(160, 120), M(0x0b0a22, .35, .3, { envMapIntensity: .25 }), 0, 0, -40); fl.rotation.x = -Math.PI / 2; s.add(fl);
    const lm = new T.MeshBasicMaterial({ color: c1, transparent: true, opacity: .5 }); for (let x = -60; x <= 60; x += 2) { const l = new T.Mesh(new T.PlaneGeometry(.045, 90), lm); l.rotation.x = -Math.PI / 2; l.position.set(x, .012, -28); s.add(l); } for (let z = 16; z > -70; z -= 2) { const l = new T.Mesh(new T.PlaneGeometry(120, .045), lm); l.rotation.x = -Math.PI / 2; l.position.set(0, .012, z); s.add(l); }
    const h = glow('150,80,255', .8, 70); h.scale.set(110, 22, 1); h.position.set(0, 1, -66); s.add(h);
    for (let i = 0; i < 70; i++) { const p = bokeh(['90,220,255', '255,120,210', '255,214,110'][i % 3], rnd(.15, .6), rnd(.06, .3)); p.position.set(rnd(-16, 16), rnd(.4, 13), rnd(-16, -3)); s.add(p); }
  },
  // Sunset sea, real wave surface (sum of sines)
  sea(s, o = {}) {
    seed(o.seed || 31); s.fog = new T.Fog(0xd98a72, 50, 170); hemi(s, 0xffd9b8, 0x15405a, 1.2); sun(s, [-7, 10, 8], 2.3, 0xffdcb4);
    sky(s, [[0, '#ffcf8a'], [.07, '#ff9a6e'], [.2, '#c65f86'], [.42, '#5a3b83'], [1, '#141a4a']]);
    const g = glow('255,226,160', 1, 40); g.position.set(o.sunx ?? 0, 5, -140); s.add(g); const d = new T.Mesh(new T.CircleGeometry(5, 64), new T.MeshBasicMaterial({ color: 0xfff0c4, fog: false, toneMapped: false })); d.position.set(o.sunx ?? 0, 5.4, -141); s.add(d);
    const geo = new T.PlaneGeometry(260, 190, 420, 420); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position, W = [[.22, 9, .3], [.12, 4.7, 1.2], [.07, 2.6, -.7], [.035, 1.5, .9]]; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); let y = 0; for (const [A, l, a] of W) y += A * Math.sin(6.283 / l * (z * Math.cos(a) + x * Math.sin(a)) + l); p.setY(i, y); } geo.computeVertexNormals();
    const w = mesh(geo, new T.MeshPhysicalMaterial({ color: 0x0f5a78, roughness: .2, metalness: .25, envMapIntensity: 1.5 }), 0, o.y ?? -.6, -82); w.castShadow = false; s.add(w);
    for (let i = 0; i < 70; i++) { const q = glow('255,220,150', rnd(.15, .5), 1); q.scale.set(rnd(1, 7), rnd(.08, .22), 1); const z = rnd(-120, -12); q.position.set((o.sunx ?? 0) + rnd(-1, 1) * (1.5 + (-z) * .06), (o.y ?? -.6) + .35, z); s.add(q); }
  },
};
