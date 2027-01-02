// Lecture des volumes de l'atelier : sommets, normales, couleurs, lueurs.
import * as G from './trois.js';
const lit = async b64 => { const b = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()); };
const LIN = new Float32Array(256).map((_, i) => { const v = i / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
export async function decode(j) {
  const r = await lit(j.d), n = j.v, D = new DataView(r.buffer), pos = new Float32Array(n * 3), nor = new Int8Array(n * 3), col = new Float32Array(n * 3), emi = new Uint8Array(n); let o = 0;
  for (let a = 0; a < 3; a++) { let s = 0; for (let i = 0; i < n; i++, o += 2) { s = (s + D.getInt16(o, true)) & 65535; pos[i * 3 + a] = j.lo[a] + s / 65535 * j.e; } }
  for (let a = 0; a < 3; a++) for (let i = 0; i < n; i++, o++) nor[i * 3 + a] = D.getInt8(o);
  const ao = o + n * 3; for (let a = 0; a < 3; a++) for (let i = 0; i < n; i++) col[i * 3 + a] = LIN[r[o + a * n + i]] * ([.5, .44, .52][a] + [.5, .56, .48][a] * r[ao + i] / 255); o += n * 4; emi.set(r.subarray(o, o + n)); o += n * 2;
  const k = j.t * 3, ix = new Uint32Array(k); let s = 0; for (let i = 0; i < k; i++) { s = (s + (r[o + i] | r[o + k + i] << 8 | r[o + 2 * k + i] << 16 | r[o + 3 * k + i] << 24)) | 0; ix[i] = s; }
  const g = new G.BufferGeometry(); g.setAttribute('position', new G.BufferAttribute(pos, 3)); g.setAttribute('normal', new G.BufferAttribute(nor, 3, true)); g.setAttribute('color', new G.BufferAttribute(col, 3)); g.setAttribute('emi', new G.BufferAttribute(emi, 1, true)); g.setIndex(new G.BufferAttribute(ix, 1)); g.hi = j.hi; g.lo = j.lo; return g;
}
