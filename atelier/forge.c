// Atelier de Lumivarn : rendu de volumes (champs de distance) en style dessin animé encré.
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct { float x, y, z; } V;
typedef struct {
  float type, group, k, pat, ps, gloss, emi, inkw; // matière
  float a[3], b[3], r[3], m[9];                    // géométrie (m : repère local, lignes)
  float c1[3], c2[3], bs[4], p[4];                 // couleurs, sphère englobante, paramètres
} P;
static inline V v(float x, float y, float z) { V q = {x, y, z}; return q; }
static inline V add(V a, V b) { return v(a.x + b.x, a.y + b.y, a.z + b.z); }
static inline V sub(V a, V b) { return v(a.x - b.x, a.y - b.y, a.z - b.z); }
static inline V mul(V a, float s) { return v(a.x * s, a.y * s, a.z * s); }
static inline float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline float len(V a) { return sqrtf(dot(a, a)); }
static inline V norm(V a) { float l = len(a); return l > 1e-9f ? mul(a, 1 / l) : a; }
static inline V cross(V a, V b) { return v(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
static inline float cl(float x, float a, float b) { return x < a ? a : x > b ? b : x; }
static inline float ss(float a, float b, float x) { float t = cl((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }
static inline V mixv(V a, V b, float t) { return add(mul(a, 1 - t), mul(b, t)); }
static inline V A3(const float *f) { return v(f[0], f[1], f[2]); }
static inline V loc(const P *p, V q) { V d = sub(q, A3(p->a)); return v(d.x * p->m[0] + d.y * p->m[1] + d.z * p->m[2], d.x * p->m[3] + d.y * p->m[4] + d.z * p->m[5], d.x * p->m[6] + d.y * p->m[7] + d.z * p->m[8]); }
static float hsh(int x, int y, int z) { unsigned h = x * 374761393u + y * 668265263u + z * 2147483647u; h = (h ^ (h >> 13)) * 1274126177u; return ((h ^ (h >> 16)) & 0xffffff) / 16777216.f; }
static float noise(V p) { int x = floorf(p.x), y = floorf(p.y), z = floorf(p.z); float a = p.x - x, b = p.y - y, c = p.z - z; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); c = c * c * (3 - 2 * c);
#define L(t, u, w) ((t) + ((u) - (t)) * (w))
  return L(L(L(hsh(x, y, z), hsh(x + 1, y, z), a), L(hsh(x, y + 1, z), hsh(x + 1, y + 1, z), a), b), L(L(hsh(x, y, z + 1), hsh(x + 1, y, z + 1), a), L(hsh(x, y + 1, z + 1), hsh(x + 1, y + 1, z + 1), a), b), c); }
static float vor(V p, float *e, float *id) { int X = floorf(p.x), Y = floorf(p.y), Z = floorf(p.z); float d1 = 9, d2 = 9; for (int i = -1; i < 2; i++) for (int j = -1; j < 2; j++) for (int k = -1; k < 2; k++) { int x = X + i, y = Y + j, z = Z + k; V c = v(x + .15f + .7f * hsh(x, y, z), y + .15f + .7f * hsh(y, z, x + 7), z + .15f + .7f * hsh(z, x, y + 3)); float d = len(sub(p, c)); if (d < d1) { d2 = d1; d1 = d; *id = hsh(x + 5, y, z); } else if (d < d2) d2 = d; } *e = d2 - d1; return d1; }
static float prim(const P *p, V q) {
  int t = (int)p->type;
  if (t == 0) { // cône arrondi
    V a = A3(p->a), b = A3(p->b), ba = sub(b, a), pa = sub(q, a); float r1 = p->r[0], r2 = p->r[1], l2 = dot(ba, ba); if (l2 < 1e-8f) return len(pa) - r1; float rr = r1 - r2, a2 = l2 - rr * rr, il2 = 1 / l2, y = dot(pa, ba), z = y - l2; V xx = sub(mul(pa, l2), mul(ba, y)); float x2 = dot(xx, xx), y2 = y * y * l2, z2 = z * z * l2, k = (rr > 0 ? 1 : rr < 0 ? -1 : 0) * rr * rr * x2;
    if (a2 <= 0) return fminf(len(pa) - r1, len(sub(q, b)) - r2); if ((z > 0 ? 1 : -1) * a2 * z2 > k) return sqrtf(x2 + z2) * il2 - r2; if ((y > 0 ? 1 : -1) * a2 * y2 < k) return sqrtf(x2 + y2) * il2 - r1; return (sqrtf(x2 * a2 * il2) + y * rr) * il2 - r1; }
  if (t == 7) { // membrane triangulaire
    V a = A3(p->a), b = A3(p->b), c = A3(p->r), ba = sub(b, a), cb = sub(c, b), ac = sub(a, c), pa = sub(q, a), pb = sub(q, b), pc = sub(q, c), n = cross(ba, ac);
    float s = (dot(cross(ba, n), pa) > 0 ? 1 : -1) + (dot(cross(cb, n), pb) > 0 ? 1 : -1) + (dot(cross(ac, n), pc) > 0 ? 1 : -1), d;
    if (s < 2) { V e1 = sub(mul(ba, cl(dot(ba, pa) / dot(ba, ba), 0, 1)), pa), e2 = sub(mul(cb, cl(dot(cb, pb) / dot(cb, cb), 0, 1)), pb), e3 = sub(mul(ac, cl(dot(ac, pc) / dot(ac, ac), 0, 1)), pc); d = fminf(fminf(dot(e1, e1), dot(e2, e2)), dot(e3, e3)); } else d = dot(n, pa) * dot(n, pa) / dot(n, n); return sqrtf(d) - p->p[0]; }
  V l = loc(p, q); const float *r = p->r;
  if (t == 1) { float k0 = sqrtf(l.x * l.x / (r[0] * r[0]) + l.y * l.y / (r[1] * r[1]) + l.z * l.z / (r[2] * r[2])), k1 = sqrtf(l.x * l.x / (r[0] * r[0] * r[0] * r[0]) + l.y * l.y / (r[1] * r[1] * r[1] * r[1]) + l.z * l.z / (r[2] * r[2] * r[2] * r[2])); return k1 > 1e-9f ? k0 * (k0 - 1) / k1 : -fminf(r[0], fminf(r[1], r[2])); }
  if (t == 2) { // feuille, plume, nageoire : x longueur, y largeur, z épaisseur ; p0 courbure, p1 position de la partie large
    float L0 = r[0], u = cl(l.x / L0, 0, 1), s = p->p[1], w = r[1] * (u < s ? sinf(1.5708f * powf(fmaxf(1e-6f, u / s), .7f)) : powf(fmaxf(1e-6f, cosf(1.5708f * (u - s) / (1 - s))), .8f)); float yy = l.y - p->p[0] * u * u, zz = l.z - p->p[2] * u * u; float dx = l.x < 0 ? -l.x : l.x > L0 ? l.x - L0 : 0, dy = fmaxf(fabsf(yy) - w, 0), th = r[2] * (1 - .5f * u) * (1 - .5f * cl(fabsf(yy) / (w + .01f), 0, 1)), dz = fabsf(zz) - th; float o = sqrtf(dx * dx + dy * dy + fmaxf(dz, 0) * fmaxf(dz, 0)); return (o > 0 ? o : dz) * .62f; }
  if (t == 3) { V d = v(fabsf(l.x) - r[0] + p->p[0], fabsf(l.y) - r[1] + p->p[0], fabsf(l.z) - r[2] + p->p[0]); return len(v(fmaxf(d.x, 0), fmaxf(d.y, 0), fmaxf(d.z, 0))) + fminf(fmaxf(d.x, fmaxf(d.y, d.z)), 0) - p->p[0]; }
  if (t == 4) { float h = sqrtf(l.x * l.x + l.y * l.y) - r[0]; return sqrtf(h * h + l.z * l.z) - r[1]; }
  if (t == 5) { // cristal : x axe long, section hexagonale
    float ax = l.x / r[0], h = fmaxf(fabsf(l.y) * .866f + fabsf(l.z) * .5f, fabsf(l.z)), w = r[1] * (ax < 0 ? 1 + ax * 2 : ax < .6f ? .8f + .33f * ax : 1 * (1 - ax) / .4f); return fmaxf((h - w) * .6f, fmaxf(l.x - r[0], -l.x - r[0] * .5f) * .6f); }
  if (t == 6) { float h = sqrtf(l.x * l.x + l.z * l.z) - r[0], d = fabsf(l.y) - r[1]; return fminf(fmaxf(h + p->p[0], d + p->p[0]), 0) + sqrtf(fmaxf(h + p->p[0], 0) * fmaxf(h + p->p[0], 0) + fmaxf(d + p->p[0], 0) * fmaxf(d + p->p[0], 0)) - p->p[0]; } // cylindre
  return 9;
}
typedef struct { float d; int i, i2; float h; int g; } Hit;
static Hit map(const P *p, const int *id, int n, V q) {
  Hit b = {1e9f, -1, -1, 0, -1}, c = b; float cg = -999;
  for (int z = 0; z <= n; z++) {
    if (z == n || p[id[z]].group != cg) { if (c.i >= 0 && c.d < b.d) b = c; if (z == n) break; cg = p[id[z]].group; c.d = 1e9f; c.i = -1; }
    const P *o = &p[id[z]]; float bd = len(sub(q, A3(o->bs))) - o->bs[3]; if (bd > c.d + o->k + .01f || (bd > b.d + .3f && bd > .3f)) { if (c.i < 0 && bd < b.d) { b.d = fminf(b.d, bd + .02f); } continue; }
    float d = prim(o, q); if (c.i < 0) { c.d = d; c.i = c.i2 = id[z]; c.h = 0; c.g = (int)cg; continue; }
    float k = o->k; if (k < 1e-4f) { if (d < c.d) { c.d = d; c.i = c.i2 = id[z]; c.h = 0; } } else { float h = cl(.5f + .5f * (c.d - d) / k, 0, 1); float nd = c.d + (d - c.d) * h - k * h * (1 - h); if (h > .5f) { c.i2 = c.i; c.i = id[z]; c.h = 1 - h; } else if (h > 0) { c.i2 = id[z]; c.h = h; } else if (c.h <= 0) c.i2 = c.i; c.d = nd; }
  }
  return b;
}
static V color(const P *o, V q, V n, V view, float *emi, float *gl) {
  V a = A3(o->c1), b = A3(o->c2); int t = (int)o->pat; float s = o->ps, e = 0, id = 0; *emi = o->emi; *gl = o->gloss;
  switch (t) {
    case 1: { float d = vor(mul(q, s), &e, &id); return mixv(b, a, ss(.30f, .36f, d + (id > .7f ? .2f : 0))); }
    case 2: { float w = sinf((q.x * 1.0f + .35f * q.y) * s + 2.2f * noise(mul(q, s * .35f))); return mixv(a, b, ss(.25f, .45f, w) * ss(-.35f, .1f, n.y + .25f)); }
    case 3: { V l = mul(q, s); float u = l.x + l.z, w = l.y, r = floorf(w), f = w - r, c = u + ((int)r & 1) * .5f; c -= floorf(c); float d = (c - .5f) * (c - .5f) * 2.6f + .1f; return mixv(a, mixv(a, b, .6f), 1 - ss(0, .16f, f - d > 0 ? f - d : .16f)); }
    case 4: { float w = noise(v(q.x * s * .5f + q.y * s * .3f, q.y * s * 1.8f + q.x * s, q.z * s * 1.8f)); return mixv(a, b, ss(.55f, .72f, w) * .55f); }
    case 5: return mixv(b, a, ss(-.42f, -.1f, n.y + .12f * noise(mul(q, 7)) + n.x * -.18f));
    case 6: { vor(mul(q, s), &e, &id); float w = 1 - ss(.03f, .09f, e); *emi = fmaxf(*emi, w * .95f); return mixv(a, b, w); }
    case 7: { float w = (q.y - o->p[2]) / (o->p[3] - o->p[2] + 1e-5f) + .12f * (noise(mul(q, 9)) - .5f); return mixv(a, b, ss(.25f, .75f, w)); }
    case 8: { V l = loc(o, q); float u = cl(l.x / o->r[0], 0, 1), w = fabsf(l.y - o->p[0] * u * u) / (o->r[1] + .001f); float ve = ss(.05f, .10f, w) * (1 - .55f * (1 - ss(.0f, .22f, fabsf(fmodf(u * 6 - w * 1.6f + 9, 1) - .5f) * 2 - .0f))); return mixv(b, a, cl(ve, 0, 1)); } // nervures
    case 9: { V l = loc(o, q); return mixv(a, b, ss(.55f, .85f, l.x / o->r[0])); } // bout coloré
    case 10: { float w = sinf(q.y * s + 1.2f * noise(mul(q, s * .3f))); return mixv(a, b, ss(-.1f, .25f, w)); } // anneaux horizontaux
    case 11: { V l = sub(q, A3(o->a)), ba = sub(A3(o->b), A3(o->a)); float u = dot(l, ba) / (dot(ba, ba) + 1e-6f); return mixv(a, b, ss(o->p[0], o->p[0] + .35f, u)); } // dégradé le long du membre
    case 12: { float w = noise(mul(q, s)) * .65f + noise(mul(q, s * 2.7f)) * .35f; return mixv(a, b, ss(.5f, .6f, w)); } // taches
    case 13: { V l = loc(o, q); float an = atan2f(l.y, l.z) * s; return mixv(a, b, ss(.1f, .5f, sinf(an))); } // côtes
    case 14: { float d = vor(mul(q, s), &e, &id); (void)d; return mixv(mixv(a, b, .75f), mixv(a, b, id * .22f), ss(.04f, .1f, e)); } // plaques
    case 15: { V l = mul(q, s); float r = floorf(l.y * 2), c = (fabsf(n.x) > fabsf(n.z) ? l.z : l.x) + ((int)r & 1) * .5f, f = l.y * 2 - r, g = c - floorf(c); float j = fminf(ss(0, .12f, f), ss(0, .08f, g)); return mul(mixv(b, a, j), .9f + .16f * hsh((int)floorf(c), (int)r, 3)); } // briques
    case 16: { V l = loc(o, q); float u = l.x * s, w = l.z * s, r = floorf(w), f = w - r, c = u + ((int)r & 1) * .5f, g = c - floorf(c), d = (g - .5f) * (g - .5f) * 1.5f; float j = ss(0, .10f, fabsf(f - .96f + d)); return mul(mixv(b, a, j), .88f + .2f * hsh((int)floorf(c), (int)r, 9)); } // tuiles
    case 17: { V l = mul(q, s); float w = (fabsf(n.x) > fabsf(n.z) ? l.z : l.x), f = w - floorf(w); return mul(mixv(b, a, ss(0, .09f, f)), .9f + .15f * noise(v(w, l.y * 6, 1))); } // planches
    case 20: { // oeil : axe x local = regard
      V l = norm(loc(o, q)); float u = l.y / (o->p[1] > 0 ? o->p[1] : 1), rr = sqrtf(l.z * l.z + u * u) / fmaxf(.001f, l.x > 0 ? 1 : .001f), R = o->p[0]; V ink = v(.07f, .04f, .11f), c; *emi = .8f; *gl = 0; float slit = o->p[2] > 0 ? sqrtf(l.z * l.z * o->p[2] * o->p[2] + u * u * .55f) : rr;
      c = b; c = mixv(c, mul(b, .72f), ss(.35f, .8f, l.y)); c = mixv(ink, c, ss(R, R + .07f, rr)); V ir = mixv(mul(a, .5f), mixv(a, v(1, 1, 1), .28f), ss(.5f * R, -.8f * R, l.y)); if (rr < R) c = mixv(ir, ink, ss(R * .84f, R * .96f, rr)); c = mixv(ink, c, ss(R * .48f, R * .56f, slit));
      float h1 = len(v(l.z - o->p[3] * R * .42f, l.y - R * .48f, 0)), h2 = len(v(l.z + o->p[3] * R * .38f, l.y + R * .5f, 0)); if (l.x > 0) { c = mixv(v(1, 1, 1), c, ss(R * .28f, R * .34f, h1)); c = mixv(mixv(a, v(1, 1, 1), .7f), c, ss(R * .13f, R * .19f, h2)); } return c; }
  }
  return a;
}
// Rend vers out (RGBA flottant W*H*4) ; aux : groupe, profondeur, lumière, matière
void render(const P *p, int n, int W, int H, int S, float cx, float cy, float span, float yaw, float pitch, float line, float *out, float *aux) {
  int w = W * S, h = H * S; float *dep = malloc(w * h * 4), *col = malloc(w * h * 12), *nor = malloc(w * h * 12), *lit = malloc(w * h * 4); int *grp = malloc(w * h * 4), *mat = malloc(w * h * 4), *all = malloc(n * 4); for (int i = 0; i < n; i++) all[i] = i;
  float cyw = cosf(yaw), syw = sinf(yaw), cp = cosf(pitch), sp = sinf(pitch); V f = v(-syw * cp, -sp, -cyw * cp), r = v(cyw, 0, -syw), u = cross(r, f); V Ld = norm(add(add(mul(r, -.55f), mul(u, .78f)), mul(f, -.55f))), Lb = norm(add(add(mul(r, .8f), mul(u, .25f)), mul(f, .55f))); float px = span / h;
  const int TS = 24; int *id = malloc(n * 4);
  for (int ty = 0; ty < h; ty += TS) for (int tx = 0; tx < w; tx += TS) {
    float mx = (tx + TS * .5f - w * .5f) * px + cx, my = (h * .5f - ty - TS * .5f) * px + cy, rad = TS * .75f * px; int m = 0; float zmin = 1e9f, zmax = -1e9f;
    for (int i = 0; i < n; i++) { V c = A3(p[i].bs); float a = dot(c, r) - mx, b = dot(c, u) - my, z = dot(c, f); if (a * a + b * b < (p[i].bs[3] + rad + p[i].k) * (p[i].bs[3] + rad + p[i].k)) { id[m++] = i; zmin = fminf(zmin, z - p[i].bs[3] - .05f); zmax = fmaxf(zmax, z + p[i].bs[3] + .05f); } }
    for (int y = ty; y < ty + TS && y < h; y++) for (int x = tx; x < tx + TS && x < w; x++) {
      int o = y * w + x; dep[o] = 1e9f; grp[o] = -1; mat[o] = -1; lit[o] = 0; if (!m) continue; float X = (x + .5f - w * .5f) * px + cx, Y = (h * .5f - y - .5f) * px + cy; V ro = add(mul(r, X), mul(u, Y)); float t = zmin; Hit ht; int ok = 0;
      for (int s = 0; s < 120 && t < zmax; s++) { ht = map(p, id, m, add(ro, mul(f, t))); if (ht.d < .0012f) { ok = ht.i >= 0; break; } t += fmaxf(ht.d * .85f, .0008f); } if (!ok) continue;
      V q = add(ro, mul(f, t)); float e = .0025f; V nn = v(0, 0, 0); static const float K[4][3] = {{1, -1, -1}, {-1, -1, 1}, {-1, 1, -1}, {1, 1, 1}}; for (int j = 0; j < 4; j++) { V kk = v(K[j][0], K[j][1], K[j][2]); nn = add(nn, mul(kk, map(p, id, m, add(q, mul(kk, e))).d)); } nn = norm(nn);
      float em, gl, em2, gl2; V c = color(&p[ht.i], q, nn, f, &em, &gl); if (ht.h > .02f && ht.i2 != ht.i) { V c2 = color(&p[ht.i2], q, nn, f, &em2, &gl2); float bl = ss(.12f, .5f, ht.h) * .5f; c = mixv(c, c2, bl); em = em + (em2 - em) * bl; }
      float ao = 0, sc = 1; for (int j = 1; j < 5; j++) { float hh = .012f + .05f * j; ao += (hh - map(p, all, n, add(q, mul(nn, hh))).d) * sc; sc *= .72f; } ao = cl(1 - 1.9f * ao, 0, 1); float sh = 1; { float tt = .03f; for (int j = 0; j < 22 && tt < 1.4f; j++) { float d = map(p, all, n, add(add(q, mul(nn, .012f)), mul(Ld, tt))).d; if (d < .003f) { sh = 0; break; } sh = fminf(sh, 9 * d / tt); tt += cl(d, .02f, .12f); } }
      float df = dot(nn, Ld) * .5f + .5f; df = df * (.55f + .45f * cl(sh, 0, 1)) * (.62f + .38f * ao); float b1 = ss(.33f, .40f, df), b2 = ss(.66f, .76f, df), fr = powf(1 - fabsf(dot(nn, f)), 3), rim = ss(.28f, .5f, fr * (dot(nn, Lb) * .5f + .6f)); V shc = v(c.x * .50f + .02f, c.y * .42f + .012f, c.z * .60f + .07f), md = mul(c, .93f), hi = v(fminf(1, c.x * 1.06f + .07f), fminf(1, c.y * 1.05f + .06f), fminf(1, c.z * 1.0f + .03f)); V k = mixv(mixv(shc, md, b1), hi, b2); k = mul(k, .80f + .20f * ss(.2f, .8f, ao)); k = add(k, mul(mixv(c, v(.75f, .85f, 1), .6f), rim * .32f));
      if (gl > 0) { V hv = norm(sub(Ld, f)); float s1 = powf(cl(dot(nn, hv), 0, 1), 46); k = add(k, mul(v(1, 1, .96f), ss(.35f, .55f, s1) * gl)); } k = mixv(k, mixv(c, v(1, 1, 1), .08f), em);
      dep[o] = t; grp[o] = ht.g; mat[o] = ht.i; lit[o] = cl(.42f + .42f * b1 + .2f * b2 + rim * .12f, 0, 1.2f) * (.8f + .2f * ao); col[o * 3] = k.x; col[o * 3 + 1] = k.y; col[o * 3 + 2] = k.z; nor[o * 3] = nn.x; nor[o * 3 + 1] = nn.y; nor[o * 3 + 2] = nn.z; } }
  // trait d'encre : silhouette épaisse, traits intérieurs fins
  float *ink = calloc(w * h, 4); int R1 = (int)ceilf(line * S), R2 = (int)ceilf(line * S * .5f);
  for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { int o = y * w + x; float d0 = dep[o], best = 0; for (int j = -R1; j <= R1; j++) for (int i = -R1; i <= R1; i++) { float rr = sqrtf(i * i + j * j); if (rr > R1 || x + i < 0 || y + j < 0 || x + i >= w || y + j >= h) continue; int q = (y + j) * w + x + i; int out0 = grp[o] < 0, out1 = grp[q] < 0; if (out0 && !out1) best = fmaxf(best, cl(line * S + .5f - rr, 0, 1)); else if (!out0 && !out1 && rr <= R2) { float dd = d0 - dep[q]; float iw = p[mat[q]].inkw; if (dd > .075f && iw > 0) best = fmaxf(best, cl(line * S * .5f * iw + .5f - rr, 0, 1)); else if (grp[o] != grp[q] && dd > -.005f && iw > 0) best = fmaxf(best, cl(line * S * .38f * iw + .5f - rr, 0, 1) * .85f); } } ink[o] = best; }
  for (int Y = 0; Y < H; Y++) for (int X = 0; X < W; X++) { float a = 0, cr = 0, cg = 0, cb = 0, L0 = 0, D = 0; int c = 0, M = -1, best = 0; for (int j = 0; j < S; j++) for (int i = 0; i < S; i++) { int o = (Y * S + j) * w + X * S + i; float k = ink[o]; V q; float al; if (grp[o] < 0) { if (k <= 0) continue; int z = -1; for (int rr = 1; rr <= R1 + 1 && z < 0; rr++) for (int e = 0; e < 8 && z < 0; e++) { static const int dx[8] = {1, -1, 0, 0, 1, 1, -1, -1}, dy[8] = {0, 0, 1, -1, 1, -1, 1, -1}; int xx = X * S + i + dx[e] * rr, yy = Y * S + j + dy[e] * rr; if (xx >= 0 && yy >= 0 && xx < w && yy < h && grp[yy * w + xx] >= 0) z = yy * w + xx; } V b = z >= 0 ? v(col[z * 3], col[z * 3 + 1], col[z * 3 + 2]) : v(.1f, .05f, .15f); q = add(mul(b, .17f), v(.06f, .03f, .11f)); al = k; } else { V b = v(col[o * 3], col[o * 3 + 1], col[o * 3 + 2]); q = mixv(b, add(mul(b, .22f), v(.05f, .025f, .09f)), k); al = 1; L0 += lit[o] * (1 - k * .75f); D += dep[o]; c++; if (!best) { M = mat[o]; best = 1; } } a += al; cr += q.x * al; cg += q.y * al; cb += q.z * al; }
    float *t = out + (Y * W + X) * 4; if (a > 0) { t[0] = cl(cr / a, 0, 1); t[1] = cl(cg / a, 0, 1); t[2] = cl(cb / a, 0, 1); t[3] = a / (S * S); } else t[0] = t[1] = t[2] = t[3] = 0; if (aux) { float *z = aux + (Y * W + X) * 4; z[0] = M; z[1] = c ? L0 / c : .12f; z[2] = c ? D / c : 99; z[3] = c / (float)(S * S); } }
  free(dep); free(col); free(nor); free(lit); free(grp); free(mat); free(all); free(id); free(ink);
}
