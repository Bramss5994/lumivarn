// Sols : jonctions arrondies et fondues entre herbe, chemin, pierre, rivage et régions voisines. Brume : nappe douce et mouvante.
import { T, W, H, ZH, IY, RW, hash, regionCell } from '/shared/world.js';
const mk = (w, h = w) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }, N = 16, lis = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export function bruit(x, y, s) { const ix = Math.floor(x), iy = Math.floor(y), a = x - ix, b = y - iy, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b), p = hash(ix, iy, s), q = hash(ix + 1, iy, s), r = hash(ix, iy + 1, s), t = hash(ix + 1, iy + 1, s); return (p + (q - p) * u) * (1 - v) + (r + (t - r) * u) * v; }
const EAU = new Set([T.WATER, T.BRIDGE, T.BRIDGE2]), DOUX = new Map();
// texture adoucie : les détails restent, les contrastes durs s'estompent
function doux(im, f) {
  const k = im.src + f, o = DOUX.get(k); if (o) return o; const n = im.naturalWidth, c = mk(n), x = c.getContext('2d'), p = mk(n / 16), y = p.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(im, 0, 0, n / 16, n / 16);
  const e = mk(n / 16 + 8), z = e.getContext('2d'); for (const a of [-1, 0, 1]) for (const b of [-1, 0, 1]) z.drawImage(p, 4 + a * n / 16, 4 + b * n / 16); x.drawImage(im, 0, 0); x.globalAlpha = f; x.imageSmoothingQuality = 'high'; x.drawImage(e, -64, -64, n + 128, n + 128); DOUX.set(k, c); return c;
}
const MOY = new Map(); function moyenne(im, k) { const o = MOY.get(im.src); if (o) return o.map(v => v * k | 0); const c = mk(1), x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(doux(im, 1), 0, 0, 1, 1); const d = [...x.getImageData(0, 0, 1, 1).data].slice(0, 3); MOY.set(im.src, d); return d.map(v => v * k | 0); }
// Peint un carré de CS x CS cases dans q. Toutes les formes dépendent des coordonnées du monde : aucun raccord visible entre carrés.
export function peindreSol(q, S, CS, cx, cy, { world, tex, biomeOf, STONE, ROAD }) {
  const X0 = cx * CS, Y0 = cy * CS, G = CS + 4, M = CS * N + 2, L = CS * S, at = (x, y) => world.at(x, y), cases = f => { const o = new Float32Array(G * G); for (let j = 0; j < G; j++) for (let i = 0; i < G; i++) o[j * G + i] = f(X0 + i - 2, Y0 + j - 2); return o; };
  // poids d'une case et de ses voisines en chaque point (courbe lisse), calculés une fois
  const V = 4, P = new Int32Array(M + V), A = new Float32Array((M + V) * 3); for (let i = 0; i < M + V; i++) { const u = (i - V - .5) / N - .5, k = Math.round(u), f = u - k; P[i] = k + 2; A[i * 3] = .5 * (.5 - f) ** 2; A[i * 3 + 1] = .75 - f * f; A[i * 3 + 2] = .5 * (.5 + f) ** 2; }
  const champ = (o, dy = 0) => { const r = new Float32Array(M * M); for (let j = 0; j < M; j++) { const jj = j - dy + V, b = P[jj]; for (let i = 0; i < M; i++) { const a = P[i + V]; let v = 0; for (let m = -1; m < 2; m++) for (let n = -1; n < 2; n++) v += o[(b + m) * G + a + n] * A[jj * 3 + m + 1] * A[(i + V) * 3 + n + 1]; r[j * M + i] = v; } } return r; };
  const ond = (s, a, b) => { const r = new Float32Array(M * M); for (let j = 0; j < M; j++) for (let i = 0; i < M; i++) { const x = X0 + (i - .5) / N, y = Y0 + (j - .5) / N; r[j * M + i] = (bruit(x / 1.3, y / 1.3, s) - .5) * a + (bruit(x * 2.6, y * 2.6, s + 1) - .5) * b; } return r; };
  const masque = (f, c = [0, 0, 0]) => { const m = mk(M), x = m.getContext('2d'), d = x.createImageData(M, M); for (let k = 0; k < M * M; k++) { const a = f(k); d.data[k * 4] = c[0]; d.data[k * 4 + 1] = c[1]; d.data[k * 4 + 2] = c[2]; d.data[k * 4 + 3] = a * 255; } x.putImageData(d, 0, 0); return m; };
  const pose = (x, m, op) => { x.globalCompositeOperation = op; x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high'; x.drawImage(m, -S / N, -S / N, M * S / N, M * S / N); x.globalCompositeOperation = 'source-over'; };
  const remplir = (x, im, f) => { const p = x.createPattern(doux(im, f), 'repeat'); p.setTransform(new DOMMatrix([S / 128, 0, 0, S / 128, 0, 0])); x.fillStyle = p; x.fillRect(0, 0, L, L); };
  const route = cases((x, y) => +ROAD.has(at(x, y))), pierre = cases((x, y) => +STONE.has(at(x, y))), terre = cases((x, y) => +!EAU.has(at(x, y))), a1 = o => o.some(v => v), n1 = ond(301, .17, .07), R = a1(route) && champ(route), Q = a1(pierre) && champ(pierre);
  const noms = []; for (let j = 0; j < G; j++) for (let i = 0; i < G; i++) { const b = biomeOf(X0 + i - 2, Y0 + j - 2); if (!noms.includes(b)) noms.push(b); } noms.sort(); const t1 = mk(L), x1 = t1.getContext('2d'), t2 = mk(L), x2 = t2.getContext('2d'); let cumul = null;
  const mR = R && masque(k => lis(.455, .53, R[k] + n1[k])), mO = R && masque(k => { const v = R[k] + n1[k]; return .34 * lis(.4, .49, v) * (1 - lis(.49, .68, v)); }, [38, 30, 48]), mQ = Q && masque(k => lis(.54, .6, Q[k] + n1[k] * .8)), mP = Q && masque(k => { const v = Q[k] + n1[k] * .8; return .3 * lis(.42, .57, v) * (1 - lis(.57, .8, v)); }, [58, 40, 44]);
  for (const b of noms) {
    const c = x1; c.globalCompositeOperation = 'source-over'; remplir(c, tex(`${b}_g`), .22);
    if (R) { x2.clearRect(0, 0, L, L); remplir(x2, tex(`${b}_p`), .3); pose(x2, mR, 'destination-in'); c.drawImage(t2, 0, 0); pose(c, mO, 'source-over'); }
    if (Q) { x2.clearRect(0, 0, L, L); remplir(x2, tex(`${b}_s`), .34); pose(x2, mQ, 'destination-in'); c.drawImage(t2, 0, 0); pose(c, mP, 'source-over'); }
    if (noms.length > 1) { const w = champ(cases((x, y) => +(biomeOf(x, y) === b))), n = ond(311 + b.length * 7 + b.charCodeAt(0), .3, .12), z = new Float32Array(M * M); for (let k = 0; k < z.length; k++) z[k] = Math.max(0, w[k] + n[k] * (w[k] > 0 && w[k] < 1 ? 1 : 0)) ** 2; if (cumul) { const av = cumul; cumul = av.map((v, k) => v + z[k]); pose(c, masque(k => cumul[k] > 0 ? z[k] / cumul[k] : 0), 'destination-in'); } else cumul = z; }
    q.drawImage(t1, 0, 0); x1.clearRect(0, 0, L, L);
  }
  if (terre.some(v => !v)) { // rivage : berge arrondie, talus, puis liseré d'écume
    const E = champ(terre), B = champ(terre, 3), sec = k => E[k] + n1[k] * .7; pose(q, masque(k => .3 * (1 - lis(.5, .78, sec(k))) * lis(.45, .5, sec(k)), [60, 44, 30]), 'source-atop'); pose(q, masque(k => lis(.46, .54, sec(k))), 'destination-in');
    const b = biomeOf(X0 + 4, Y0 + 4); pose(q, masque(k => lis(.44, .52, B[k] + n1[k] * .7), moyenne(tex(`${b}_p`), .56)), 'destination-over'); const ec = k => Math.max(E[k], B[k]) + n1[k] * 1.3; pose(q, masque(k => .78 * lis(.35, .42, ec(k)), [236, 250, 255]), 'destination-over'); pose(q, masque(k => .26 * lis(.14, .34, ec(k)), [214, 246, 255]), 'destination-over');
  }
}
// Parois de grotte : bords naturels, hauteur de roche éclairée, sommet dans le noir. Peint par-dessus le sol, avec les mêmes courbes.
const TEINTE = { roche: [[74, 62, 92], [26, 20, 40]], glace: [[96, 140, 176], [24, 40, 66]], lave: [[92, 54, 52], [30, 14, 22]], tombe: [[196, 146, 88], [52, 34, 26]], val: [[128, 104, 78], [30, 46, 30]] };
export const styleGrotte = b => b === 'prehisto' ? 'val' : ['desert', 'pharaon'].includes(b) ? 'tombe' : ['snow', 'ice', 'banquise', 'cloud'].includes(b) ? 'glace' : ['ash', 'ember', 'canyon'].includes(b) ? 'lave' : 'roche';
export function peindreParois(q, S, CS, cx, cy, { world, tex, biomeOf }) {
  const X0 = cx * CS, Y0 = cy * CS, G = CS + 6, M = CS * N + 2, L = CS * S, o = new Float32Array(G * G); let un = false; for (let j = 0; j < G; j++) for (let i = 0; i < G; i++) { const m = world.at(X0 + i - 3, Y0 + j - 3) === T.WALL || Y0 + j - 3 < ZH; o[j * G + i] = m ? 0 : 1; un ||= m; } if (!un) return;
  const st = styleGrotte(biomeOf(X0 + 4, Y0 + 4)), dr = st === 'tombe', [cl, no] = TEINTE[st], F = (x, y) => { const u = x - .5, v = y - .5, a = Math.round(u), b = Math.round(v), f = u - a, h = v - b, A = [.5 * (.5 - f) ** 2, .75 - f * f, .5 * (.5 + f) ** 2], B = [.5 * (.5 - h) ** 2, .75 - h * h, .5 * (.5 + h) ** 2]; let r = 0; for (let m = 0; m < 3; m++) for (let n = 0; n < 3; n++) r += (o[(b + m + 2) * G + a + n + 2] ?? 0) * A[n] * B[m]; return r; };
  const c = mk(M), x = c.getContext('2d'), d = x.createImageData(M, M), HT = .95; for (let j = 0; j < M; j++) for (let i = 0; i < M; i++) {
    const px = (i - .5) / N, py = (j - .5) / N, gx = X0 + px, gy = Y0 + py, w = dr ? 0 : (bruit(gx / .9, gy / .9, 331) - .5) * .2 + (bruit(gx * 3, gy * 3, 332) - .5) * .07, s = F(px, py) + w, k = (j * M + i) * 4, mur = 1 - lis(.47, .53, s); if (mur <= 0) { const om = 1 - lis(.5, .9, s); d.data.set([14, 8, 26, om * 150], k); continue; }
    let p = 0; for (let n = 1; n <= 6; n++) if (F(px, Math.min(CS + 2, py + n * HT / 6)) + w > .6) { p = 1 - (n - 1) / 6; break; } // p : hauteur vue sur la paroi, 1 au pied
    const br = dr ? ((Math.floor(gy * 3) * .5 + gx * 1.5) % 1 < .06 || (gy * 3) % 1 < .12 ? .72 : 1) : .78 + .44 * bruit(gx * 1.6, gy * 3.4, 333) + .2 * (bruit(gx * 5, gy * 6, 334) - .5), lu = p ? br * (.55 + .5 * (1 - p)) : .8 + .3 * bruit(gx / 2, gy / 2, 335), C = p ? cl : no, arete = p && p < .2 ? 1.35 : 1; const loin = p ? 1 : lis(.02, .42, s); d.data.set([7 + (C[0] * lu * arete - 7) * loin, 4 + (C[1] * lu * arete - 4) * loin, 14 + (C[2] * lu * arete - 14) * loin, mur * 255], k); }
  x.putImageData(d, 0, 0); q.imageSmoothingEnabled = true; q.imageSmoothingQuality = 'high'; q.drawImage(c, -S / N, -S / N, M * S / N, M * S / N);
}
// cases où l'eau doit être peinte : l'eau et ses voisines, car la berge est arrondie
let MOU = null; export function mouille(world, x, y) { if (!MOU) { MOU = new Uint8Array(W * H); for (let b = 0; b < IY; b++) for (let a = 0; a < W; a++) if (EAU.has(world.t[b * W + a])) for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const X = a + i, Y = b + j; if (X >= 0 && Y >= 0 && X < W && Y < H) MOU[Y * W + X] = 1; } } return x < 0 || y < 0 || x >= W || y >= H || MOU[y * W + x]; }
// ---------- brume ----------
// distance signée (en cases) à la zone fermée la plus proche : positive dehors, négative dedans. Les zones du bord s'étendent à l'infini.
function rect(r) { const [a, b] = regionCell(r), I = 1e6; return [a ? a * RW : -I, b ? b * RW : -I, a * RW + RW >= W ? I : a * RW + RW, b * RW + RW >= ZH ? I : b * RW + RW]; }
export function zonesBrume(n, ok, x0, y0, x1, y1) { const F = [], O = []; for (let r = 0; r < n; r++) { const q = rect(r); if (q[0] > x1 + 12 || q[2] < x0 - 12 || q[1] > y1 + 12 || q[3] < y0 - 12) continue; (ok(r) ? O : F).push(q); } return { F, O }; }
const dist = (L, x, y) => { let m = 99; for (const [a, b, c, d] of L) { const e = Math.hypot(Math.max(a - x, 0, x - c), Math.max(b - y, 0, y - d)); if (e < m) m = e; } return m; };
const TOILES = new Map();
// g : dessin ; (ox, oy) coin haut gauche en pixels du monde ; VW, VH taille de la vue ; c : cases par pixel du monde
export function brume(g, Z, now, ox, oy, VW, VH, c = 1 / 64, pas = 13) {
  if (!Z.F.length) return; const w = Math.ceil(VW / pas) + 3, h = Math.ceil(VH / pas) + 3; let K = TOILES.get(pas); if (!K || K.w !== w || K.h !== h) { const C = mk(w, h), X = C.getContext('2d'); TOILES.set(pas, K = { w, h, C, X, D: X.createImageData(w, h) }); } const e = Math.max(1, pas * c * 1.6), gx = Math.floor(ox / pas) - 1, gy = Math.floor(oy / pas) - 1, D = K.D.data, t = now / 1000; let vu = false;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const o = (j * w + i) * 4, X = (gx + i + .5) * pas * c, Y = (gy + j + .5) * pas * c, x = X / e, y = Y / e, f = dist(Z.F, X, Y) / e; if (f > 5) { D[o + 3] = 0; continue; } const s = f > 0 ? f : -dist(Z.O, X, Y) / e; vu = true;
    const n = bruit(x / 3.4 + t * .1, y / 2.6 - t * .035, 401) * .62 + bruit(x / 1.5 - t * .13, y / 1.25 + t * .05, 402) * .38, m = bruit(x / 6 - t * .05, y / 4.2 + t * .03, 403) * .6 + bruit(x / 2.2 + t * .09, y / 1.8, 404) * .4, d = s + (n - .5) * 5.2, a = 1 - lis(-3.4, 2.9, d), k = lis(.22, .78, m);
    D[o] = 92 + 92 * k; D[o + 1] = 74 + 88 * k; D[o + 2] = 142 + 72 * k; D[o + 3] = a * 250;
  }
  if (!vu) return; K.X.putImageData(K.D, 0, 0); g.save(); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(K.C, gx * pas - ox, gy * pas - oy, w * pas, h * pas); g.restore();
}
