// Transforme une sculpture (champ de distance) en maillage : sommets posés exactement sur la surface, normales, couleurs, ombre de creux.
#include "forge.c"
#define KG .016f
static float sdf(const P *p, const int *id, int n, V q, int *im) { // union douce entre groupes : plus de coutures
  float tot = 1e9f, cd = 1e9f; int ci = -1, bi = -1; float cg = -999;
  for (int z = 0; z <= n; z++) {
    if (z == n || p[id[z]].group != cg) { if (ci >= 0) { if (bi < 0) { tot = cd; bi = ci; } else { float h = cl(.5f + .5f * (tot - cd) / KG, 0, 1); if (h > .5f) bi = ci; tot = tot + (cd - tot) * h - KG * h * (1 - h); } } if (z == n) break; cg = p[id[z]].group; cd = 1e9f; ci = -1; }
    const P *o = &p[id[z]]; float d = prim(o, q); float k = fmaxf(o->k * 1.25f, .006f); if (ci < 0) { cd = d; ci = id[z]; } else { float h = cl(.5f + .5f * (cd - d) / k, 0, 1); if (h > .5f) ci = id[z]; cd = cd + (d - cd) * h - k * h * (1 - h); }
  }
  if (im) *im = bi; return tot;
}
// out : x y z nx ny nz r g b ao emi gloss ; idx : triangles. Rend le nombre de sommets, nt par pointeur ; négatif si la place manque.
int mailler(const P *p, int n, int N, float *out, int maxv, int *idx, int maxt, int *nt) {
  V lo = v(1e9, 1e9, 1e9), hi = v(-1e9, -1e9, -1e9); for (int i = 0; i < n; i++) { V c = A3(p[i].bs); float r = p[i].bs[3]; lo = v(fminf(lo.x, c.x - r), fminf(lo.y, c.y - r), fminf(lo.z, c.z - r)); hi = v(fmaxf(hi.x, c.x + r), fmaxf(hi.y, c.y + r), fmaxf(hi.z, c.z + r)); }
  lo = sub(lo, v(.03f, .03f, .03f)); hi = add(hi, v(.03f, .03f, .03f)); float ext = fmaxf(hi.x - lo.x, fmaxf(hi.y - lo.y, hi.z - lo.z)), h = ext / N; int B = 6, X = (int)((hi.x - lo.x) / h) / B * B + B + 1, Y = (int)((hi.y - lo.y) / h) / B * B + B + 1, Z = (int)((hi.z - lo.z) / h) / B * B + B + 1; long T = (long)X * Y * Z; float *F = malloc(T * 4); int *vi = malloc(T * 4); for (long i = 0; i < T; i++) F[i] = 1, vi[i] = -1;
  int *id = malloc(n * 4), *all = malloc(n * 4); for (int i = 0; i < n; i++) all[i] = i; 
#define AT(x, y, z) ((long)(z) * X * Y + (y) * X + (x))
  int bx = (X - 1) / B, by = (Y - 1) / B, bz = (Z - 1) / B; for (int k = 0; k < bz; k++) for (int j = 0; j < by; j++) for (int i = 0; i < bx; i++) {
    V c = add(lo, mul(v(i * B + B * .5f, j * B + B * .5f, k * B + B * .5f), h)); float rad = B * h * .9f; int m = 0; for (int q = 0; q < n; q++) if (len(sub(c, A3(p[q].bs))) < p[q].bs[3] + rad + .05f) id[m++] = q; if (!m) continue;
    for (int z = k * B; z <= (k + 1) * B; z++) for (int y = j * B; y <= (j + 1) * B; y++) for (int x = i * B; x <= (i + 1) * B; x++) { float d = sdf(p, id, m, add(lo, mul(v(x, y, z), h)), 0); long a = AT(x, y, z); if (d < F[a] || F[a] == 1) F[a] = d; } }
  int nv = 0, t = 0; for (int z = 0; z < Z - 1; z++) for (int y = 0; y < Y - 1; y++) for (int x = 0; x < X - 1; x++) {
    float c[8]; int s = 0; for (int i = 0; i < 8; i++) { c[i] = F[AT(x + (i & 1), y + (i >> 1 & 1), z + (i >> 2))]; s |= (c[i] < 0) << i; } if (!s || s == 255) continue; V a = v(0, 0, 0); int e = 0; static const int E[12][2] = {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {0, 2}, {1, 3}, {4, 6}, {5, 7}, {0, 4}, {1, 5}, {2, 6}, {3, 7}};
    for (int i = 0; i < 12; i++) { int u = E[i][0], w = E[i][1]; if ((c[u] < 0) == (c[w] < 0)) continue; float f = c[u] / (c[u] - c[w]); V pu = v(u & 1, u >> 1 & 1, u >> 2), pw = v(w & 1, w >> 1 & 1, w >> 2); a = add(a, mixv(pu, pw, f)); e++; } if (nv >= maxv) { nv = -1; goto fin; } a = add(lo, mul(add(v(x, y, z), mul(a, 1.f / e)), h));
    int m = 0; for (int q = 0; q < n; q++) if (len(sub(a, A3(p[q].bs))) < p[q].bs[3] + .24f) id[m++] = q; V g = v(0, 1, 0); int im = 0; static const float K[4][3] = {{1, -1, -1}, {-1, -1, 1}, {-1, 1, -1}, {1, 1, 1}};
    for (int it = 0; it < 4; it++) { float d = sdf(p, id, m, a, &im); V q = v(0, 0, 0); for (int j = 0; j < 4; j++) { V kk = v(K[j][0], K[j][1], K[j][2]); q = add(q, mul(kk, sdf(p, id, m, add(a, mul(kk, .004f)), 0))); } g = norm(q); if (it < 3) a = sub(a, mul(g, cl(d, -h * .5f, h * .5f))); }
    V co = v(0, 0, 0); float em = 0, gl = 0; V t1 = norm(cross(g, fabsf(g.y) < .9f ? v(0, 1, 0) : v(1, 0, 0))), t2 = cross(g, t1); for (int j = 0; j < 5; j++) { V q = j ? add(a, add(mul(t1, (j & 1 ? .3f : -.3f) * h), mul(t2, (j & 2 ? .3f : -.3f) * h))) : a; int i2; sdf(p, id, m, q, &i2); float e1, g1; co = add(co, color(&p[i2], q, g, v(0, 0, -1), &e1, &g1)); em += e1; gl += g1; }
    float ao = 0, sc = 1; for (int j = 1; j < 5; j++) { float hh = .015f + .05f * j; ao += (hh - fminf(hh, sdf(p, id, m, add(a, mul(g, hh)), 0))) * sc; sc *= .7f; }
    float *o = out + nv * 12; o[0] = a.x; o[1] = a.y; o[2] = a.z; o[3] = g.x; o[4] = g.y; o[5] = g.z; o[6] = co.x / 5; o[7] = co.y / 5; o[8] = co.z / 5; o[9] = cl(1 - 2.1f * ao, 0, 1); o[10] = em / 5; o[11] = gl / 5; vi[AT(x, y, z)] = nv++; }
  for (int z = 1; z < Z - 1; z++) for (int y = 1; y < Y - 1; y++) for (int x = 1; x < X - 1; x++) { int a = F[AT(x, y, z)] < 0; for (int ax = 0; ax < 3; ax++) { int b = F[AT(x + (ax == 0), y + (ax == 1), z + (ax == 2))] < 0; if (a == b) continue; int u = (ax + 1) % 3, w = (ax + 2) % 3, du[3] = {0}, dw[3] = {0}; du[u] = 1; dw[w] = 1; int q[4] = {vi[AT(x, y, z)], vi[AT(x - du[0], y - du[1], z - du[2])], vi[AT(x - du[0] - dw[0], y - du[1] - dw[1], z - du[2] - dw[2])], vi[AT(x - dw[0], y - dw[1], z - dw[2])]}; if (q[0] < 0 || q[1] < 0 || q[2] < 0 || q[3] < 0) continue; if (t + 2 > maxt) { nv = -2; goto fin; } int *o = idx + t * 3; if (a) { int s[6] = {q[0], q[1], q[2], q[0], q[2], q[3]}; memcpy(o, s, 24); } else { int s[6] = {q[0], q[2], q[1], q[0], q[3], q[2]}; memcpy(o, s, 24); } t += 2; } }
fin: *nt = t; free(F); free(vi); free(id); free(all); return nv;
}
