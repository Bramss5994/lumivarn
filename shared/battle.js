// Moteur de combat tactique sur grille (tour par tour, points d'action et de mouvement)
import { SPECIES, SKILLS, stats, effectiveness, MP, autoSkills, ITEMS, trainerBonus } from './data.js';
export const GW = 11, GH = 9, AP = 6;
const key = (x, y) => y * GW + x;
export const dist = (a, b) => Math.abs(a.x - b.x) + Math.abs(a.y - b.y);

export class Battle {
  // sides : [[{owner, name, creatures:[...] }], [...]]   kind : wild | npc | pvp | ancient
  constructor({ id, kind, sides, biome = 'prairie', rng = Math.random, title = '', level = 0 }) {
    Object.assign(this, { id, kind, biome, rng, title });
    this.units = []; this.walls = new Set(); this.events = []; this.over = false; this.winner = -1; this.round = 1; this.captured = [];
    const mid = []; for (let y = 0; y < GH; y++) for (let x = 3; x < GW - 3; x++) mid.push([x, y]);
    for (let i = 0; i < 7; i++) { const [x, y] = mid[Math.floor(rng() * mid.length)]; this.walls.add(key(x, y)); if (!this.connected()) this.walls.delete(key(x, y)); }
    sides.forEach((ctl, team) => {
      const list = ctl.flatMap(c => c.creatures.map(cr => [c, cr]));
      list.forEach(([c, cr], i) => {
        const col = i >= 5 ? 0 : 1, n = Math.min(5, list.length), row = Math.round((GH - 1) / 2 + ((i % 5) - (n - 1) / 2) * (n > 4 ? 1.75 : 2));
        const use = level ? { ...cr, lvl: level } : cr, st = stats(use), tb = level ? 1 : trainerBonus(c.lvl || 1), m = c.mods || {}; st.hp = Math.round(st.hp * tb); st.atk = Math.round(st.atk * tb);
        const hp = level || cr.hp === undefined ? st.hp : Math.min(cr.hp, st.hp);
        this.units.push({
          id: this.units.length, team, owner: c.owner || null, trainer: c.name || '', cid: cr.id, sp: cr.sp, name: cr.nick || SPECIES[cr.sp].name,
          lvl: use.lvl, hp, max: st.hp, atk: st.atk, def: st.def, spd: st.spd, x: team ? GW - 1 - col : col, y: Math.max(0, Math.min(GH - 1, row)),
          ap: AP, mp: MP[SPECIES[cr.sp].body], skills: (level ? autoSkills(use) : cr.skills) || autoSkills(use), cd: {}, fx: [], gone: false, tl: c.lvl || 0, boosts: 0, dm: level ? 1 : m.atk || 1, rm: level ? 1 : m.def || 1,
        });
      });
    });
    this.order = this.units.slice().sort((a, b) => b.spd - a.spd || a.id - b.id).map(u => u.id);
    this.turn = -1; this.next();
  }
  connected() {
    const seen = new Set(), q = [[0, 0]]; seen.add(0);
    while (q.length) { const [x, y] = q.pop(); for (const [dx, dy] of D4) { const a = x + dx, b = y + dy, k = key(a, b); if (this.inside(a, b) && !seen.has(k) && !this.walls.has(k)) { seen.add(k); q.push([a, b]); } } }
    return seen.size + this.walls.size === GW * GH;
  }
  inside(x, y) { return Number.isInteger(x) && Number.isInteger(y) && x >= 0 && y >= 0 && x < GW && y < GH; }
  alive(u) { return u.hp > 0 && !u.gone; }
  at(x, y) { return this.units.find(u => this.alive(u) && u.x === x && u.y === y); }
  get cur() { return this.units[this.order[this.turn]]; }
  log(e) { this.events.push(e); }
  drain() { const e = this.events; this.events = []; return e; }
  reach(u = this.cur) {
    const d = new Map([[key(u.x, u.y), { c: 0, from: -1 }]]), q = [[u.x, u.y]];
    while (q.length) {
      const [x, y] = q.shift(), c = d.get(key(x, y)).c; if (c >= u.mp) continue;
      for (const [dx, dy] of D4) { const a = x + dx, b = y + dy, k = key(a, b); if (!this.inside(a, b) || d.has(k) || this.walls.has(k) || this.at(a, b)) continue; d.set(k, { c: c + 1, from: key(x, y) }); q.push([a, b]); }
    }
    return d;
  }
  los(a, b) {
    const n = Math.max(Math.abs(a.x - b.x), Math.abs(a.y - b.y)) * 2;
    for (let i = 1; i < n; i++) { const x = Math.round(a.x + (b.x - a.x) * i / n), y = Math.round(a.y + (b.y - a.y) * i / n); if ((x === a.x && y === a.y) || (x === b.x && y === b.y)) continue; if (this.walls.has(key(x, y))) return false; }
    return true;
  }
  canCast(u, s, x, y) {
    if (!s || !u.skills.includes(s.id) || u.ap < s.cost || (u.cd[s.id] || 0) > 0 || !this.inside(x, y) || this.walls.has(key(x, y))) return false;
    const d = dist(u, { x, y }); if (d < s.min || d > s.max || !this.los(u, { x, y })) return false;
    return this.targets(u, s, x, y).length > 0;
  }
  targets(u, s, x, y) {
    const c = s.aoe ? [[x, y], ...D4.map(([a, b]) => [x + a, y + b])] : [[x, y]];
    return c.map(([a, b]) => this.at(a, b)).filter(t => t && (s.side === 'ally' ? t.team === u.team : t.team !== u.team));
  }
  mod(u, t) { return u.fx.filter(f => f.t === t).reduce((a, f) => a + f.v, 0); }
  estimate(u, t, s) {
    const at = u.atk * (1 + this.mod(u, 'atk') / 100), df = t.def * (1 + this.mod(t, 'def') / 100);
    const sp = SPECIES[u.sp], e = s.elem < 0 ? 1 : effectiveness(s.elem, SPECIES[t.sp].elems), same = sp.elems.includes(s.elem) ? 1.15 : 1;
    return { v: s.pow / 100 * at * (at / (at + df)) * 1.75 * e * same * (u.dm || 1) * (t.rm || 1), e };
  }
  hurt(t, v) { t.hp = Math.max(0, t.hp - v); if (t.hp === 0) this.log({ k: 'ko', u: t.id }); }
  move(x, y) {
    const u = this.cur; if (this.over || !this.inside(x, y)) return false;
    const r = this.reach(u), n = r.get(key(x, y)); if (!n || n.c === 0) return false;
    const path = []; let k = key(x, y); while (k !== -1) { path.unshift([k % GW, Math.floor(k / GW)]); k = r.get(k).from; }
    u.mp -= n.c; u.x = x; u.y = y; this.log({ k: 'move', u: u.id, path }); return true;
  }
  cast(sid, x, y) {
    const u = this.cur, s = Object.hasOwn(SKILLS, sid) ? SKILLS[sid] : null; if (this.over || !this.canCast(u, s, x, y)) return false;
    u.ap -= s.cost; if (s.cd) u.cd[sid] = s.cd + 1;
    const hits = [];
    for (const t of this.targets(u, s, x, y)) {
      const h = { u: t.id };
      if (s.pow) { const { v, e } = this.estimate(u, t, s); h.dmg = Math.max(1, Math.round(v * (0.9 + this.rng() * 0.2))); h.e = e; }
      if (s.fx) {
        if (s.fx.t === 'heal') { const v = Math.min(t.max - t.hp, Math.round(t.max * s.fx.v / 100)); t.hp += v; h.heal = v; }
        else { const v = s.fx.t === 'burn' ? Math.max(1, Math.round(u.atk * s.fx.v / 100 * 1.4)) : s.fx.v; t.fx = t.fx.filter(f => f.t !== s.fx.t); t.fx.push({ t: s.fx.t, v, n: s.fx.n }); h.fx = s.fx.t; }
      }
      h.hp = Math.max(0, t.hp - (h.dmg || 0)); hits.push(h);
    }
    this.log({ k: 'cast', u: u.id, s: sid, x, y, hits });
    for (const h of hits) if (h.dmg) this.hurt(this.units[h.u], h.dmg);
    this.check(); return true;
  }
  boost() { const u = this.cur; if (this.over || u.boosts >= 2 || this.kind === 'pvp') return false; u.boosts++; u.ap++; this.log({ k: 'boost', u: u.id }); return true; }
  potion(item, tid) {
    const u = this.cur, t = this.units[tid], it = Object.hasOwn(ITEMS, item) ? ITEMS[item] : null;
    if (this.over || !it?.heal || !t || !this.alive(t) || t.team !== u.team || t.hp >= t.max || u.ap < 3 || this.kind === 'pvp') return false;
    u.ap -= 3; const v = Math.min(it.heal, t.max - t.hp); t.hp += v; this.log({ k: 'item', u: u.id, item, t: t.id, heal: v, hp: t.hp }); return true;
  }
  lampChance(t, item) { return Math.min(0.97, SPECIES[t.sp].rate * ITEMS[item].lamp * (1.15 - t.hp / t.max) * 0.95 * (this.luck || 1)); }
  lantern(item, tid) {
    const u = this.cur, t = this.units[tid];
    if (this.over || !Object.hasOwn(ITEMS, item) || !ITEMS[item].lamp || !t || !this.alive(t) || t.team === u.team || !['wild', 'ancient'].includes(this.kind) || u.ap < 3) return false;
    u.ap -= 3; const ok = this.rng() < this.lampChance(t, item); this.log({ k: 'lamp', u: u.id, t: t.id, item, ok });
    if (ok) { t.gone = true; this.captured.push({ owner: u.owner, unit: t }); }
    this.check(); return true;
  }
  check() {
    if (this.over) return; const a = this.units.some(u => u.team === 0 && this.alive(u)), b = this.units.some(u => u.team === 1 && this.alive(u));
    if (!a || !b) { this.over = true; this.winner = a ? 0 : 1; this.log({ k: 'end', winner: this.winner }); }
  }
  forfeit(owner) { for (const u of this.units) if (u.owner === owner && this.alive(u)) { u.gone = true; this.log({ k: 'leave', u: u.id }); } this.check(); if (!this.over && !this.alive(this.cur)) this.next(); }
  end() { if (!this.over) this.next(); }
  next() {
    for (let guard = 0; guard < 200 && !this.over; guard++) {
      this.turn++; if (this.turn >= this.order.length) { this.turn = 0; this.round++; if (this.round > 40) { this.over = true; const r = t => this.units.filter(u => u.team === t && this.alive(u)).reduce((a, u) => a + u.hp / u.max, 0); this.winner = r(0) > r(1) ? 0 : 1; this.log({ k: 'end', winner: this.winner }); return; } }
      const u = this.cur; if (!this.alive(u)) continue;
      const burn = this.mod(u, 'burn'); if (burn) { this.log({ k: 'burn', u: u.id, dmg: burn, hp: Math.max(0, u.hp - burn) }); this.hurt(u, burn); this.check(); }
      u.boosts = 0; u.ap = Math.max(2, AP + this.mod(u, 'ap')); u.mp = Math.max(1, MP[SPECIES[u.sp].body] + this.mod(u, 'mp'));
      for (const k in u.cd) if (u.cd[k] > 0) u.cd[k]--;
      u.fx.forEach(f => f.n--); u.fx = u.fx.filter(f => f.n > 0);
      if (this.over) return; if (!this.alive(u)) continue;
      this.log({ k: 'turn', u: u.id }); return;
    }
  }
  // Une action d'IA à la fois ; renvoie false quand elle a fini son tour.
  aiStep() {
    const u = this.cur; if (this.over) return false;
    const best = (from, moveCost) => {
      let b = null; const ox = u.x, oy = u.y; u.x = from.x; u.y = from.y;
      for (const id of u.skills) {
        const s = SKILLS[id]; if (u.ap < s.cost || u.cd[id] > 0) continue;
        for (const t of this.units) {
          if (!this.alive(t) || (s.side === 'ally') !== (t.team === u.team) || !this.canCast(u, s, t.x, t.y)) continue;
          let v = 0;
          for (const h of this.targets(u, s, t.x, t.y)) {
            if (s.pow) { const d = this.estimate(u, h, s).v; v += Math.min(d, h.hp) + (d >= h.hp ? h.max * 0.5 : 0); }
            if (s.fx) { const have = h.fx.some(f => f.t === s.fx.t); if (s.fx.t === 'heal') v += h.hp < h.max * 0.55 ? h.max * 0.3 : 0; else if (!have) v += h.max * (s.side === 'ally' ? 0.09 : 0.06); }
          }
          v = v / s.cost - moveCost * 0.2; if (v > 0.5 && (!b || v > b.v)) b = { v, s: id, x: t.x, y: t.y };
        }
      }
      u.x = ox; u.y = oy; return b;
    };
    const r = this.reach(u); let pick = null, near = null;
    for (const [k, n] of r) {
      const p = { x: k % GW, y: Math.floor(k / GW) }, b = best(p, n.c); if (b && (!pick || b.v > pick.b.v)) pick = { p, b };
      const d = Math.min(...this.units.filter(t => this.alive(t) && t.team !== u.team).map(t => dist(p, t))); if (!near || d < near.d) near = { p, d };
    }
    if (pick) { if (pick.p.x !== u.x || pick.p.y !== u.y) return this.move(pick.p.x, pick.p.y); return this.cast(pick.b.s, pick.b.x, pick.b.y); }
    if (near && near.d > 1 && near.d < Math.min(...this.units.filter(t => this.alive(t) && t.team !== u.team).map(t => dist(u, t)))) return this.move(near.p.x, near.p.y);
    return false;
  }
  view() {
    return { id: this.id, kind: this.kind, biome: this.biome, title: this.title, round: this.round, over: this.over, winner: this.winner, order: this.order, turn: this.turn, walls: [...this.walls], luck: this.luck || 1,
      units: this.units.map(({ id, team, owner, trainer, sp, name, lvl, hp, max, x, y, ap, mp, skills, cd, fx, gone, atk, def, spd, tl, boosts, dm, rm }) => ({ id, team, owner, trainer, sp, name, lvl, hp, max, x, y, ap, mp, skills, cd, fx, gone, atk, def, spd, tl, boosts, dm, rm })) };
  }
}
const D4 = [[1, 0], [-1, 0], [0, 1], [0, -1]];
