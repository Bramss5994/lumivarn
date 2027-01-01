// Combat classique au tour par tour : un Écho de chaque côté, chacun joue une action, le plus rapide commence.
import { SPECIES, SKILLS, stats, effectiveness, autoSkills, ITEMS, trainerBonus, paMax } from './data.js';
const step = n => n >= 0 ? 1 + n * .35 : 1 / (1 - n * .35); // effet d'un cran d'attaque, de défense ou de vitesse
export class Battle {
  // sides : [[{owner, name, creatures:[...] }], [...]]   kind : wild | npc | ancient
  constructor({ id, kind, sides, biome = 'prairie', rng = Math.random, title = '', boss = false }) {
    Object.assign(this, { id, kind, biome, rng, title, boss }); this.units = []; this.events = []; this.over = false; this.winner = -1; this.round = 1; this.captured = []; this.luck = 1; this.remedes = boss ? 1 : 0;
    sides.forEach((ctl, team) => ctl.forEach(c => c.creatures.forEach(cr => {
      const st = stats(cr), tb = trainerBonus(c.lvl || 1), m = c.mods || {}, k = kind === 'ancient' && team ? 1.7 : 1; st.hp = Math.round(st.hp * tb * k); st.atk = Math.round(st.atk * tb); const skills = cr.skills?.length ? cr.skills : autoSkills(cr), pa = {}; for (const s of skills) pa[s] = Math.max(0, paMax(s) - (cr.pa?.[s] || 0));
      this.units.push({ id: this.units.length, team, owner: c.owner || null, trainer: c.name || '', cid: cr.id, sp: cr.sp, name: cr.nick || SPECIES[cr.sp].name, lvl: cr.lvl, xp: cr.xp || 0, hp: cr.hp === undefined ? st.hp : Math.min(Math.round(cr.hp * tb * k), st.hp), max: st.hp, atk: st.atk, def: st.def, spd: st.spd, skills, pa, burn: 0, stun: 0, cran: { atk: 0, def: 0, spd: 0 }, gone: false, tl: c.lvl || 0, dm: m.atk || 1, rm: m.def || 1, vu: 0 }); })));
    this.act = [0, 1].map(t => this.units.find(u => u.team === t && u.hp > 0)?.id ?? -1); this.act.forEach(i => { if (i >= 0) this.units[i].vu = 1; }); this.phase = 'choix';
  }
  alive(u) { return !!u && u.hp > 0 && !u.gone; }
  cur(t) { return this.units[this.act[t]]; }
  reste(t) { return this.units.filter(u => u.team === t && this.alive(u)); }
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
  // action du joueur : {a:'move',s,elan} {a:'switch',u} {a:'item',item,u} {a:'lamp',item}. Renvoie faux si elle est impossible.
  play(m) {
    if (this.over) return false; const me = this.cur(0);
    if (this.phase === 'remplace') { const u = this.units[m.u]; if (m.a !== 'switch' || !u || u.team || !this.alive(u)) return false; this.send(0, u); this.phase = 'choix'; return true; }
    if (m.a === 'move') { const none = me.skills.every(s => !(me.pa[s] > 0)); if (!(m.s === 'lutte' ? none : this.usable(me, m.s))) return false; }
    else if (m.a === 'switch') { const u = this.units[m.u]; if (!u || u.team || !this.alive(u) || u.id === me.id) return false; }
    else if (m.a === 'item') { const u = this.units[m.u], it = ITEMS[m.item]; if (!u || u.team || u.gone || !(it?.heal ? u.hp > 0 && u.hp < u.max : it?.revive && u.hp <= 0)) return false; }
    else if (m.a === 'lamp') { if (!ITEMS[m.item]?.lamp || !['wild', 'ancient'].includes(this.kind)) return false; } else return false;
    const foe = this.cur(1), fm = this.ai(1); const other = () => { if (!this.over && this.alive(foe) && this.act[1] === foe.id) this.doAct(1, fm); };
    if (m.a === 'switch') { this.log({ k: 'back', u: me.id }); this.send(0, this.units[m.u]); other(); }
    else if (m.a === 'item') { this.useItem(m.item, this.units[m.u]); other(); }
    else if (m.a === 'lamp') { const t = foe, ok = this.rng() < this.lampChance(m.item, t); this.log({ k: 'lamp', u: me.id, t: t.id, item: m.item, ok, n: ok ? 3 : Math.floor(this.rng() * 3) }); if (ok) { t.gone = true; this.captured.push({ owner: me.owner, unit: t }); this.check(); } else other(); }
    else { if (m.elan) { me.elan = true; this.log({ k: 'elan', u: me.id }); } const pl = { a: 'move', s: m.s }, first = fm.a !== 'move' ? false : this.speed(me) === this.speed(foe) ? this.rng() < .5 : this.speed(me) > this.speed(foe); if (first) { this.doAct(0, pl); other(); } else { this.doAct(1, fm); if (!this.over && this.alive(me) && this.alive(foe)) this.doAct(0, pl); } me.elan = false; }
    this.fin(); return true;
  }
  useItem(item, t) { const it = ITEMS[item], v = it.revive ? Math.round(t.max / 2) : Math.min(it.heal, t.max - t.hp); t.hp += v; this.log({ k: 'item', u: t.id, item, heal: v, hp: t.hp, team: t.team }); }
  send(team, u) { const o = this.cur(team); if (o) { o.cran = { atk: 0, def: 0, spd: 0 }; o.stun = 0; } this.act[team] = u.id; u.vu = 1; this.log({ k: 'send', u: u.id }); }
  doAct(team, m) {
    const u = this.cur(team), t = this.cur(1 - team); if (!this.alive(u)) return; if (m.a === 'item') return this.useItem(m.item, u);
    if (u.stun > 0) { u.stun--; if (this.rng() < .5) { this.log({ k: 'stunned', u: u.id }); return; } }
    const s = SKILLS[m.s] || { id: 'lutte', name: 'Dernier recours', elem: -1, pow: 45, st: 'charge', side: 'enemy' }; if (u.pa[s.id]) u.pa[s.id]--; const e = { k: 'cast', u: u.id, t: s.side === 'ally' ? u.id : t.id, s: s.id }; this.log(e);
    if (s.side !== 'ally' && (!this.alive(t) || (!u.elan && this.rng() > this.acc(s)))) { e.miss = true; return; }
    if (s.pow) { const q = this.estimate(u, t, s); e.crit = this.rng() < (u.elan ? .2 : .07); e.e = q.e; e.dmg = Math.max(1, Math.round(q.v * (.88 + this.rng() * .24) * (e.crit ? 1.5 : 1) * (u.elan ? 1.3 : 1))); this.hurt(t, e.dmg); e.hp = t.hp; if (s.id === 'lutte') { const r = Math.max(1, Math.round(u.max * .12)); this.hurt(u, r); this.log({ k: 'recul', u: u.id, dmg: r, hp: u.hp }); } }
    if (s.fx && (s.side === 'ally' || t.hp > 0)) { const f = s.fx, c = s.side === 'ally' ? u : t; if (f.t === 'heal') { const v = Math.min(c.max - c.hp, Math.round(c.max * f.v / 100)); c.hp += v; this.log({ k: 'soin', u: c.id, heal: v, hp: c.hp }); } else if (f.t === 'burn') { if (!c.burn) { c.burn = 4; this.log({ k: 'etat', u: c.id, t: 'burn' }); } } else if (f.t === 'ap') { if (!c.stun) { c.stun = 3; this.log({ k: 'etat', u: c.id, t: 'stun' }); } } else { const q = f.t === 'mp' ? 'spd' : f.t, d = f.t === 'mp' ? -1 : 1, n = Math.max(-3, Math.min(3, c.cran[q] + d)); this.log({ k: 'cran', u: c.id, q, d: n === c.cran[q] ? 0 : d }); c.cran[q] = n; } }
    for (const x of [t, u]) if (x.hp <= 0 && !x.ko) { x.ko = 1; this.log({ k: 'ko', u: x.id }); } this.check();
  }
  fin() { // fin du tour : brûlures, puis remplacements
    for (const t of [0, 1]) { const u = this.cur(t); if (this.over || !this.alive(u) || !u.burn) continue; u.burn--; const v = Math.max(1, Math.round(u.max / 14)); this.hurt(u, v); this.log({ k: 'burn', u: u.id, dmg: v, hp: u.hp }); if (u.hp <= 0) { u.ko = 1; this.log({ k: 'ko', u: u.id }); } this.check(); }
    if (this.over) return; this.round++; if (!this.alive(this.cur(1))) { const a = this.cur(0), n = this.reste(1); this.send(1, this.alive(a) && this.boss ? n.reduce((x, y) => this.menace(y, a) > this.menace(x, a) ? y : x) : n[0]); } if (!this.alive(this.cur(0))) { this.phase = 'remplace'; this.log({ k: 'choisir' }); }
  }
  menace(u, t) { return Math.max(...u.skills.map(s => this.estimate(u, t, SKILLS[s]).v)) / t.max; }
  ai(team) {
    const u = this.cur(team), t = this.cur(1 - team); if (this.remedes > 0 && team === 1 && u.hp < u.max * .28 && u.hp > 0) { this.remedes--; return { a: 'item', item: u.max > 500 ? 'potion3' : 'potion2' }; }
    const L = u.skills.filter(s => u.pa[s] > 0).map(id => { const s = SKILLS[id]; let v = 0; if (s.pow) { const d = this.estimate(u, t, s).v * this.acc(s); v = Math.min(d, t.hp) / t.max + (d >= t.hp ? .5 : 0); } if (s.fx) { const f = s.fx.t, c = s.side === 'ally' ? u : t; v += f === 'heal' ? (u.hp < u.max * .5 ? .42 : 0) : f === 'burn' ? (c.burn ? 0 : .14) : f === 'ap' ? (c.stun ? 0 : .12) : f === 'mp' ? (this.speed(t) > this.speed(u) && c.cran.spd > -2 ? .12 : 0) : c.cran[f] < 1 && u.hp > u.max * .6 ? .24 : 0; } return { id, v: v * (.8 + this.rng() * .4) }; });
    L.sort((a, b) => b.v - a.v); if (!L.length) return { a: 'move', s: 'lutte' }; const sot = this.kind === 'wild' ? .35 : this.boss ? 0 : .12; return { a: 'move', s: (this.rng() < sot ? L[Math.floor(this.rng() * L.length)] : L[0]).id };
  }
  check() { if (this.over) return; const a = this.reste(0).length, b = this.reste(1).length; if (!a || !b) { this.over = true; this.winner = a ? 0 : 1; this.log({ k: 'end', winner: this.winner }); } }
  view() { const { id, kind, biome, title, round, over, winner, act, phase, boss } = this; return { id, kind, biome, title, round, over, winner, act, phase, boss, luck: this.luck, units: this.units.map(({ id, team, owner, trainer, cid, sp, name, lvl, hp, max, atk, def, spd, skills, pa, burn, stun, cran, gone, tl, dm, rm, vu }) => ({ id, team, owner, trainer, cid, sp, name, lvl, hp, max, atk, def, spd, skills, pa, burn, stun, cran, gone, tl, dm, rm, vu })) }; }
}
