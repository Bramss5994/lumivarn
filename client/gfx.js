// Rendu final par la carte graphique : éclairage dynamique, halos, profondeur de champ, rayons, chaleur, caustiques, étalonnage.
const VS = `#version 300 es
in vec2 p; out vec2 v; void main(){ v = p * .5 + .5; gl_Position = vec4(p, 0., 1.); }`;
const H = `#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D t; uniform vec2 px;`;
const DOWN = H + `uniform float cut; void main(){ vec3 c = vec3(0.); for (int i = 0; i < 4; i++) { vec2 d = vec2(i % 2 == 0 ? -1. : 1., i < 2 ? -1. : 1.); c += texture(t, v + d * px).rgb; } c *= .25; if (cut > 0.) { float l = max(c.r, max(c.g, c.b)); c *= smoothstep(cut, cut + .28, l); } o = vec4(c, 1.); }`;
const BLUR = H + `uniform vec2 dir; void main(){ vec3 c = texture(t, v).rgb * .227; float w[4] = float[](.1946, .1216, .054, .0162); for (int i = 0; i < 4; i++) { vec2 d = dir * px * (float(i) * 1.35 + 1.2); c += (texture(t, v + d).rgb + texture(t, v - d).rgb) * w[i]; } o = vec4(c, 1.); }`;
const FINAL = H + `
uniform sampler2D b1, b2, b3, soft; uniform float time, bloom, dof, rays, heat, caust, grain, sharp, focus, sat, flash; uniform vec3 amb, tintA, tintB; uniform int nl; uniform vec4 L[40]; uniform vec3 C[40]; uniform float asp; uniform vec2 cam;
float hh(vec2 q){ return fract(sin(dot(q, vec2(127.1, 311.7))) * 43758.5453); }
float ns(vec2 q){ vec2 i = floor(q), f = fract(q); f = f * f * (3. - 2. * f); return mix(mix(hh(i), hh(i + vec2(1, 0)), f.x), mix(hh(i + vec2(0, 1)), hh(i + 1.), f.x), f.y); }
void main(){
  vec2 u = v; if (heat > 0.) u += vec2(ns(v * vec2(18., 26.) + vec2(0., -time * 1.6)) - .5, 0.) * .0035 * heat;
  vec3 c = texture(t, u).rgb; if (sharp > 0.) { vec3 n = texture(t, u + vec2(px.x, 0.)).rgb + texture(t, u - vec2(px.x, 0.)).rgb + texture(t, u + vec2(0., px.y)).rgb + texture(t, u - vec2(0., px.y)).rgb; c = clamp(c + (c - n * .25) * sharp, 0., 1.); }
  if (dof > 0.) { float d = smoothstep(.2, .62, abs(v.y - focus)) * dof; c = mix(c, texture(soft, u).rgb, d); }
  vec3 su = vec3(0.); for (int i = 0; i < nl; i++) { vec2 d = (v - L[i].xy) * vec2(asp, 1.); float k = max(0., 1. - length(d) / L[i].z); su += C[i] * k * k * L[i].w; }
  su = su / (1. + su * .55); vec3 li = amb + su * max(vec3(.07), 1.12 - amb); c *= li;
  if (caust > 0.) { vec2 q = (v * vec2(asp, 1.) + cam) * 9.; float a = ns(q + vec2(time * .35, time * .2)), b = ns(q * 1.7 - vec2(time * .3, time * .25)); c += vec3(.25, .55, .6) * pow(1. - abs(a - b), 14.) * .22 * caust; }
  if (rays > 0.) { vec2 q = v * vec2(asp, 1.); float s = q.x * .82 + q.y * .58 + cam.x * .5; float r = ns(vec2(s * 5. + time * .05, time * .04)) * ns(vec2(s * 13. - time * .07, 3.)); c += tintB * smoothstep(.28, .75, r) * (.25 + .75 * v.y) * rays * .2 * (1. - .75 * dot(c, vec3(.333))); }
  vec3 bl = (texture(b1, u).rgb * .45 + texture(b2, u).rgb * .7 + texture(b3, u).rgb * .85) * bloom * (.35 + .65 * li); c += bl * (1. - min(c, vec3(1.)) * .82);
  float l = dot(c, vec3(.299, .587, .114)); c = mix(vec3(l), c, sat); c = mix(c * tintA, c * tintB, smoothstep(.1, .85, l)); vec3 hi = max(c - .78, 0.); c = min(c, vec3(.78)) + hi / (1. + hi * 2.6);
  c = mix(c, smoothstep(vec3(0.), vec3(1.), c), .18); vec2 w = v - .5; c *= 1. - dot(w, w) * .55; c += (hh(v * 917. + fract(time)) - .5) * grain; c = mix(c, vec3(1.), flash); o = vec4(c, 1.);
}`;
// AMD FidelityFX Super Resolution 1 (EASU puis RCAS), adapté du code publié par AMD sous licence MIT :
/* Copyright (c) 2021 Advanced Micro Devices, Inc. All rights reserved.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE. */
const EASU = H + `
vec3 C(ivec2 q){ return texelFetch(t, clamp(q, ivec2(0), textureSize(t, 0) - 1), 0).rgb; } float Lu(vec3 c){ return c.b * .5 + (c.r * .5 + c.g); }
void tap(inout vec3 aC, inout float aW, vec2 off, vec2 dir, vec2 len, float lob, float clp, vec3 c){ vec2 q = vec2(off.x * dir.x + off.y * dir.y, off.x * -dir.y + off.y * dir.x) * len; float d2 = min(dot(q, q), clp), wB = .4 * d2 - 1., wA = lob * d2 - 1.; wB *= wB; wA *= wA; wB = 1.5625 * wB - .5625; float w = wB * wA; aC += c * w; aW += w; }
void seti(inout vec2 dir, inout float len, float w, float lA, float lB, float lC, float lD, float lE){ float dc = lD - lC, cb = lC - lB, dx = lD - lB; dir.x += dx * w; float lx = clamp(abs(dx) / max(max(abs(dc), abs(cb)), 1e-5), 0., 1.); len += lx * lx * w; float ec = lE - lC, ca = lC - lA, dy = lE - lA; dir.y += dy * w; float ly = clamp(abs(dy) / max(max(abs(ec), abs(ca)), 1e-5), 0., 1.); len += ly * ly * w; }
void main(){ vec2 pp = v * vec2(textureSize(t, 0)) - .5, fp = floor(pp); pp -= fp; ivec2 q = ivec2(fp);
  vec3 b = C(q + ivec2(0, -1)), c = C(q + ivec2(1, -1)), e = C(q + ivec2(-1, 0)), f = C(q), g = C(q + ivec2(1, 0)), h = C(q + ivec2(2, 0)), i = C(q + ivec2(-1, 1)), j = C(q + ivec2(0, 1)), k = C(q + ivec2(1, 1)), l = C(q + ivec2(2, 1)), n = C(q + ivec2(0, 2)), oo = C(q + ivec2(1, 2));
  float bL = Lu(b), cL = Lu(c), eL = Lu(e), fL = Lu(f), gL = Lu(g), hL = Lu(h), iL = Lu(i), jL = Lu(j), kL = Lu(k), lL = Lu(l), nL = Lu(n), oL = Lu(oo); vec2 dir = vec2(0.); float len = 0.;
  seti(dir, len, (1. - pp.x) * (1. - pp.y), bL, eL, fL, gL, jL); seti(dir, len, pp.x * (1. - pp.y), cL, fL, gL, hL, kL); seti(dir, len, (1. - pp.x) * pp.y, fL, iL, jL, kL, nL); seti(dir, len, pp.x * pp.y, gL, jL, kL, lL, oL);
  float r = dot(dir, dir); if (r < 1. / 32768.) dir = vec2(1., 0.); else dir *= inversesqrt(r); len *= .5; len *= len; float st = dot(dir, dir) / max(abs(dir.x), abs(dir.y)); vec2 len2 = vec2(1. + (st - 1.) * len, 1. - .5 * len); float lob = .5 - .29 * len, clp = 1. / lob;
  vec3 mn = min(min(f, g), min(j, k)), mx = max(max(f, g), max(j, k)), aC = vec3(0.); float aW = 0.;
  tap(aC, aW, vec2(0, -1) - pp, dir, len2, lob, clp, b); tap(aC, aW, vec2(1, -1) - pp, dir, len2, lob, clp, c); tap(aC, aW, vec2(-1, 1) - pp, dir, len2, lob, clp, i); tap(aC, aW, vec2(0, 1) - pp, dir, len2, lob, clp, j); tap(aC, aW, vec2(0, 0) - pp, dir, len2, lob, clp, f); tap(aC, aW, vec2(-1, 0) - pp, dir, len2, lob, clp, e); tap(aC, aW, vec2(1, 1) - pp, dir, len2, lob, clp, k); tap(aC, aW, vec2(2, 1) - pp, dir, len2, lob, clp, l); tap(aC, aW, vec2(2, 0) - pp, dir, len2, lob, clp, h); tap(aC, aW, vec2(1, 0) - pp, dir, len2, lob, clp, g); tap(aC, aW, vec2(1, 2) - pp, dir, len2, lob, clp, oo); tap(aC, aW, vec2(0, 2) - pp, dir, len2, lob, clp, n);
  o = vec4(min(mx, max(mn, aC / aW)), 1.); }`;
