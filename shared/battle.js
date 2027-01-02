// Combat classique au tour par tour, à un contre un ou à deux contre deux. Places : 0 et 2 au joueur, 1 et 3 en face. Chacun donne un ordre, puis le plus rapide commence.
import { SPECIES, SKILLS, stats, effectiveness, autoSkills, ITEMS, trainerBonus, paMax } from './data.js';
const step = n => n >= 0 ? 1 + n * .35 : 1 / (1 - n * .35); // effet d'un cran d'attaque, de défense ou de vitesse
export class Battle {
  // sides : [[{owner, name, creatures:[...] }], [...]]   kind : wild | npc | ancient
  constructor({ id, kind, sides, biome = 'prairie', rng = Math.random, title = '', boss = false, double = false, choix = false }) {
    Object.assign(this, { id, kind, biome, rng, title, boss }); this.units = []; this.events = []; this.over = false; this.winner = -1; this.round = 1; this.captured = []; this.luck = 1; this.remedes = boss ? 1 : 0;
    sides.forEach((ctl, team) => ctl.forEach(c => c.creatures.forEach(cr => {
      const st = stats(cr), tb = trainerBonus(c.lvl || 1), m = c.mods || {}, k = kind === 'ancient' && team ? 1.7 : 1; st.hp = Math.round(st.hp * tb * k); st.atk = Math.round(st.atk * tb); const skills = cr.skills?.length ? cr.skills : autoSkills(cr), pa = {}; for (const s of skills) pa[s] = Math.max(0, paMax(s) - (cr.pa?.[s] || 0));
      this.units.push({ id: this.units.length, team, owner: c.owner || null, trainer: c.name || '', cid: cr.id, sp: cr.sp, name: cr.nick || SPECIES[cr.sp].name, lvl: cr.lvl, xp: cr.xp || 0, hp: cr.hp === undefined ? st.hp : Math.min(Math.round(cr.hp * tb * k), st.hp), max: st.hp, atk: st.atk, def: st.def, spd: st.spd, skills, pa, burn: 0, stun: 0, cran: { atk: 0, def: 0, spd: 0 }, gone: false, tl: c.lvl || 0, dm: m.atk || 1, rm: m.def || 1, vu: 0 }); })));
    this.double = !!double && this.reste(0).length > 1 && this.reste(1).length > 1; this.ordres = []; this.act = []; for (const p of this.double ? [0, 1, 2, 3] : [0, 1]) { const u = this.banc(p % 2)[0]; this.act[p] = u ? u.id : -1; if (u) u.vu = 1; }
    this.phase = 'choix'; this.slot = 0; this.lance = []; if (choix && this.reste(0).length > (this.double ? 2 : 1)) { this.phase = 'remplace'; this.lance = this.places(0); for (const p of this.lance) { const u = this.units[this.act[p]]; if (u) u.vu = 0; this.act[p] = -1; } this.slot = this.lance[0]; }
  }
  alive(u) { return !!u && u.hp > 0 && !u.gone; }
  cur(t) { const a = this.units[this.act[t]], b = this.units[this.act[t + 2]]; return this.double && !this.alive(a) && this.alive(b) ? b : a; }
  places(team) { return (this.double ? [0, 1, 2, 3] : [0, 1]).filter(p => p % 2 === team); }
  debout(team) { return this.places(team).filter(p => this.alive(this.units[this.act[p]])); }
  banc(team) { return this.reste(team).filter(u => !this.act.includes(u.id)); }
  reste(t) { return (this.units || []).filter(u => u.team === t && this.alive(u)); }
  log(e) { this.events.push(e); }
  drain() { const e = this.events; this.events = []; return e; }
  estimate(u, t, s) {
    const at = u.atk * step(u.cran.atk), df = t.def * step(t.cran.def), e = s.elem < 0 ? 1 : effectiveness(s.elem, SPECIES[t.sp].elems), same = SPECIES[u.sp].elems.includes(s.elem) ? 1.2 : 1;
    return { v: s.pow * (s.aoe ? 1.18 : 1) / 100 * at * (at / (at + df)) * 1.55 * e * same * (u.dm || 1) * (t.rm || 1), e };
  }
  speed(u) { return u.spd * step(u.cran.spd) * (u.burn ? .9 : 1); }
  usable(u, s) { return u.skills.includes(s) && u.pa[s] > 0; }
  acc(s) { return s.pow >= 100 ? .85 : s.pow >= 85 ? .9 : .97; }
  lampChance(item, t = this.cur(1)) { return Math.min(.97, SPECIES[t.sp].rate * ITEMS[item].lamp * (1.12 - t.hp / t.max) * (t.burn || t.stun ? 1.25 : 1) * .95 * (this.luck || 1)); }
  hurt(t, v) { t.hp = Math.max(0, t.hp - v); }
  // ordre du joueur pour la place this.slot : {a:'move',s,elan,t} {a:'switch',u} {a:'item',item,u} {a:'lamp',item,t}. Renvoie faux s'il est impossible. Le tour se joue quand tous ont reçu leur ordre.
  play(m) {
    if (this.over) return false; if (this.phase === 'remplace') return this.remplace(m); const pl = this.slot, me = this.units[this.act[pl]], pris = k => this.ordres.some(o => o.m.a === k && o.m.u === m.u);
    if (m.a === 'annule') { const o = this.ordres.pop(); if (!o) return false; this.slot = o.p; return true; }
    if (m.a === 'move') { const none = me.skills.every(s => !(me.pa[s] > 0)); if (!(m.s === 'lutte' ? none : this.usable(me, m.s))) return false; }
    else if (m.a === 'switch') { const u = this.units[m.u]; if (!u || u.team || !this.alive(u) || this.act.includes(u.id) || pris('switch')) return false; }
    else if (m.a === 'item') { const u = this.units[m.u], it = ITEMS[m.item]; if (!u || u.team || u.gone || !(it?.heal ? u.hp > 0 && u.hp < u.max : it?.revive && u.hp <= 0) || pris('item')) return false; }
    else if (m.a === 'lamp') { if (!ITEMS[m.item]?.lamp || !['wild', 'ancient'].includes(this.kind) || this.ordres.some(o => o.m.a === 'lamp')) return false; } else return false;
    this.ordres.push({ p: pl, u: me.id, m }); const suite = this.debout(0).find(p => p > pl && !this.ordres.some(o => o.p === p)); if (suite !== undefined) { this.slot = suite; return true; } this.resout(); return true;
  }
  remplace(m) { // choix du remplaçant, ou du premier Écho envoyé
    const u = this.units[m.u]; if (m.a !== 'switch' || !u || u.team || !this.alive(u) || this.act.includes(u.id)) return false; this.send(this.slot, u); const L = this.lance.filter(p => p !== this.slot); this.lance = []; const vides = (L.length ? L : this.places(0).filter(p => !this.alive(this.units[this.act[p]]))).filter(() => this.banc(0).length);
    if (vides.length) { this.lance = L; this.slot = vides[0]; return true; } this.tour(); return true;
  }
  tour() { this.phase = 'choix'; this.ordres = []; this.slot = this.debout(0)[0] ?? 0; }
  resout() {
    const A = this.ordres.slice(); this.ordres = []; for (const p of this.debout(1)) A.push({ p, u: this.act[p], m: this.ai(p) }); for (const a of A) a.v = (a.m.a === 'switch' ? 3e6 : a.m.a === 'move' ? 0 : a.p % 2 ? 1e6 : 2e6) + this.speed(this.units[a.u]) + this.rng() * .01;
    for (const a of A) if (a.m.elan) { this.units[a.u].elan = true; this.log({ k: 'elan', u: a.u }); } A.sort((x, y) => y.v - x.v);
    for (const { p, u, m } of A) { if (this.over) break; const me = this.units[u]; if (!this.alive(me) || this.act[p] !== u) continue;
      if (m.a === 'switch') { const n = this.units[m.u]; if (!this.alive(n) || this.act.includes(n.id)) continue; this.log({ k: 'back', u }); this.send(p, n); }
      else if (m.a === 'item') { const c = m.u === undefined ? me : this.units[m.u]; if (!(ITEMS[m.item].revive ? c.hp <= 0 : c.hp > 0)) continue; this.useItem(m.item, c); }
      else if (m.a === 'lamp') { const t = this.vise(p, m.t); if (!t) continue; const ok = this.rng() < this.lampChance(m.item, t); this.log({ k: 'lamp', u, t: t.id, item: m.item, ok, n: ok ? 3 : Math.floor(this.rng() * 3) }); if (ok) { t.gone = true; this.captured.push({ owner: me.owner, unit: t }); this.check(); } }
      else this.doAct(p, m); me.elan = false; }
    this.fin();
  }
  vise(p, id) { const L = this.debout(1 - p % 2).map(q => this.units[this.act[q]]); return L.find(u => u.id === id) || L[0]; }
  useItem(item, t) { const it = ITEMS[item], v = it.revive ? Math.round(t.max / 2) : Math.min(it.heal, t.max - t.hp); t.hp += v; this.log({ k: 'item', u: t.id, item, heal: v, hp: t.hp, team: t.team }); }
  send(place, u) { const o = this.units[this.act[place]]; if (o) { o.cran = { atk: 0, def: 0, spd: 0 }; o.stun = 0; } this.act[place] = u.id; u.vu = 1; this.log({ k: 'send', u: u.id, p: place }); }
  doAct(place, m) {
    const u = this.units[this.act[place]], t = this.vise(place, m.t); if (!this.alive(u) || !t) return;
    if (u.stun > 0) { u.stun--; if (this.rng() < .5) { this.log({ k: 'stunned', u: u.id }); return; } }
    const s = SKILLS[m.s] || { id: 'lutte', name: 'Dernier recours', elem: -1, pow: 45, st: 'charge', side: 'enemy' }; if (u.pa[s.id]) u.pa[s.id]--; const e = { k: 'cast', u: u.id, t: s.side === 'ally' ? u.id : t.id, s: s.id }; this.log(e);
    if (s.side !== 'ally' && (!this.alive(t) || (!u.elan && this.rng() > this.acc(s)))) { e.miss = true; return; }
    const autre = this.double && s.aoe && s.side !== 'ally' ? this.debout(1 - place % 2).map(q => this.units[this.act[q]]).filter(x => x !== t) : [], zone = autre.length ? .78 : 1;
    if (s.pow) { const q = this.estimate(u, t, s); q.v *= zone; e.crit = this.rng() < (u.elan ? .2 : .07); e.e = q.e; e.dmg = Math.max(1, Math.round(q.v * (.88 + this.rng() * .24) * (e.crit ? 1.5 : 1) * (u.elan ? 1.3 : 1))); this.hurt(t, e.dmg); e.hp = t.hp; e.autres = autre.map(x => { const r = this.estimate(u, x, s), dmg = Math.max(1, Math.round(r.v * zone * (.88 + this.rng() * .24) * (u.elan ? 1.3 : 1))); this.hurt(x, dmg); return { t: x.id, dmg, hp: x.hp, e: r.e }; }); if (s.id === 'lutte') { const r = Math.max(1, Math.round(u.max * .12)); this.hurt(u, r); this.log({ k: 'recul', u: u.id, dmg: r, hp: u.hp }); } }
    if (s.fx && (s.side === 'ally' || t.hp > 0)) { const f = s.fx, c = s.side === 'ally' ? u : t; if (f.t === 'heal') { const v = Math.min(c.max - c.hp, Math.round(c.max * f.v / 100)); c.hp += v; this.log({ k: 'soin', u: c.id, heal: v, hp: c.hp }); } else if (f.t === 'burn') { if (!c.burn) { c.burn = 4; this.log({ k: 'etat', u: c.id, t: 'burn' }); } } else if (f.t === 'ap') { if (!c.stun) { c.stun = 3; this.log({ k: 'etat', u: c.id, t: 'stun' }); } } else { const q = f.t === 'mp' ? 'spd' : f.t, d = f.t === 'mp' ? -1 : 1, n = Math.max(-3, Math.min(3, c.cran[q] + d)); this.log({ k: 'cran', u: c.id, q, d: n === c.cran[q] ? 0 : d }); c.cran[q] = n; } }
    for (const x of [t, ...autre, u]) if (x.hp <= 0 && !x.ko) { x.ko = 1; this.log({ k: 'ko', u: x.id }); } this.check();
  }
  fin() { // fin du tour : brûlures, puis remplacements
    for (const p of this.act.keys()) { const u = this.units[this.act[p]]; if (this.over || !this.alive(u) || !u.burn) continue; u.burn--; const v = Math.max(1, Math.round(u.max / 14)); this.hurt(u, v); this.log({ k: 'burn', u: u.id, dmg: v, hp: u.hp }); if (u.hp <= 0) { u.ko = 1; this.log({ k: 'ko', u: u.id }); } this.check(); }
    if (this.over) return; this.round++; for (const p of this.places(1)) if (!this.alive(this.units[this.act[p]])) { const a = this.cur(0), n = this.banc(1); if (n.length) this.send(p, this.alive(a) && this.boss ? n.reduce((x, y) => this.menace(y, a) > this.menace(x, a) ? y : x) : n[0]); }
    const vide = this.places(0).find(p => !this.alive(this.units[this.act[p]])); if (vide !== undefined && this.banc(0).length) { this.phase = 'remplace'; this.slot = vide; this.log({ k: 'choisir' }); } else this.tour();
  }
  menace(u, t) { return Math.max(...u.skills.map(s => this.estimate(u, t, SKILLS[s]).v)) / t.max; }
  ai(place) { // choisit la meilleure technique, et la meilleure cible
    const u = this.units[this.act[place]], team = place % 2, C = this.debout(1 - team).map(q => this.units[this.act[q]]); if (this.remedes > 0 && team === 1 && u.hp < u.max * .28 && u.hp > 0) { this.remedes--; return { a: 'item', item: u.max > 500 ? 'potion3' : 'potion2' }; }
    const L = u.skills.filter(s => u.pa[s] > 0).flatMap(id => C.map(t => { const s = SKILLS[id]; let v = 0; if (s.pow) { const d = this.estimate(u, t, s).v * this.acc(s); v = Math.min(d, t.hp) / t.max + (d >= t.hp ? .5 : 0); if (s.aoe && C.length > 1) v *= 1.5; } if (s.fx) { const f = s.fx.t, c = s.side === 'ally' ? u : t; v += f === 'heal' ? (u.hp < u.max * .5 ? .42 : 0) : f === 'burn' ? (c.burn ? 0 : .14) : f === 'ap' ? (c.stun ? 0 : .12) : f === 'mp' ? (this.speed(t) > this.speed(u) && c.cran.spd > -2 ? .12 : 0) : c.cran[f] < 1 && u.hp > u.max * .6 ? .24 : 0; } return { id, t: t.id, v: v * (.8 + this.rng() * .4) }; }));
    L.sort((a, b) => b.v - a.v); if (!L.length) return { a: 'move', s: 'lutte', t: C[0]?.id }; const sot = this.kind === 'wild' ? .35 : this.boss ? 0 : .12, q = this.rng() < sot ? L[Math.floor(this.rng() * L.length)] : L[0]; return { a: 'move', s: q.id, t: q.t };
  }
  check() { if (this.over) return; const a = this.reste(0).length, b = this.reste(1).length; if (!a || !b) { this.over = true; this.winner = a ? 0 : 1; this.log({ k: 'end', winner: this.winner }); } }
  view() { const { id, kind, biome, title, round, over, winner, act, phase, boss, double, slot, lance } = this; return { double, slot, lance, ordres: this.ordres.map(o => ({ p: o.p, a: o.m.a, u: o.m.u })), id, kind, biome, title, round, over, winner, act, phase, boss, luck: this.luck, units: this.units.map(({ id, team, owner, trainer, cid, sp, name, lvl, hp, max, atk, def, spd, skills, pa, burn, stun, cran, gone, tl, dm, rm, vu }) => ({ id, team, owner, trainer, cid, sp, name, lvl, hp, max, atk, def, spd, skills, pa, burn, stun, cran, gone, tl, dm, rm, vu })) }; }
}
