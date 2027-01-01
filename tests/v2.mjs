const { join, set, wait, talk, auto, ok } = X; const a = await join('Testeur'); await wait(600); const all = [0,1,2,3,4,5,6,7,8,9,10];
await set({ name: 'Testeur', add: [[110, 90], [131, 90], [45, 60], [204, 99], [194, 80]], lvl: 120, set: { seals: all, visited: all, st: { c: 2, i: 1, on: 1, n: 0, got: [] } } });
const R = process.argv[3]?.split(',').map(Number) || [1, 3, 6, 9, 12, 15, 17];
for (const r of R) { const q = await a.evaluate(r => { const w = __lumi.world, c = w.spots[r]?.[6] || (() => { const e = w.chests.find(c => c.r === r) || w.dungeons?.[r - 16]; return [e.x, e.y + 1]; })(); return [c[0], c[1]]; }, r); await set({ name: 'Testeur', set: { x: q[0], y: q[1] } }); await wait(1500); await a.screenshot({ path: `/tmp/z${r}.png` }); }
for (const k of ['equipe', 'carnet', 'types', 'carte', 'amis', 'quetes']) { await a.evaluate(k => __lumi.open(k), k); await wait(350); await a.screenshot({ path: `/tmp/m_${k}.png` }); }