const RCAS = H + `uniform float con; vec3 C(ivec2 q){ return texelFetch(t, clamp(q, ivec2(0), textureSize(t, 0) - 1), 0).rgb; }
void main(){ ivec2 q = ivec2(gl_FragCoord.xy); vec3 b = C(q + ivec2(0, -1)), d = C(q + ivec2(-1, 0)), e = C(q), f = C(q + ivec2(1, 0)), h = C(q + ivec2(0, 1)), mn = min(min(b, d), min(f, h)), mx = max(max(b, d), max(f, h)), lo = min(mn, e) / max(4. * mx, vec3(1e-4)), hi = (1. - max(mx, e)) / min(4. * mn - 4., vec3(-1e-4)), L = max(-lo, hi); float lobe = max(-.1875, min(max(L.r, max(L.g, L.b)), 0.)) * con; o = vec4((lobe * (b + d + f + h) + e) / (4. * lobe + 1.), 1.); }`;
export class Gfx {
  constructor(cv) {
    this.cv = cv; const g = this.g = cv.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'high-performance', desynchronized: false }); if (!g) return; this.ok = true; cv.addEventListener('webglcontextlost', e => { e.preventDefault(); this.ok = false; }); cv.addEventListener('webglcontextrestored', () => this.init()); this.init();
    const e = g.getExtension('WEBGL_debug_renderer_info'); this.name = e ? String(g.getParameter(e.UNMASKED_RENDERER_WEBGL)) : ''; this.soft = /swiftshader|llvmpipe|basic render|software/i.test(this.name);
  }
  init() {
    const g = this.g, prog = f => { const p = g.createProgram(); for (const [k, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, f]]) { const h = g.createShader(k); g.shaderSource(h, s); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(h)); g.attachShader(p, h); } g.bindAttribLocation(p, 0, 'p'); g.linkProgram(p); const u = {}; for (let i = 0; i < g.getProgramParameter(p, g.ACTIVE_UNIFORMS); i++) { const n = g.getActiveUniform(p, i).name; u[n.replace('[0]', '')] = g.getUniformLocation(p, n); } return { p, u }; };
    this.down = prog(DOWN); this.blur = prog(BLUR); this.final = prog(FINAL); this.easu = prog(EASU); this.rcas = prog(RCAS); const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); this.src = this.tex(4, 4); this.sz = ''; this.ok = true;
  }
  tex(w, h) { const g = this.g, t = g.createTexture(); g.bindTexture(g.TEXTURE_2D, t); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, w, h, 0, g.RGBA, g.UNSIGNED_BYTE, null); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); return t; }
  target(w, h) { const g = this.g, t = this.tex(w, h), f = g.createFramebuffer(); g.bindFramebuffer(g.FRAMEBUFFER, f); g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, t, 0); return { t, f, w, h }; }
  size(w, h, W = w, HH = h) { const k = [w, h, W, HH].join(); if (k === this.sz) return; const g = this.g; for (const a of this.T || []) { g.deleteTexture(a.t); g.deleteFramebuffer(a.f); } this.sz = k; this.lw = w; this.lh = h; this.cv.width = W; this.cv.height = HH; this.up = W > w ? [this.target(w, h), this.target(W, HH)] : null; const n = [2, 2, 4, 4, 8, 8, 16, 16, 2].map(d => this.target(Math.max(1, w / d | 0), Math.max(1, h / d | 0))); this.T = this.up ? [...n, ...this.up] : n; }
  pass(p, to, src, set) { const g = this.g; g.useProgram(p.p); g.bindFramebuffer(g.FRAMEBUFFER, to ? to.f : null); g.viewport(0, 0, to ? to.w : this.cv.width, to ? to.h : this.cv.height); g.activeTexture(g.TEXTURE0); g.bindTexture(g.TEXTURE_2D, src.t || src); g.uniform1i(p.u.t, 0); g.uniform2f(p.u.px, 1 / (src.w || this.lw), 1 / (src.h || this.lh)); set?.(p.u); g.drawArrays(g.TRIANGLES, 0, 3); }
  // o : réglages de l'image ; lights : [x, y (0..1, haut en bas), rayon, force, r, g, b]
  draw(from, o, lights) {
    if (!this.ok) return false; const g = this.g, T = (this.size(from.width, from.height, o.out?.[0], o.out?.[1]), this.T); g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true); g.activeTexture(g.TEXTURE0); g.bindTexture(g.TEXTURE_2D, this.src); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, from);
    const bl = (a, b, k = 1) => { this.pass(this.blur, b, a, u => g.uniform2f(u.dir, k, 0)); this.pass(this.blur, a, b, u => g.uniform2f(u.dir, 0, k)); };
    if (o.dof > 0) { this.pass(this.down, T[8], this.src, u => g.uniform1f(u.cut, 0)); bl(T[8], T[0], 1.5); bl(T[8], T[0], 2.2); } if (o.bloom > 0) { this.pass(this.down, T[0], this.src, u => g.uniform1f(u.cut, o.cut ?? .72)); this.pass(this.down, T[2], T[0], u => g.uniform1f(u.cut, 0)); bl(T[2], T[3]); this.pass(this.down, T[4], T[2], u => g.uniform1f(u.cut, 0)); bl(T[4], T[5]); this.pass(this.down, T[6], T[4], u => g.uniform1f(u.cut, 0)); bl(T[6], T[7], 1.4); }
    const A = lights.slice(0, 40), f4 = new Float32Array(160), f3 = new Float32Array(120); A.forEach((l, i) => { f4.set([l[0], 1 - l[1], l[2], l[3]], i * 4); f3.set([l[4], l[5], l[6]], i * 3); });
    this.pass(this.final, this.up ? this.up[0] : null, this.src, u => { [[1, 'b1', T[2].t], [2, 'b2', T[4].t], [3, 'b3', T[6].t], [4, 'soft', T[8].t]].forEach(([i, n, t]) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, t); g.uniform1i(u[n], i); }); g.activeTexture(g.TEXTURE0); for (const k of ['time', 'bloom', 'dof', 'rays', 'heat', 'caust', 'grain', 'sharp', 'focus', 'sat', 'flash']) g.uniform1f(u[k], o[k] ?? 0); g.uniform3fv(u.amb, o.amb); g.uniform3fv(u.tintA, o.tintA); g.uniform3fv(u.tintB, o.tintB); g.uniform1i(u.nl, A.length); g.uniform4fv(u.L, f4); g.uniform3fv(u.C, f3); g.uniform1f(u.asp, this.cv.width / this.cv.height); g.uniform2fv(u.cam, o.cam); }); if (this.up) { this.pass(this.easu, this.up[1], this.up[0]); this.pass(this.rcas, null, this.up[1], u => g.uniform1f(u.con, .87)); } return true;
  }
}
// ---------- réglages ----------
export const PRESETS = {
  rapide: { nom: 'Rapide', info: 'PC portable ou carte intégrée', hd: 0, scale: .75, fsr: 0, post: 0, bloom: 0, dof: 0, rays: 0, ombres: 0, reflets: 0, parts: .4, fps: 60 },
  equilibree: { nom: 'Équilibrée', info: '2 Go de mémoire vidéo', hd: 0, scale: .67, fsr: 1, post: 1, bloom: .7, dof: 0, rays: 0, ombres: 1, reflets: 0, parts: .8, fps: 60 },
  belle: { nom: 'Belle', info: '3 Go de mémoire vidéo', hd: 1, scale: 1, fsr: 0, post: 1, bloom: 1, dof: .5, rays: 1, ombres: 1, reflets: 1, parts: 1, fps: 0 },
  ultra: { nom: 'Ultra', info: '4 Go de mémoire vidéo', hd: 1, scale: 1.5, fsr: 0, post: 1, bloom: 1, dof: .8, rays: 1, ombres: 1, reflets: 1, parts: 1.5, fps: 0 },
};
const COMMON = { hd2d: 1, jour: 1, secousses: 1, flashs: 1, zoom: 1, ui: 1, vib: 1, plein: 1, fpsVu: 0, lum: 1 };
export const Q = { mode: '', ...COMMON }; const KEY = 'lumi-images';
export function setPreset(k) { const { nom, info, ...v } = PRESETS[k]; Object.assign(Q, v, { mode: k }); saveQ(); }
export function saveQ() { try { localStorage.setItem(KEY, JSON.stringify(Q)); } catch { } }
export function initQ(gfx) { let o = null; try { o = JSON.parse(localStorage.getItem(KEY)); } catch { } setDefault(gfx); if (o && typeof o === 'object') for (const k of Object.keys(Q)) if (typeof o[k] === typeof Q[k]) Q[k] = o[k]; }
function setDefault(gfx) { const { nom, info, ...v } = PRESETS[!gfx.ok || gfx.soft ? 'rapide' : /intel|uhd|iris|vega 8|radeon\(tm\) graphics/i.test(gfx.name) ? 'equilibree' : 'belle']; Object.assign(Q, v, { mode: !gfx.ok || gfx.soft ? 'rapide' : /intel|uhd|iris|vega 8|radeon\(tm\) graphics/i.test(gfx.name) ? 'equilibree' : 'belle' }); }
// ---------- heure du monde : une journée dure 24 minutes ----------
const KEYS = [[0, [.34, .4, .74]], [4.5, [.36, .42, .76]], [6.5, [1, .76, .68]], [8.5, [1.04, 1, .94]], [16.5, [1.04, 1, .93]], [19, [1.06, .7, .52]], [21, [.44, .44, .78]], [24, [.34, .4, .74]]];
export const heure = () => Q.jour ? (Date.now() / 60000 + 8) % 24 : 12;
export function ambiance(h = heure()) { let i = 0; while (KEYS[i + 1][0] < h) i++; const [a, A] = KEYS[i], [b, B] = KEYS[i + 1], k = (h - a) / (b - a); return A.map((x, j) => x + (B[j] - x) * k); }
export const nuit = () => { const a = ambiance(); return Math.max(0, Math.min(1, (1 - (a[0] + a[1]) / 2) / .6)); };
