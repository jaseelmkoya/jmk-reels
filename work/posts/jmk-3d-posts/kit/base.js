// Shared helpers: materials, arrows, glows, canvas textures, seeded random.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { T };
export const V = (x, y, z) => new T.Vector3(x, y, z);
let sd = 7; export const seed = n => { sd = n; };
export const rnd = (a = 0, b = 1) => { sd = (sd * 16807) % 2147483647; return a + (b - a) * sd / 2147483647; };
export const M = (c, r = .5, m = .1, o = {}) => new T.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...o });
export const E = (c, i = 1) => new T.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: i * .75, roughness: .5, envMapIntensity: .3 });
export const glass = (c = 0xcfefff, op = .25) => new T.MeshPhysicalMaterial({ color: c, roughness: .05, metalness: 0, transparent: true, opacity: op, side: T.DoubleSide, depthWrite: false, clearcoat: 1, clearcoatRoughness: .05, envMapIntensity: 1.6 });
export function mesh(g, m, x = 0, y = 0, z = 0) { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; }
export const rbox = (w, h, d, r = .12) => new RoundedBoxGeometry(w, h, d, 5, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
export function arrow(col, from, dir, len, r = .08) {
  const g = new T.Group(), m = E(col, .55), hl = r * 5, l = Math.max(.01, len - hl);
  g.add(mesh(new T.CylinderGeometry(r, r, l, 20), m, 0, l / 2, 0), mesh(new T.ConeGeometry(r * 2.4, hl, 28), m, 0, l + hl / 2, 0));
  g.position.copy(from); g.quaternion.setFromUnitVectors(V(0, 1, 0), dir.clone().normalize()); return g;
}
export function tex(w, h, draw, srgb = true) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); if (srgb) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; }
export function glow(rgb, a, size) { // additive light halo, rgb = 'r,g,b'
  const t = tex(256, 256, x => { const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(.25, `rgba(${rgb},${a * .55})`); g.addColorStop(.6, `rgba(${rgb},${a * .12})`); g.addColorStop(1, `rgba(${rgb},0)`); x.fillStyle = g; x.fillRect(0, 0, 256, 256); });
  const s = new T.Sprite(new T.SpriteMaterial({ map: t, transparent: true, depthWrite: false, blending: T.AdditiveBlending, fog: false })); s.scale.set(size, size, 1); return s;
}
export function bokeh(col, a, size) { // out-of-focus light disc
  const t = tex(128, 128, x => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 62); g.addColorStop(0, `rgba(${col},${a * .6})`); g.addColorStop(.82, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
  const s = new T.Sprite(new T.SpriteMaterial({ map: t, transparent: true, depthWrite: false, blending: T.AdditiveBlending, fog: false })); s.scale.set(size, size, 1); return s;
}
export function sign(txt, col = '#fff', size = .5) { // + / − symbol that always faces the camera
  const t = tex(128, 128, x => { x.strokeStyle = col; x.lineWidth = 22; x.lineCap = 'round'; x.beginPath(); x.moveTo(26, 64); x.lineTo(102, 64); if (txt === '+') { x.moveTo(64, 26); x.lineTo(64, 102); } x.stroke(); });
  const s = new T.Sprite(new T.SpriteMaterial({ map: t, transparent: true, depthTest: false })); s.scale.set(size, size, 1); s.renderOrder = 5; return s;
}
export function sky(s, stops, extra) { // vertical gradient dome; stops = [[0..1 from horizon to zenith, css]]
  const t = tex(2048, 1024, (x, w, h) => { const g = x.createLinearGradient(0, h / 2, 0, 0); for (const [p, c] of stops) g.addColorStop(p, c); x.fillStyle = g; x.fillRect(0, 0, w, h / 2 + 2); x.fillStyle = stops[0][1]; x.fillRect(0, h / 2, w, h / 2); extra && extra(x, w, h); });
  const m = new T.Mesh(new T.SphereGeometry(180, 64, 48), new T.MeshBasicMaterial({ map: t, side: T.BackSide, fog: false, toneMapped: false })); m.rotation.y = -Math.PI / 2; s.add(m); return m;
}
export function dash(pts, col, size = .15, op = 1) { const l = new T.Line(new T.BufferGeometry().setFromPoints(pts), new T.LineDashedMaterial({ color: col, dashSize: size, gapSize: size, transparent: op < 1, opacity: op })); l.computeLineDistances(); return l; }
export function tube(pts, col, r = .04, mat) { return mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), Math.max(60, pts.length * 2), r, 12), mat || E(col, .5)); }
export function sun(s, pos, k = 2.4, col = 0xffffff, box = 16) {
  const d = new T.DirectionalLight(col, k); d.position.set(...pos); d.castShadow = true; d.shadow.mapSize.set(4096, 4096);
  Object.assign(d.shadow.camera, { left: -box, right: box, top: box, bottom: -box, near: .5, far: 80 }); d.shadow.bias = -.0004; d.shadow.normalBias = .02; d.shadow.radius = 5; s.add(d); return d;
}
export const sm = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
