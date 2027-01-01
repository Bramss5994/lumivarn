// Mises à jour à distance : compare le manifeste publié sur GitHub, télécharge seulement les fichiers changés, vérifie chaque empreinte, puis bascule.
import fs from 'fs'; import path from 'path'; import crypto from 'crypto';
const SRC = process.env.LUMI_MAJ || 'https://raw.githubusercontent.com/Bramss5994/lumivarn/main', sha = b => crypto.createHash('sha256').update(b).digest('hex'), OK = /^(?:[a-z0-9_]+\/){0,3}[A-Za-z0-9_]+\.(?:js|css|html|json|webp|png)$/, VER = /^\d{1,4}\.\d{1,4}\.\d{1,4}$/;
const newer = (a, b) => { const x = a.split('.').map(Number), y = b.split('.').map(Number); for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] > y[i]; return false; };
async function get(u, max = 8e6) { const r = await fetch(u, { signal: AbortSignal.timeout(30000), cache: 'no-store' }); if (!r.ok) throw new Error(`${r.status} ${u}`); const b = Buffer.from(await r.arrayBuffer()); if (b.length > max) throw new Error('fichier trop gros'); return b; }
const write = (f, s) => { fs.writeFileSync(f + '.tmp', s); fs.renameSync(f + '.tmp', f); };
export function updater(root, inst) {
  let man = null; try { man = JSON.parse(fs.readFileSync(path.join(root, 'manifeste.json'), 'utf8')); } catch { } const st = { version: man?.version || 'atelier', state: 'rien', pct: 0, next: '' }; if (!inst || !man) return { st, check() {} }; const dir = path.join(inst, 'jeu');
  const read = f => { try { return fs.readFileSync(path.join(inst, f), 'utf8').trim(); } catch { return ''; } };
  try { const keep = new Set([man.version, read('actuel.txt'), read('precedent.txt')]); for (const d of fs.readdirSync(dir)) if (!keep.has(d)) fs.rmSync(path.join(dir, d), { recursive: true, force: true }); } catch { }
  let retry = false; async function check() {
    if (st.state === 'telecharge' || st.state === 'pret') return;
    try {
      const raw = await get(SRC + '/manifeste.json'), m = JSON.parse(raw); if (!VER.test(m.version) || !newer(m.version, man.version) || read('rejet.txt') === m.version) return; const L = Object.entries(m.files); if (L.length > 3000 || !m.files['server.js'] || !L.every(([f, h]) => OK.test(f) && /^[0-9a-f]{64}$/.test(h))) throw new Error('manifeste refusé');
      st.state = 'telecharge'; st.next = m.version; st.pct = 0; const tmp = path.join(dir, m.version + '-partiel'); fs.rmSync(tmp, { recursive: true, force: true }); let done = 0; const Q = [...L], one = async () => { for (let e; (e = Q.shift());) { const [f, h] = e, to = path.join(tmp, f); let b = null; try { const o = fs.readFileSync(path.join(root, f)); if (sha(o) === h) b = o; } catch { } b ||= await get(`${SRC}/${f}`); if (sha(b) !== h) throw new Error('empreinte incorrecte : ' + f); fs.mkdirSync(path.dirname(to), { recursive: true }); fs.writeFileSync(to, b); st.pct = Math.round(++done / L.length * 100); } };
      await Promise.all(Array.from({ length: 8 }, one)); fs.writeFileSync(path.join(tmp, 'manifeste.json'), raw); const fin = path.join(dir, m.version); fs.rmSync(fin, { recursive: true, force: true }); fs.renameSync(tmp, fin); write(path.join(inst, 'precedent.txt'), man.version); write(path.join(inst, 'actuel.txt'), m.version); st.state = 'pret';
    } catch (e) { st.state = 'rien'; console.log('Mise à jour reportée :', e.message); if (!retry) { retry = true; setTimeout(check, 60000).unref(); } }
  }
  return { st, check };
}
