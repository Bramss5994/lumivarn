// Eau vivante : houle poussée par le vent, reflets du ciel et du soleil, transparence près des rives, écume, caustiques. Peinte par la carte graphique sous le décor.
import { T, W, H, IY, hash } from '/shared/world.js';
const VS = `#version 300 es
in vec2 p; out vec2 v; void main(){ v = p * .5 + .5; gl_Position = vec4(p, 0., 1.); }`;
export const FS = `#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform vec2 org, vue, monde, vent; uniform float t, jour, nuit, force, calme; uniform vec3 ciel, soleil; uniform sampler2D terre, fond; uniform vec2 heros;
float h1(vec2 q){ q = fract(q * vec2(.1031, .1030)); q += dot(q, q.yx + 33.33); return fract((q.x + q.y) * q.x); }
float ns(vec2 q){ vec2 i = floor(q), f = fract(q); f = f * f * f * (f * (f * 6. - 15.) + 10.); return mix(mix(h1(i), h1(i + vec2(1, 0)), f.x), mix(h1(i + vec2(0, 1)), h1(i + 1.), f.x), f.y); }
mat2 R = mat2(.8, .6, -.6, .8);
// hauteur de l'eau : trains de vagues portés par le vent, rides fines, rafales
float raf(vec2 p){ return smoothstep(.35, .8, ns(p * .11 - vent * t * .16)); }
float haut(vec2 p, float g){
  vec2 d = normalize(vent), n = vec2(-d.y, d.x); vec2 q = p + vec2(ns(p * .45 + t * .08), ns(p * .45 + 9. - t * .07)) * 1.5; float a = 0.;
  a += sin(dot(q, d) * 2.1 - t * 1.55) * .34; a += sin(dot(q, normalize(d + n * .55)) * 3.4 - t * 2.1 + 1.3) * .2; a += sin(dot(q, normalize(d - n * .7)) * 4.9 - t * 2.6 + 4.) * .13;
  vec2 r = p * 1.6 - vent * t * .55; float f = 0., k = .5; for (int i = 0; i < 4; i++) { f += (1. - abs(ns(r) * 2. - 1.)) * k; r = R * r * 2.03 + vec2(t * .22, -t * .17); k *= .5; }
  return a * (.6 + .5 * g) + f * (.42 + .5 * g); }
float caus(vec2 p){ vec2 q = p * 1.15; float c = 0.; for (int i = 0; i < 2; i++) { q += vec2(ns(q * .9 + t * .25), ns(q * .9 - t * .22 + 7.)) * 1.3; c += pow(1. - abs(ns(q * 1.25) * 2. - 1.), 7.); q = R * q * 1.3; } return c; }
void main(){
  vec2 p = org + vec2(v.x, 1. - v.y) * vue; vec2 uv = p / monde; float g = raf(p) * force; float s = texture(terre, uv).r; // 1 au bord, 0 au large
  float e = .045, h = haut(p, g), hx = haut(p + vec2(e, 0.), g), hy = haut(p + vec2(0., e), g); vec3 n = normalize(vec3((h - hx) / e * .2, (h - hy) / e * .2, 1.));
  vec3 c = texture(fond, (p + n.xy * .5) / monde).rgb; float pr = smoothstep(.02, .62, s); // pr : haut-fond
  vec3 large = c * vec3(.42, .55, .74), peu = mix(c, vec3(.56, .95, .9), .42) * 1.1; vec3 col = mix(large, peu, pr); col *= .86 + .28 * smoothstep(-.3, 1.1, h);
  col += vec3(.55, .9, .85) * caus(p + n.xy * .9) * (.05 + .3 * pr) * (1. - nuit * .75); // lumière dansante au fond
  float fr = pow(1. - max(0., n.z * .82 + n.y * .42), 2.2); vec3 nu = mix(ciel, vec3(1.), smoothstep(.5, .85, ns(p * .22 + n.xy * 2.4 - vent * t * .035)) * .55); col = mix(col, nu, clamp(fr * 1.5, 0., .62)); // ciel et nuages en reflet
  vec3 L = normalize(vec3(.42, -.55, .72)), V = normalize(vec3(0., .45, 1.)); float sp = pow(max(0., dot(reflect(-L, n), V)), 90.); float et = pow(max(0., dot(reflect(-L, normalize(n + vec3((ns(p * 9. + t * 1.3) - .5) * .5, (ns(p * 9. - t * 1.1 + 5.) - .5) * .5, 0.))), V)), 260.); float sc = smoothstep(.55, .9, ns(p * 1.7 + t * .5)) * smoothstep(.4, 1.1, h); col += soleil * (sp * .3 * smoothstep(.3, .9, ns(p * .6 - vent * t * .2)) + et * .8 * sc) * (1. - calme * .5); // éclats
  float hv = .5 + .5 * sin(dot(p + vec2(ns(p * .45 + t * .08)) * 1.5, normalize(vent)) * 2.1 - t * 1.55); col *= .9 + .2 * hv; float cr = smoothstep(1.08, 1.4, h + g * .24) * smoothstep(.35, .75, ns(p * 5. + t * .6)); col = mix(col, vec3(.96, 1., 1.), cr * .6 * (.2 + g)); // crêtes
  float b = s + (ns(p * 2.2 + t * .15) - .5) * .17, on = sin((b * 15.) + t * 1.15 + ns(p * .8) * 4.); float ec = smoothstep(.55, .98, on) * smoothstep(.3, .56, b) * (1. - smoothstep(.62, .74, b) * .2); float tr = smoothstep(.35, .7, ns(p * 6.5 + vec2(t * .3, -t * .2)) * .6 + ns(p * 13.) * .4); col = mix(col, vec3(.97, 1., 1.), ec * tr * .8); col = mix(col, vec3(1.), smoothstep(.58, .68, b) * .55); // vagues qui lèchent la rive
  float dh = length((p - heros) * vec2(1., 1.5)); col += vec3(.5) * smoothstep(.06, .0, abs(fract(dh * 1.4 - t * .8) - .5) - .42) * exp(-dh * 1.3) * .0;
  o = vec4(col, 1.);
}`;
export class Eau {
  constructor(world, couleurs) { // couleurs(x, y) -> [r, g, b] 0..255 de l'eau à cet endroit
    const cv = this.cv = document.createElement('canvas'); cv.width = cv.height = 4; const g = this.g = cv.getContext('webgl2', { alpha: false, antialias: false, depth: false, powerPreference: 'high-performance' }); if (!g) return; this.world = world; this.couleurs = couleurs; cv.addEventListener('webglcontextlost', e => { e.preventDefault(); this.ok = false; }); cv.addEventListener('webglcontextrestored', () => this.init()); try { this.init(); } catch (e) { console.warn('eau', e.message); this.ok = false; }
  }
  init() {
    const g = this.g, p = this.p = g.createProgram(); for (const [k, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, FS]]) { const h = g.createShader(k); g.shaderSource(h, s); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(h)); g.attachShader(p, h); } g.bindAttribLocation(p, 0, 'p'); g.linkProgram(p); g.useProgram(p); this.u = {}; for (let i = 0; i < g.getProgramParameter(p, g.ACTIVE_UNIFORMS); i++) { const n = g.getActiveUniform(p, i).name; this.u[n] = g.getUniformLocation(p, n); }
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
    // proximité de la terre, adoucie, puis couleur de l'eau de chaque région, fondue
    const S = new Set([T.WATER, T.BRIDGE, T.BRIDGE2]), h = this.h = IY, t = this.world.t; let a = new Float32Array(W * h); for (let i = 0; i < a.length; i++) a[i] = S.has(t[i]) ? 0 : 1; for (let n = 0; n < 2; n++) for (const [dx, dy] of [[1, 0], [0, 1]]) { const b = new Float32Array(W * h); for (let y = 0; y < h; y++) for (let x = 0; x < W; x++) { const q = (k) => a[Math.max(0, Math.min(h - 1, y + dy * k)) * W + Math.max(0, Math.min(W - 1, x + dx * k))]; b[y * W + x] = q(-2) * .0625 + q(-1) * .25 + q(0) * .375 + q(1) * .25 + q(2) * .0625; } a = b; }
    const terre = new Uint8Array(W * h); for (let i = 0; i < a.length; i++) terre[i] = a[i] * 255; const k = 4, w4 = W / k, h4 = Math.ceil(h / k), fond = new Uint8Array(w4 * h4 * 4); for (let y = 0; y < h4; y++) for (let x = 0; x < w4; x++) fond.set([...this.couleurs(Math.min(W - 1, x * k + 2), Math.min(h - 1, y * k + 2)), 255], (y * w4 + x) * 4);
    const tex = (i, n, w, hh, f0, f1, d) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.pixelStorei(g.UNPACK_ALIGNMENT, 1); g.texImage2D(g.TEXTURE_2D, 0, f0, w, hh, 0, f1, g.UNSIGNED_BYTE, d); for (const [a, b] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, a, b); g.uniform1i(this.u[n], i); }; tex(0, 'terre', W, h, g.R8, g.RED, terre); tex(1, 'fond', w4, h4, g.RGBA, g.RGBA, fond); this.ok = true;
  }
  // (x, y) coin haut gauche en cases, (vw, vh) taille en cases, px pixels par case
  peindre(x, y, vw, vh, px, now, o) {
    if (!this.ok) return null; const g = this.g, w = Math.ceil(vw * px), h = Math.ceil(vh * px); if (this.cv.width !== w || this.cv.height !== h) { this.cv.width = w; this.cv.height = h; } g.viewport(0, 0, w, h); const u = this.u, t = now / 1000, a = .5 + .35 * Math.sin(t / 47) + .2 * Math.sin(t / 19); g.uniform2f(u.org, x, y); g.uniform2f(u.vue, w / px, h / px); g.uniform2f(u.monde, W, this.h); g.uniform2f(u.vent, Math.cos(a), Math.sin(a)); g.uniform1f(u.t, t % 3600); g.uniform1f(u.nuit, o.nuit); g.uniform1f(u.force, o.force); g.uniform1f(u.calme, o.calme || 0); g.uniform3fv(u.ciel, o.ciel); g.uniform3fv(u.soleil, o.soleil); g.drawArrays(g.TRIANGLES, 0, 3); return this.cv;
  }
}
// force du vent selon le décor : la mer est vive, les étangs et les grottes presque lisses
export const VENT = { mer: .75, large: 1, banquise: .55, beach: .55, coral: .6, storm: 1, cloud: .7, swamp: .12, drowned: .25, abyss: .2, desert: .15, pharaon: .15, ash: .2, ember: .2 };
