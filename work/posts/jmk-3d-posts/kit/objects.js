// Physics models. Each returns {g: Group, L: labels}. Label = [Vector3 in the model's own space, html, colour, px, plain?]
// Geometry follows the real relation (areas, radii, spacing), so a label or arrow is never placed by eye.
import { T, V, M, E, rnd, seed, mesh, rbox, glass, glow, arrow, tex, sign, dash, tube, sm } from './base.js';
const G = (...a) => { const g = new T.Group(); a.length && g.add(...a); return g; };
export const O = {
  // simple pendulum on a stand. o.th = displacement in degrees, o.ghost = [other angles], o.L = string length
  pend(o = {}) {
    const g = G(), th = (o.th ?? 24) * Math.PI / 180, L = o.L ?? 4.6, py = o.h ?? 6.4, col = o.c ?? 0x1f7ae0, br = o.r ?? .46;
    const steel = M(0xc3c9d4, .25, .9);
    g.add(mesh(rbox(3.4, .35, 2, .12), M(0x3a2415, .5), -2.6, .18, 0), mesh(new T.CylinderGeometry(.11, .11, py + .3, 24), steel, -2.6, py / 2 + .3, 0), mesh(new T.CylinderGeometry(.09, .09, 3.2, 20), steel, -1.2, py + .15, 0).rotateZ(Math.PI / 2), mesh(new T.SphereGeometry(.17, 24, 18), steel, 0, py + .02, 0));
    const at = a => V(L * Math.sin(a), py - L * Math.cos(a), 0);
    const one = (a, op) => { const p = at(a), m = op < 1 ? { transparent: true, opacity: op, depthWrite: false } : {}; const s = mesh(new T.CylinderGeometry(.028, .028, L, 10), M(0xf3ead6, .6, 0, m), p.x / 2, (py + p.y) / 2, 0); s.rotation.z = a; const b = mesh(new T.SphereGeometry(br, 48, 36), M(col, .2, .35, m), p.x, p.y, 0); if (op < 1) s.castShadow = b.castShadow = false; g.add(s, b); };
    (o.ghost || []).forEach((d, i) => one(d * Math.PI / 180, .16 + .05 * i)); one(th, 1);
    g.add(dash([V(0, py, 0), V(0, py - L - .7, 0)], 0xffffff, .16, .9));
    const r = Math.min(1.5, L * .5), arc = []; for (let i = 0; i <= 30; i++) arc.push(V(r * Math.sin(th * i / 30), py - r * Math.cos(th * i / 30), 0)); g.add(tube(arc, 0xffd23f, .035));
    const p = at(th), Lb = [[V(r * Math.sin(th / 2) + (L < 2.4 ? -.62 : .1), py - (r + (L < 2.4 ? 0 : .5)) * Math.cos(th / 2), 0), 'θ', '#ffd23f', 38, 1], [V(L * .6 * Math.sin(th) + .3 + .2 * (o.Lt || 'L').length, py - L * .6 * Math.cos(th), 0), o.Lt || 'L', '#ffffff', 40, 1], ...(br > .4 ? [[V(p.x, p.y, br), 'm', '#ffffff', 32, 1]] : [])];
    if (o.forces) { const W = 1.9; g.add(arrow(0xff5a4a, p.clone().add(V(0, -br, 0)), V(0, -1, 0), W, .06)); const tl = W * Math.cos(th); g.add(arrow(0x5be49b, p.clone().addScaledVector(V(-Math.sin(th), Math.cos(th), 0), br), V(-Math.sin(th), Math.cos(th), 0), tl, .06)); Lb.push([p.clone().add(V(.65, -.46 - W * .8, 0)), 'mg', '#ff8a7a', 36, 1], [p.clone().add(V(-Math.sin(th) * (tl + .1) - .55, Math.cos(th) * (tl + .1), 0)), 'T', '#5be49b', 36, 1]); }
    return { g, L: Lb };
  },
  // spring–mass on a smooth surface; block displaced o.x to the right of the mean position (o.x < 0 = compressed)
  spring(o = {}) {
    const g = G(), x = o.x ?? 1.2, xm = .4, left = xm + x, y = 1; g.add(mesh(rbox(.5, 3, 2.4, .08), M(0x4a2f1a, .7), -4.6, 1.5, 0), mesh(rbox(11, .16, 2.8, .05), M(0xd9dee8, .15, .5), .6, .08, 0));
    const p = []; for (let i = 0; i <= 420; i++) { const u = i / 420, a = u * 11 * Math.PI * 2; p.push(V(-4.35 + (left + 4.35) * u, y + .15 + .42 * Math.cos(a), .42 * Math.sin(a))); } g.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p), 800, .06, 12), M(0xd6dbe4, .2, .95)));
    g.add(mesh(rbox(1.9, 1.9, 1.9, .16), M(o.c ?? 0xe8336d, .3, .1), left + .95, 1.12, 0), dash([V(xm, .2, 1.05), V(xm, 3.5, 1.05)], 0xffffff, .16)); const L = [[V(left + .95, 1.12, .97), 'm', '#ffffff', 44, 1], [V(-2.2, 2.2, 0), 'k', '#ffffff', 40, 1]];
    if (Math.abs(x) > .3) { g.add(arrow(0xffd23f, V(xm, 2.9, 1.05), V(Math.sign(x), 0, 0), Math.abs(x), .055)); const d = -Math.sign(x), F = 1.6 * Math.abs(x); g.add(arrow(0x5be49b, V(left + .95 , 2.45, 0), V(d, 0, 0), F, .075)); L.push([V(xm + x / 2, 3.4, 1.05), 'x', '#ffd23f', 40, 1], [V(left + .95 + (x > 0 ? 1.45 : F + 1.35), 2.45, 0), 'F = −kx', '#5be49b', 36, 1]); }
    L.push([V(xm, 3.85, 1.05), 'mean', '#ffffff', 26, 1]); return { g, L };
  },
  // string fixed at both ends, o.n loops: y = A sin(nπx/L) → n+1 nodes, n antinodes
  string(o = {}) {
    const g = G(), n = o.n ?? 2, len = 10, A = o.A ?? 1.15, y0 = o.y ?? 2.6, Lb = [], f = (x, k) => y0 + k * A * Math.sin(n * Math.PI * (x + len / 2) / len);
    for (const x of [-len / 2, len / 2]) g.add(mesh(rbox(.5, y0 + .6, .9, .1), M(0x8a5527, .5), x + Math.sign(x) * .25, (y0 + .6) / 2, 0));
    [1, .5, 0, -.5, -1].forEach(k => { const p = []; for (let i = 0; i <= 140; i++) { const x = -len / 2 + len * i / 140; p.push(V(x, f(x, k), 0)); } const c = o.c ?? 0x4fd1ff; g.add(tube(p, c, k === 1 ? .07 : .04, k === 1 ? E(c, .7) : new T.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .4, transparent: true, opacity: k === -1 ? .5 : .22, depthWrite: false }))); });
    for (let i = 0; i <= n; i++) { const x = -len / 2 + len * i / n; g.add(mesh(new T.SphereGeometry(.13, 24, 18), E(0xffd23f, .7), x, y0, 0)); if (o.labels !== false) Lb.push([V(x, y0 - .55, 0), 'N', '#ffd23f', 34, 1]); }
    if (o.labels !== false) for (let i = 0; i < n; i++) Lb.push([V(-len / 2 + len * (i + .5) / n, y0 + A + .5, 0), 'A', '#ff8fb0', 34, 1]); return { g, L: Lb };
  },
  // longitudinal wave: layers displaced s = a sin(kx); C and R come from the actual spacing
  lwave(o = {}) {
    const g = G(), a = .45, lam = 5.36, y = o.y ?? 1.5, xs = [], L = []; for (let i = 0; i < 60; i++) { const X = -7.4 + i * .25, x = X + a * Math.sin(2 * Math.PI * (X + 7.4) / lam); xs.push(x); const d = mesh(new T.CylinderGeometry(1.15, 1.15, .05, 48), M(o.c ?? 0x8fd3ff, .25, .1, { transparent: true, opacity: .85, emissive: 0x1a4d70, emissiveIntensity: .5 }), x, y, 0); d.rotation.z = Math.PI / 2; g.add(d); }
    for (let i = 1; i < 57; i++) { const p = xs[i] - xs[i - 1], q = xs[i + 1] - xs[i], r = xs[i + 2] - xs[i + 1], m = (xs[i] + xs[i + 1]) / 2; if (q <= p && q <= r) L.push([V(m, y + 1.6, 0), 'C', '#ffb347', 40]); if (q >= p && q >= r) L.push([V(m, y + 1.6, 0), 'R', '#ff8fb0', 40]); } return { g, L };
  },
  // gas molecules in a box; arrow length ∝ v_rms (o.v in m/s, 517 m/s = 1 unit)
  gas(o = {}) {
    const g = G(), c = o.c ?? 0x7ff0e0, b = [6, 4, 4], y = 2.02, A = (o.v ?? 517) / 517, bm = new T.Mesh(rbox(...b, .15), glass(0xffffff, .13)); bm.position.y = y; g.add(bm); const e = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(...b)), new T.LineBasicMaterial({ color: c })); e.position.y = y; g.add(e); seed(o.seed ?? 11); const P = Array.from({ length: o.n ?? 14 }, () => V(rnd(-2.3, 2.3), rnd(-1.4, 1.4), rnd(-1.4, 1.4))); // same seed → same positions, so cold and hot boxes match
    for (let i = 0; i < (o.n ?? 14); i++) { const p = P[i]; let d, q, k = 0; seed(7919 * (i + 13)); rnd(); rnd(); do { d = V(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)).normalize(); q = p.clone().addScaledVector(d, .35 + A); } while (++k < 300 && (Math.abs(q.x) > 2.85 || Math.abs(q.y) > 1.85 || Math.abs(q.z) > 1.85)); p.y += y; g.add(mesh(new T.SphereGeometry(.28, 32, 24), M(c, .25, .1, { emissive: c, emissiveIntensity: .25 }), p.x, p.y, p.z), arrow(0xffffff, p.clone().addScaledVector(d, .3), d, A, .04)); } return { g, L: [] };
  },
  // car wheel standing on the ground (o.r outer radius)
  tyre(o = {}) {
    const g = G(), rub = M(o.hot ? 0x201c28 : 0x1b1d29, .9, 0, { envMapIntensity: .12, ...(o.hot ? { emissive: 0xff3a10, emissiveIntensity: .035 } : {}) }), y = 3.15, w = G(); w.add(mesh(new T.TorusGeometry(2.25, .86, 48, 140), rub)); for (let i = 0; i < 64; i++) for (const z of [-.42, .42]) { const a = (i + (z > 0 ? .5 : 0)) / 64 * Math.PI * 2, b = mesh(rbox(.16, .17, .72, .03), rub, Math.cos(a) * 3.03, Math.sin(a) * 3.03, z); b.rotation.z = a; w.add(b); }
    const al = M(0xd5dae3, .2, .95), dk = M(0x30333c, .4, .8); w.add(mesh(new T.CylinderGeometry(1.72, 1.72, .5, 64), dk).rotateX(Math.PI / 2), mesh(new T.TorusGeometry(1.7, .13, 20, 90), al, 0, 0, .55), mesh(new T.CylinderGeometry(.46, .5, .9, 40), al, 0, 0, .25).rotateX(Math.PI / 2)); for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + Math.PI / 2, s = mesh(rbox(1.45, .42, .26, .1), al, Math.cos(a) * 1.05, Math.sin(a) * 1.05, .45); s.rotation.z = a; w.add(s); w.add(mesh(new T.CylinderGeometry(.07, .07, .16, 16), dk, Math.cos(a + .63) * .3, Math.sin(a + .63) * .3, .72).rotateX(Math.PI / 2)); }
    w.position.y = y; g.add(w); return { g, L: [] };
  },
  // Bernoulli pipe: A2 = A1/2 (radius 1 → 1/√2) so v2 = 2v1; arrow lengths keep that ratio
  pipe(o = {}) {
    const g = G(), Y = 2.1, yf = x => Y + 3 * sm(-2, 2, x), rf = x => 1 - (1 - Math.SQRT1_2) * sm(-2, 2, x);
    const geo = k => { const pos = [], idx = [], S = 160, R = 48; for (let i = 0; i <= S; i++) { const x = -6 + 12 * i / S, dy = (yf(x + .01) - yf(x - .01)) / .02, t = V(1, dy, 0).normalize(), n = V(-t.y, t.x, 0), r = rf(x) * k; for (let j = 0; j <= R; j++) { const a = j / R * Math.PI * 2, p = V(x, yf(x), 0).addScaledVector(n, Math.cos(a) * r); pos.push(p.x, p.y, Math.sin(a) * r); } } for (let i = 0; i < S; i++) for (let j = 0; j < R; j++) { const a = i * (R + 1) + j, b = a + R + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); } const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); q.setIndex(idx); q.computeVertexNormals(); return q; };
    g.add(new T.Mesh(geo(.92), new T.MeshStandardMaterial({ color: 0x1fb6d8, transparent: true, opacity: .55, roughness: .2, depthWrite: false })), new T.Mesh(geo(1), glass(0xe4f7ff, .24)));
    for (const x of [-6, 6]) g.add(mesh(new T.TorusGeometry(rf(x), .07, 14, 70), M(0xe8edf5, .2, .8), x, yf(x), 0).rotateY(Math.PI / 2)); for (const x of [-4, 4]) g.add(mesh(new T.TorusGeometry(rf(x) * 1.01, .05, 12, 70), E(0xffd23f, .7), x, yf(x), 0).rotateY(Math.PI / 2));
    g.add(mesh(rbox(.3, Y - 1, .8, .05), M(0x6b4324, .6), -5, (Y - 1) / 2, 0), mesh(rbox(.3, Y + 2.29, .8, .05), M(0x6b4324, .6), 5.1, (Y + 2.29) / 2, 0));
    const X = []; if (o.full) { // everything the Bernoulli proof needs: P1A1 forward, P2A2 backward, heights from the table top to the axis of each section
      const vv = Y + 3; g.add(arrow(0xff8a4a, V(-8, Y, 0), V(1, 0, 0), 1.85, .1), arrow(0xff8a4a, V(8, vv, 0), V(-1, 0, 0), 1.85, .1), arrow(0xb8f5a0, V(-4, 0, 0), V(0, 1, 0), Y, .045), arrow(0xb8f5a0, V(4, 0, 0), V(0, 1, 0), vv, .045), dash([V(-8, .03, 0), V(8, .03, 0)], 0xffffff, .2));
      X.push([V(-7.2, Y + .75, 0), 'P<sub>1</sub>A<sub>1</sub>', '#ffab7a', 32], [V(7.2, vv + .75, 0), 'P<sub>2</sub>A<sub>2</sub>', '#ffab7a', 32], [V(-3.3, .55, 0), 'h<sub>1</sub>', '#b8f5a0', 32], [V(4.75, 2.4, 0), 'h<sub>2</sub>', '#b8f5a0', 32], [V(-5.1, Y + 1.5, 0), 'B', '#ffffff', 30], [V(5.1, Y + 4.25, 0), 'D', '#ffffff', 30]); }
    g.add(arrow(0xffffff, V(-3.7, Y, 0), V(1, 0, 0), o.full ? .85 : 1.1, .075), arrow(0xffffff, V(o.full ? 4.2 : 2.6, Y + 3, 0), V(1, 0, 0), o.full ? 1.7 : 2.2, .075)); return { g, L: [...X, [V(-4, Y + 1.5, 0), 'A<sub>1</sub>', '#ffd23f', 36], [V(4, Y + 4.25, 0), 'A<sub>2</sub>', '#ffd23f', 36], [o.full ? V(-2.5, Y + 1.45, 0) : V(-3.1, Y - 1.45, 0), 'v<sub>1</sub>', '#ffffff', 36], [o.full ? V(5.6, Y + 1.75, 0) : V(3.6, Y + 1.8, 0), 'v<sub>2</sub>', '#ffffff', 36]] };
  },
  // heat engine between two reservoirs: Q1 in, W out, Q2 out (arrow widths Q1 = W + Q2)
  engine(o = {}) {
    const g = G(), y = 4.6; g.add(mesh(rbox(5, 1.3, 2.4, .2), M(0xe0402c, .35, .1, { emissive: 0xff3010, emissiveIntensity: .45 }), 0, y + 3.7, 0), mesh(rbox(5, 1.3, 2.4, .2), M(0x2a7ad8, .3, .1, { emissive: 0x0a3a8a, emissiveIntensity: .4 }), 0, y - 3.7, 0));
    const st = M(0xc3c9d4, .22, .92); g.add(mesh(new T.CylinderGeometry(1, 1, 1.9, 48), st, 0, y, 0), mesh(new T.CylinderGeometry(1.1, 1.1, .2, 48), M(0x596270, .3, .9), 0, y + .95, 0), mesh(new T.CylinderGeometry(1.1, 1.1, .2, 48), M(0x596270, .3, .9), 0, y - .95, 0));
    g.add(arrow(0xffa04a, V(0, y + 3, 0), V(0, -1, 0), 1.9, .2), arrow(0x7fd8ff, V(0, y - 1.1, 0), V(0, -1, 0), 1.9, .12), arrow(0xffe27a, V(1.05, y, 0), V(1, 0, 0), 2.3, .08)); return { g, L: [[V(0, y + 3.7, 1.25), 'Hot reservoir T<sub>1</sub>', '#ffe0cc', 34, 1], [V(0, y - 3.7, 1.25), 'Cold reservoir T<sub>2</sub>', '#e0f2ff', 34, 1], [V(1, y + 2, 0), 'Q<sub>1</sub>', '#ffa04a', 40, 1], [V(1, y - 2, 0), 'Q<sub>2</sub>', '#7fd8ff', 40, 1], [V(2.3, y + .65, 0), 'W', '#ffe27a', 42, 1], [V(0, y, 1.05), 'Engine', '#101626', 30, 2]] };
  },
  // Bohr atom, radii ∝ n² (1:4:9). o.at = orbit of the electron, o.to = lower/upper orbit for a transition
  bohr(o = {}) {
    const g = G(), t = G(), y = o.y ?? 3.4, rr = { 1: .45, 2: 1.8, 3: 4.05 }, at = o.at ?? 2, L = []; t.position.y = y; t.rotation.x = o.tilt ?? -1.05; g.add(t); t.updateMatrix(); const wp = (x, z) => V(x, z, 0).applyMatrix4(t.matrix);
    for (const n of [1, 2, 3]) { const hi = n === at || n === o.to; t.add(mesh(new T.TorusGeometry(rr[n], hi ? .045 : .028, 14, 260), E(hi ? 0x5be49b : 0x4fd1ff, hi ? .9 : .6))); }
    const nu = mesh(new T.SphereGeometry(.24, 40, 30), E(0xff7a3f, .7), 0, y, 0), gl = glow('255,150,70', .9, 1.9); gl.position.set(0, y, 0); g.add(nu, gl); const sp = sign('+', '#fff', .28); sp.position.set(0, y, .3); g.add(sp);
    const el = (n, a, op) => { const p = wp(rr[n] * Math.cos(a), rr[n] * Math.sin(a)); const m = mesh(new T.SphereGeometry(.19, 32, 24), op < 1 ? new T.MeshStandardMaterial({ color: 0xffd23f, transparent: true, opacity: op }) : E(0xffd23f, .9), p.x, p.y, p.z); g.add(m); if (op === 1) { const q = glow('255,215,110', .9, 1.3); q.position.copy(p); g.add(q); } return p; };
    const a = (o.a ?? 180) * Math.PI / 180; const e = el(at, a, 1); L.push([e.clone().add(V(0, -.62, 0)), 'e<sup>−</sup>', '#ffd23f', 32, 1]); if (o.to) { const q = el(o.to, a, .45), d = q.clone().sub(e); g.add(arrow(0xff8fb0, e.clone().addScaledVector(d, .14), d, d.length() * .74, .05)); }
    if (o.labels !== false) for (const n of [1, 2, 3]) { const b = n === 1 ? -Math.PI / 2 : -.9, p = wp(rr[n] * Math.cos(b), rr[n] * Math.sin(b)); L.push([p.add(n === 1 ? V(0, -.42, 0) : V(.45, -.32, 0)), 'n = ' + n, n === at || n === o.to ? '#5be49b' : '#dfe8ff', 30, 1]); } return { g, L };
  },
  // nucleus: o.Z protons + o.N neutrons, packed by relaxation; colours fixed (p = red, n = blue-grey)
  nucleus(o = {}) {
    const g = G(), Z = o.Z ?? 2, A = Z + (o.N ?? 2), r = o.r ?? .5, y = o.y ?? 3.2, P = []; seed(o.seed ?? 4); for (let i = 0; i < A; i++) P.push(V(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)).multiplyScalar(r * Math.cbrt(A)));
    for (let k = 0; k < 500; k++) { for (const p of P) p.multiplyScalar(.985); for (let i = 0; i < A; i++) for (let j = 0; j < i; j++) { const d = P[i].clone().sub(P[j]), l = d.length() || 1e-3; if (l < 1.86 * r) { d.multiplyScalar((1.86 * r - l) / l / 2); P[i].add(d); P[j].sub(d); } } }
    const kind = P.map((_, i) => i < Z); for (let i = A - 1; i > 0; i--) { const j = Math.floor(rnd(0, i + 1)); [kind[i], kind[j]] = [kind[j], kind[i]]; }
    P.forEach((p, i) => { g.add(mesh(new T.SphereGeometry(r, 40, 30), M(kind[i] ? 0xf0453a : 0x7f9cc4, .28, .05), p.x, p.y + y, p.z)); }); const h = glow(o.glow || '255,140,90', .5, r * Math.cbrt(A) * 7); h.position.set(0, y, -r * 3); g.add(h); return { g, L: [] };
  },
  // p–n junction. Depletion region: − acceptor ions on the p side, + donor ions on the n side, so E points n → p
  pn(o = {}) {
    const g = G(), w = o.w ?? 1.1, H = 2.8, y = 1.6, X = 5; const slab = (x0, x1, c, op) => { const b = new T.Mesh(new T.BoxGeometry(x1 - x0, H, 2.2), new T.MeshPhysicalMaterial({ color: c, transparent: true, opacity: op, roughness: .1, clearcoat: 1, depthWrite: false })); b.position.set((x0 + x1) / 2, y, 0); g.add(b); const e = new T.LineSegments(new T.EdgesGeometry(b.geometry), new T.LineBasicMaterial({ color: c })); e.position.copy(b.position); g.add(e); };
    slab(-X, -w, 0xff6f9a, .38); slab(-w, w, 0xf2f2ff, .16); slab(w, X, 0x4f9dff, .38); const ion = (x, yy, s) => { g.add(mesh(new T.SphereGeometry(.27, 28, 20), M(s === '+' ? 0x2f7de0 : 0xe0447a, .35), x, yy, .5)); const q = sign(s, '#fff', .3); q.position.set(x, yy, .82); g.add(q); };
    for (let j = 0; j < 4; j++) { const yy = y - H / 2 + .42 + j * .66; ion(-w * .52, yy, '−'); ion(w * .52, yy, '+'); } seed(6);
    for (let i = 0; i < 12; i++) { const c = i % 4, r = Math.floor(i / 4), q = [rnd(-.15, .15), rnd(-.15, .15)]; const hx = -X + .55 + c * (X - w - .9) / 3 + q[0], yy = y - .85 + r * .85 + q[1]; g.add(mesh(new T.TorusGeometry(.16, .05, 14, 32), E(0xffffff, .5), hx, yy, .6)); g.add(mesh(new T.SphereGeometry(.15, 24, 18), E(0xffd23f, .7), -hx, yy, .6)); }
    g.add(arrow(0x5be49b, V(w * .9, y + H / 2 + .45, 0), V(-1, 0, 0), w * 1.8, .06)); return { g, L: [[V(-3.1, y + H / 2 + .55, 0), 'p-type', '#ff9dbb', 36], [V(3.1, y + H / 2 + .55, 0), 'n-type', '#9cc8ff', 36], [V(0, y + H / 2 + 1.05, 0), 'E', '#5be49b', 38, 1], [V(0, y - H / 2 - .02, 1.4), 'Depletion region', '#ffffff', 28]] };
  },
  // black hole: shadow, disk, photon-ring glow. Illustration, not a simulation → caption it "Illustration"
  blackhole(o = {}) {
    const g = G(), y = o.y ?? 3.6, r = o.r ?? 1.25; const m = new T.Mesh(new T.SphereGeometry(r, 64, 48), new T.MeshBasicMaterial({ color: 0, fog: false })); m.position.y = y; g.add(m);
    const dt = tex(1024, 1024, x => { for (let i = 0; i < 400; i++) { const q = i / 400, R = 512 * (.34 + .66 * q), k = Math.pow(1 - q, .9) * (.8 + .2 * Math.sin(i * 1.7) * Math.sin(i * .31)); x.strokeStyle = `rgba(255,${Math.floor(225 - 150 * q)},${Math.floor(170 - 150 * q)},${k})`; x.lineWidth = 1.6; x.beginPath(); x.arc(512, 512, R, 0, 7); x.stroke(); } });
    const R = r * 3.6, mk = () => new T.MeshBasicMaterial({ map: dt, transparent: true, side: T.DoubleSide, blending: T.AdditiveBlending, depthWrite: false, fog: false }), d = new T.Mesh(new T.PlaneGeometry(2 * R, 2 * R), mk()); d.rotation.x = -1.3; d.position.y = y; const d2 = d.clone(); d2.material = mk(); g.add(d, d2);
    const arc = new T.Mesh(new T.RingGeometry(r * 1.04, r * 1.5, 128), new T.MeshBasicMaterial({ transparent: true, blending: T.AdditiveBlending, depthWrite: false, map: tex(512, 512, x => { const q = x.createRadialGradient(256, 256, 256 * .68, 256, 256, 256); q.addColorStop(0, 'rgba(255,240,205,1)'); q.addColorStop(.3, 'rgba(255,170,80,.7)'); q.addColorStop(1, 'rgba(255,90,20,0)'); x.fillStyle = q; x.fillRect(0, 0, 512, 512); }) })); arc.position.set(0, y, .05); g.add(arc); const h = glow('255,160,80', .55, r * 8); h.position.set(0, y, -1); g.add(h); return { g, L: [] };
  },
  star(o = {}) { const g = G(), r = o.r ?? 1.3, y = o.y ?? 3; g.add(mesh(new T.SphereGeometry(r, 64, 48), new T.ShaderMaterial({ uniforms: { c: { value: new T.Color(o.c ?? 0xffb060).convertLinearToSRGB() } }, vertexShader: 'varying vec3 n;varying vec3 q;varying vec3 e;void main(){n=normalize(normalMatrix*normal);q=normalize(position);vec4 m=modelViewMatrix*vec4(position,1.);e=normalize(-m.xyz);gl_Position=projectionMatrix*m;}', fragmentShader: 'uniform vec3 c;varying vec3 n;varying vec3 q;varying vec3 e;float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}float v(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}void main(){float m=max(0.,dot(normalize(n),normalize(e)));float g=v(q*7.)*.5+v(q*15.)*.3+v(q*31.)*.2;vec3 k=c*(.42+.62*pow(m,.6))*(.78+.44*g);k+=vec3(1.)*pow(m,3.)*.28*g;gl_FragColor=vec4(k,1.);}' }), 0, y, 0)); const h = glow(o.glow || '255,160,80', 1, r * 5.4); h.position.set(0, y, 0); g.add(h); return { g, L: [] }; },
  // big 3D symbol block for hooks and A/B choices: o.t = 'A', '?', '!'
  block(o = {}) { const g = G(), k = o.k ?? 1.7, c = '#' + new T.Color(o.c ?? 0xe8336d).getHexString(), f = tex(512, 512, x => { x.fillStyle = c; x.fillRect(0, 0, 512, 512); x.fillStyle = o.tc || '#fff'; x.font = '360px Comic'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(o.t ?? '?', 256, 280); }); g.add(mesh(rbox(k, k, k, .2), M(o.c ?? 0xe8336d, .25, .05), 0, k / 2, 0)); const p = mesh(new T.PlaneGeometry(k * .72, k * .72), new T.MeshStandardMaterial({ map: f, roughness: .3 }), 0, k / 2, k / 2 + .004); p.castShadow = false; g.add(p); return { g, L: [] }; },
};
