// Flammes en pixels : 8 images de 28 x 40, calculées une fois (petit automate de feu à palette réduite).
let F = null; export const FW = 28, FH = 40, FN = 8;
export function flammes() {
  if (F) return F; F = Object.assign(document.createElement('canvas'), { width: FW * FN, height: FH }); const g = F.getContext('2d'), C = ['#a02c18', '#e0501c', '#f88a24', '#ffc040', '#ffec90', '#fffbe0'];
  for (let f = 0; f < FN; f++) { const a = f / FN * 6.283; for (let y = 0; y < FH; y++) for (let x = 0; x < FW; x++) { const h = 1 - y / (FH - 1), u = (x - (FW - 1) / 2) / (FW / 2), s = Math.sin(h * 7 - a) * .22 * h + Math.sin(h * 13 - a * 2 + 1.3) * .12 * h, l = (.86 - h * .5) * (1 - h ** 3.2) * (h < .12 ? .7 + h * 2.5 : 1), d = Math.abs(u + s) / Math.max(.02, l), dent = .16 * Math.sin(h * 19 - a * 2 + u * 5) + .1 * Math.sin(u * 11 + a), v = 1 - d + dent * h * 1.5 - h * .18; if (v <= .04) continue; g.fillStyle = C[Math.min(5, Math.floor(v * 1.15 * (1.25 - h * .45) * 6))]; g.fillRect(f * FW + x, y, 1, 1); }
    for (let i = 0; i < 4; i++) { const q = (f / FN + i * .25) % 1; g.fillStyle = i % 2 ? '#ffc040' : '#f88a24'; g.fillRect(f * FW + Math.round(FW / 2 + Math.sin(i * 4 + q * 5) * 8), Math.round((1 - q) * FH * .55), 1, 1); } }
  return F;
}
