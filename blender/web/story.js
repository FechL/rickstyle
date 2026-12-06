// Story plan for "Trik Hitungan yang Membobol Lotere Satu Negara Bagian" (test video, Indonesian, 30 fps).
// Timed to voice_tight.wav (66.26 s); phrase times (s) come from work/phrases.json. TOTAL ends ~0.3 s after the last word.
import { M, clamp, lerp, lerp3, ramp, camFromKeys, idle, blinkAt, q } from './motion.js';
export const FPS = 30, TOTAL = 1975, XF = 8;
const SETX = { diner: 120, shop: 180, hall: 240, studio: 300 };
// ---------- shots: id, frames, set ----------
const S = (id, a, b, set) => ({ id, a, b, set });
export const SHOTS = [
  S('hook', 0, 84, 'shop'), S('again1', 85, 125, 'shop'), S('again2', 126, 170, 'shop'), S('lets', 171, 223, 'shop'),
  S('year', 224, 309, 'studio'), S('pick', 310, 399, 'studio'), S('odds', 400, 492, 'diner'), S('prize', 493, 560, 'shop'),
  S('napkin', 561, 625, 'diner'), S('buyall', 626, 696, 'diner'), S('laugh', 697, 760, 'diner'), S('moon', 761, 830, 'diner'),
  S('team', 831, 898, 'hall'), S('rooms', 899, 985, 'hall'), S('machine', 986, 1085, 'shop'), S('sweat', 1086, 1127, 'shop'),
  S('wait', 1128, 1187, 'shop'), S('norule', 1188, 1261, 'shop'), S('dayA', 1262, 1330, 'hall'), S('dayB', 1331, 1393, 'hall'),
  S('draw', 1394, 1460, 'studio'), S('win', 1461, 1525, 'studio'), S('fairA', 1526, 1590, 'hall'), S('fairB', 1591, 1655, 'hall'),
  S('luck', 1656, 1725, 'diner'), S('weekend', 1726, 1790, 'hall'), S('rewrite', 1791, 1880, 'shop'), S('warm', 1881, 1974, 'shop'),
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const byId = (id) => SHOTS.find((s) => s.id === id);

// ---------- cameras: generated per shot from a focus point + distance/angle plan (set coordinates; the set X is added) ----------
// Pattern (rulebook F28): a fast eased move (~0.4 s) into each composition, then a slow drift with +-roll. Alternates far -> near so no two shots look alike.
// cfg: foc = [x,y,z] (default: centre of the shot's actors), d = [far, near, drift] metres, ang = [a0, a1, a2] degrees around the focus (0 = straight on), h = camera height, fov.
const HALF = { diner: [5.0, 4.0, 3.3], shop: [5.5, 4.5, 3.6], hall: [7.5, 5.0, 4.2], studio: [6.5, 4.5, 5.2] };   // half width, half depth, ceiling (camera stays inside: rulebook 51)
const CFG = {
  hook: { d: [7, 3.4, 3.0], ang: [50, 8, -8], h: 1.7, fov: 40 }, again1: { d: [6.5, 3.8, 3.4], ang: [-45, -10, 6], h: 1.6, fov: 40 },
  again2: { d: [8, 4.5, 4.0], ang: [30, 5, -10], h: 2.6, fov: 42 }, lets: { foc: [0.1, 1.5, -3.0], d: [5, 3.4, 3.0], ang: [-20, 0, 6], h: 1.6, fov: 38 },
  year: { foc: [-0.8, 1.9, -2.2], d: [11, 8, 6.5], ang: [-30, 10, 18], h: 1.5, fov: 48 }, pick: { foc: [3.0, 1.6, -1.6], d: [8, 4.8, 4.2], ang: [40, 14, -8], h: 1.7, fov: 42 },
  odds: { foc: [4.4, 1.5, -0.2], d: [6.5, 4.2, 5.0], ang: [-40, -12, 10], h: 1.6, fov: 40 }, prize: { foc: [-3.2, 1.7, -2.0], d: [9, 5.5, 5.0], ang: [25, 6, -8], h: 1.8, fov: 42 },
  napkin: { foc: [1.5, 0.95, 0.0], d: [3.2, 2.0, 1.8], ang: [-30, 8, 18], h: 1.5, fov: 38 }, buyall: { foc: [1.8, 1.3, -0.4], d: [6.5, 3.6, 3.2], ang: [40, 5, -10], h: 1.5, fov: 40 },
  laugh: { foc: [1.9, 1.3, -0.4], d: [6.5, 3.8, 3.2], ang: [-40, -8, 12], h: 1.5, fov: 40 }, moon: { foc: [1.7, 1.4, -0.4], d: [4.0, 4.6, 5.4], ang: [30, -20, -45], h: 1.4, fov: 40 },
  team: { foc: [-1.5, 1.3, 0.5], d: [10, 6.5, 5.5], ang: [-35, -5, 10], h: 1.6, fov: 44 }, rooms: { foc: [0, 0.8, -1.8], d: [13, 9, 6.5], ang: [0, 12, 30], h: 3.2, fov: 54 },
  machine: { foc: [-1.6, 1.45, -2.6], d: [2.4, 1.9, 4.0], ang: [-20, 10, -10], h: 1.6, fov: 38 }, sweat: { foc: [0.3, 1.55, -3.4], d: [7, 3.2, 2.8], ang: [25, 0, -6], h: 1.6, fov: 38 },
  wait: { foc: [1.2, 1.4, -2.2], d: [7.5, 4.4, 4.0], ang: [-30, 10, 18], h: 1.6, fov: 42 }, norule: { foc: [5.6, 1.7, 0.9], d: [9, 5.5, 4.5], ang: [-65, -55, -45], h: 1.6, fov: 42 },
  dayA: { foc: [0, 1.3, 1.0], d: [8, 4.5, 4.0], ang: [-25, 10, 30], h: 1.5, fov: 42 }, dayB: { foc: [0, 1.3, 0.5], d: [8, 14, 15], ang: [10, 0, 0], h: 2.2, fov: 50 },
  draw: { foc: [1.4, 1.8, -1.4], d: [7, 4.5, 6.5], ang: [-35, 5, 20], h: 2.0, fov: 42 }, win: { foc: [-0.4, 1.5, 0.4], d: [8, 4.8, 4.2], ang: [30, 0, -12], h: 1.6, fov: 42 },
  fairA: { foc: [-1.8, 1.2, 0.0], d: [8, 4.8, 4.2], ang: [-40, -10, 15], h: 1.5, fov: 40 }, fairB: { foc: [4.4, 1.2, 0.0], d: [8, 5.0, 4.4], ang: [35, 5, -10], h: 1.6, fov: 40 },
  luck: { foc: [1.8, 1.3, 0.0], d: [6.5, 3.8, 3.2], ang: [-40, -5, 12], h: 1.5, fov: 40 }, weekend: { foc: [-3.0, 1.2, 0.0], d: [8, 4.5, 4.0], ang: [30, 0, -14], h: 1.5, fov: 40 },
  rewrite: { foc: [1.5, 1.7, -2.2], d: [8, 5.0, 4.4], ang: [-40, 0, 25], h: 1.7, fov: 42 }, warm: { foc: [-1.2, 1.4, -2.0], d: [8, 4.2, 2.6], ang: [30, -5, -12], h: 1.6, fov: 38 },
};
const focusOf = (sid) => { const S_ = byId(sid), c = CFG[sid]; if (c.foc) return c.foc; const A = ACT[sid]((S_.a + S_.b) >> 1, S_.a), set = SETX[S_.set];
  const xs = A.map((o) => o.x - set), zs = A.map((o) => o.z); return [xs.reduce((p, v) => p + v, 0) / xs.length, 1.3, zs.reduce((p, v) => p + v, 0) / zs.length]; };
const camKeys = (sid) => { const S_ = byId(sid), c = CFG[sid], F = focusOf(sid), set = SETX[S_.set], H = HALF[S_.set], L = S_.b - S_.a, rad = Math.PI / 180;
  const P = (d, ang, h) => { const r = ang * rad; let p = [F[0] + d * Math.sin(r), h, F[2] + d * Math.cos(r)];
    p[0] = clamp(p[0], -H[0], H[0]); p[2] = clamp(p[2], -H[1], H[1]); p[1] = clamp(p[1], 0.4, H[2]); return p; };
  const look = (dy) => [F[0], F[1] + dy, F[2]];
  return [{ f: S_.a, pos: P(c.d[0], c.ang[0], c.h + 0.4), look: look(0), fov: c.fov + 6, roll: 4 }, { f: S_.a + 14, pos: P(c.d[1], c.ang[1], c.h), look: look(0.05), fov: c.fov, roll: -2 },
    { f: S_.b, pos: P(c.d[2], c.ang[2], c.h + 0.1), look: look(0), fov: c.fov - 3, roll: 2 }].map((k) => ({ ...k, pos: [k.pos[0] + set, k.pos[1], k.pos[2]], look: [k.look[0] + set, k.look[1], k.look[2]], ease: k.f - S_.a < 20 ? 'easeOut' : 'smooth' })); };
const CAMK = {};
const KICKS = [{ f: 1190, a: 0.04 }, { f: 1430, a: 0.03 }, { f: 1505, a: 0.05 }, { f: 1010, a: 0.03 }];
export const camAt = (f, sid) => {
  const K = CAMK[sid] || (CAMK[sid] = camKeys(sid)), c = camFromKeys(K, f, { creep: 0.0006, kicks: KICKS });
  const n = (s) => Math.sin(f * 0.13 + s) * 0.006 + Math.sin(f * 0.31 + s * 3) * 0.003;   // handheld noise
  c.pos = [c.pos[0] + n(1), c.pos[1] + n(2), c.pos[2] + n(3)]; return c;
};
export const dofAt = (f, sid) => { const C = camAt(f, sid); const d = Math.hypot(C.pos[0] - C.look[0], C.pos[1] - C.look[1], C.pos[2] - C.look[2]); return { focus: d, cinf: 8 }; };

// ---------- cast (NEW for this video, approved design sheet) ----------
const CASTO = {
  stefan: { outfit: 'suit', top: '#3d6f5c', tie: '#c0392b', hair: '#4a3326', hairStyle: 'hair', glasses: 'round', moustache: '#4a3326' },
  friend: { outfit: 'hoodie', top: '#e07a3f', hat: 'beanie', hatCol: '#2f6fb0' },
  team: { outfit: 'dress', top: '#8a4f7d', hair: '#2b211c', hairStyle: 'bun' },
  clerk: { outfit: 'apron', top: '#5aa6c8', hat: 'cap', hatCol: '#d9433a' },
  official: { outfit: 'suit', top: '#5c6270', tie: '#7c2630', hat: 'bowler', moustache: '#3a2a22' },
  helper: { outfit: 'vest', top: '#d9a441', hairStyle: 'curly', hair: '#1e1714' },
};
const SEED = { stefan: 3, friend: 5, team: 7, clerk: 9, official: 11, helper: 13 };
// one on-screen character: who, set-local position, options. Idle breathing + blinking are added on EVERY card (motion layer C).
const ch = (f, set, who, x, z, o = {}) => {
  const id = idle(f, SEED[who]), y = (o.y || 0) + id.bob, opts = { pose: o.pose || 'stand', expr: o.expr || 'neutral', L: o.L || 'hang', R: o.R || 'hang', look: o.look || 0,
    propL: o.propL, propR: o.propR, headTilt: q((o.headTilt || 0) + id.headTilt, 0), blink: blinkAt(f, SEED[who]), talk: o.talk ? q(0.5 + 0.5 * Math.sin(f * 0.9), 0) : 0, walk: o.walk, squash: o.squash ? q(o.squash, 2) : 0 };
  Object.keys(opts).forEach((k) => opts[k] === undefined && delete opts[k]);
  return { key: JSON.stringify([who, opts]), draw: ({ g }) => { g.save(); g.translate(300, 975); T_.rick(g, CASTO[who], opts); g.restore(); }, x: x + SETX[set], y: y + 0, z, s: o.s || 0.77 };
};
let T_ = null;
const bob = (f, a = 0.03, sp = 0.2, ph = 0) => a * Math.abs(Math.sin(f * sp + ph));      // hop-free "weight shift" height
const pace = (f, a, b, x0, x1) => lerp(x0, x1, M.smooth(ramp(f, a, b)));
const wk = (f, a, b) => (f >= a && f <= b ? ((f - a) * 0.06) % 1 : undefined);              // walk-cycle phase while travelling
const exprAt = (f, list) => { let e = list[0][1]; for (const [ff, ee] of list) if (f >= ff) e = ee; return e; };

// ---------- who is where, per shot (story actions on the narrator's words; extras react) ----------
const ACT = {
  hook: (f, a) => { const t = f - a, Z = (n) => ch(f, 'shop', ...n);
    return [Z(['stefan', -0.7, -1.4, { L: t > 10 ? 'hold' : 'hip', R: t < 40 ? 'holdUp' : 'hold', propR: 'cash', expr: t < 30 ? 'grin' : 'beam', look: 0.4 }]), Z(['clerk', 0.3, -3.5, { expr: t < 40 ? 'neutral' : 'shock', R: 'hold', propR: undefined, talk: t > 55 }]),
      Z(['helper', 1.2, -0.2, { x: 0, expr: 'sly', L: 'hold', R: 'hip' }]), Z(['team', 2.3, 0.6, { expr: 'nervous', L: 'cross', R: 'cross' }])]; },
  again1: (f, a) => { const t = f - a, X = pace(f, a, a + 20, 1.6, -0.9); return [ch(f, 'shop', 'stefan', X, -1.4, { walk: wk(f, a, a + 20), L: 'hip', R: 'holdUp', propR: 'cash', expr: 'smugsmile' }), ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: 'bored', L: 'hold', talk: t > 20 }),
    ch(f, 'shop', 'helper', 1.4, -0.4, { expr: 'beam', R: 'point' }), ch(f, 'shop', 'team', 2.6, 0.5, { expr: 'nervous' })]; },
  again2: (f, a) => { const t = f - a; return [ch(f, 'shop', 'stefan', -0.7, -1.4, { R: 'holdUp', propR: 'cash', L: 'hold', expr: 'sly', look: -0.3, headTilt: 4 }), ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: t < 20 ? 'bored' : 'sleepy', L: 'chin' }),
    ch(f, 'shop', 'helper', 0.9, -0.3, { expr: 'grin', L: 'holdUp', propL: 'cash' }), ch(f, 'shop', 'team', 2.1, 0.2, { expr: 'beam', R: 'hold', propR: 'clipboard' }), ch(f, 'shop', 'friend', -2.6, 0.6, { expr: 'think', L: 'chin' })]; },
  lets: (f, a) => { const t = f - a; return [ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: t < 30 ? 'neutral' : 'smirk', L: 'up', R: 'up', talk: false, headTilt: t > 28 ? 6 : 0, y: 0 }), ch(f, 'shop', 'stefan', -0.9, -1.5, { expr: 'smugsmile', L: 'hip', R: 'thumb' }),
    ch(f, 'shop', 'official', 2.4, -1.4, { expr: 'stern', R: 'hold', propR: undefined, L: 'cross' })]; },
  year: (f, a) => { const t = f - a; return [ch(f, 'studio', 'official', -3.6, -1.6, { y: 0.3, expr: 'stern', R: t > 20 ? 'point' : 'hold', talk: t > 10, L: 'hip' }), ch(f, 'studio', 'team', -1.2, 1.0, { expr: 'beam', R: 'wave' }), ch(f, 'studio', 'helper', 1.6, 0.9, { expr: 'shock', L: 'up' }),
    ch(f, 'studio', 'friend', -4.6, 2.4, { expr: 'bored', L: 'cross' }), ch(f, 'studio', 'clerk', 4.2, 1.8, { expr: 'think', L: 'chin' })]; },
  pick: (f, a) => { const t = f - a; return [ch(f, 'studio', 'official', 2.0, -0.8, { y: 0.3, expr: 'grin', R: 'point', L: 'hip', talk: true }), ch(f, 'studio', 'team', 0.6, 0.6, { expr: 'think', L: 'chin' }), ch(f, 'studio', 'helper', 4.9, 0.2, { expr: 'beam', R: 'up', L: 'wave' }), ch(f, 'studio', 'stefan', -1.4, 1.0, { expr: 'smugsmile', L: 'hip', R: 'hold', propR: 'scroll', look: 0.6 })]; },
  odds: (f, a) => { const t = f - a; return [ch(f, 'diner', 'stefan', 3.9, -0.4, { expr: t < 40 ? 'think' : 'sly', L: 'chin', R: 'point', look: 0.7 }), ch(f, 'diner', 'friend', 2.7, 0.7, { expr: 'nervous', L: 'hold', propL: 'coffee' }),
    ch(f, 'diner', 'clerk', -2.4, -2.6, { y: 0, expr: 'bored', L: 'hold' }), ch(f, 'diner', 'team', 5.0, 1.8, { expr: 'beam', R: 'up' })]; },
  prize: (f, a) => { const t = f - a; return [ch(f, 'shop', 'stefan', -2.4, -0.8, { expr: 'shock', L: 'up', R: 'up', headTilt: -4, squash: t < 10 ? 0.05 : 0 }), ch(f, 'shop', 'helper', -3.3, 0.2, { expr: 'shock', L: 'up' }), ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: 'shock', L: 'cross', R: 'cross' }),
    ch(f, 'shop', 'team', -1.3, 0.8, { expr: 'beam', L: 'holdUp', propL: 'cash', R: 'wave' })]; },
  napkin: (f, a) => { const t = f - a; return [ch(f, 'diner', 'stefan', 1.2, 0.52 - 0.9, { pose: 'sit', y: 0.52, expr: t < 30 ? 'think' : 'grin', L: 'hold', R: t % 18 < 9 ? 'mouth' : 'hold', look: -0.5, talk: false, headTilt: 5 }), ch(f, 'diner', 'friend', 2.4, -0.9, { pose: 'sit', y: 0.52, expr: 'bored', L: 'chin' })]; },
  buyall: (f, a) => { const t = f - a; return [ch(f, 'diner', 'stefan', 1.2, -0.7, { y: 0.0, expr: t < 40 ? 'grin' : 'laugh', L: 'holdUp', R: 'up', propL: 'scroll', talk: t > 4, squash: t < 14 ? 0.06 : 0 }), ch(f, 'diner', 'friend', 2.6, 0.2, { expr: 'shock', L: 'hip' })]; },
  laugh: (f, a) => { const t = f - a; return [ch(f, 'diner', 'friend', 2.7, -0.5, { expr: 'laugh', L: 'hip', R: 'point', talk: false, squash: 0.04 * Math.abs(Math.sin(f * 0.5)) }), ch(f, 'diner', 'stefan', 1.0, -0.3, { expr: 'smirk', L: 'hip', R: 'cross', look: 0.5 }), ch(f, 'diner', 'clerk', -1.6, -2.7, { expr: 'laugh' }),
    ch(f, 'diner', 'team', 4.2, 0.6, { expr: 'laugh', L: 'hip' })]; },
  moon: (f, a) => { const t = f - a; return [ch(f, 'diner', 'friend', 2.4, -0.3, { expr: 'smug' in {} ? 'smugsmile' : 'smugsmile', R: t > 20 ? 'up' : 'point', L: 'hip', talk: true, look: -0.4 }), ch(f, 'diner', 'stefan', 0.8, -0.4, { expr: 'stern', L: 'cross', R: 'cross', look: 0.5 }), ch(f, 'diner', 'team', -4.0, 1.4, { expr: 'laugh' })]; },
  team: (f, a) => { const t = f - a, sx = pace(f, a, a + 50, -6.5, -1.6); return [ch(f, 'hall', 'stefan', sx, 1.4, { walk: wk(f, a, a + 50), L: 'hip', R: 'point', expr: 'sly' }), ch(f, 'hall', 'team', -2.0, 0.3, { expr: 'beam', R: 'wave', L: 'hold', propL: 'clipboard' }), ch(f, 'hall', 'helper', 0.3, 0.3, { expr: 'grin', L: 'up' }), ch(f, 'hall', 'clerk', 2.4, 0.2, { expr: 'beam', R: 'up' }), ch(f, 'hall', 'official', 4.6, 0.3, { expr: 'bored', R: 'hold', propR: undefined, L: 'cross' })]; },
  rooms: (f, a) => { const t = f - a, out = []; const names = ['helper', 'team', 'clerk', 'friend'];
    for (let k = 0; k < 9; k++) { const row = k % 3, col = Math.floor(k / 3); out.push(ch(f, 'hall', names[k % 4], -5 + col * 5.0 + (row - 1) * 1.1, [-4.2, -1.8, 0.6][row], { expr: ['grin', 'beam', 'think'][(k + Math.floor(f / 30)) % 3], L: (f + k * 5) % 30 < 15 ? 'hold' : 'mouth', R: 'hold', propR: 'clipboard', headTilt: (k % 2 ? 3 : -3) })); }
    out.push(ch(f, 'hall', 'stefan', 1.6, 2.6, { walk: wk(f, a + 20, a + 70), expr: 'smugsmile', R: 'point', L: 'hip' })); return out; },
  machine: (f, a) => { const t = f - a; return [ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: t < 40 ? 'nervous' : 'shock', L: 'up', R: 'hold', y: 0, look: -0.9 }), ch(f, 'shop', 'stefan', 1.0, -1.2, { expr: 'grin', L: 'hip', R: 'hold', propR: 'cash', look: -0.5 }), ch(f, 'shop', 'helper', -2.8, -0.2, { expr: 'beam', L: 'up', R: 'up' }), ch(f, 'shop', 'team', 2.6, 0.4, { expr: 'sly', R: 'hold', propR: 'clipboard' })]; },
  sweat: (f, a) => { const t = f - a; return [ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: 'nervous', L: 'up', R: 'mouth', headTilt: 3 * Math.sin(f * 0.6), y: 0 }), ch(f, 'shop', 'stefan', -1.4, -1.2, { expr: 'grin', R: 'point', L: 'hip' }), ch(f, 'shop', 'helper', 1.6, -1.0, { expr: 'sly', L: 'cross', R: 'cross' })]; },
  wait: (f, a) => { const t = f - a; return [ch(f, 'shop', 'clerk', 0.9, -3.5, { expr: 'think', L: 'chin', R: 'hold', look: 0.8, talk: false }), ch(f, 'shop', 'official', 2.8, -1.6, { expr: t < 30 ? 'stern' : 'shock', R: 'hold', L: 'up', propL: undefined, headTilt: -4 }), ch(f, 'shop', 'stefan', -0.6, -1.2, { expr: 'smugsmile', L: 'hip', R: 'thumb' }), ch(f, 'shop', 'team', 1.2, 0.3, { expr: 'nervous' })]; },
  norule: (f, a) => { const t = f - a; return [ch(f, 'shop', 'official', 5.0, 0.6, { expr: t < 25 ? 'stern' : 'bored', R: 'up', L: 'up', headTilt: t > 30 ? 6 : 0, talk: t < 25 }), ch(f, 'shop', 'clerk', 3.6, -0.6, { expr: 'smirk', L: 'cross', R: 'cross' }), ch(f, 'shop', 'stefan', 4.1, 1.6, { expr: 'beam', L: 'thumb', R: 'hip' })]; },
  dayA: (f, a) => { const t = f - a; return [ch(f, 'hall', 'helper', -2.4, 2.0, { expr: 'beam', L: 'up', R: 'up', squash: 0.05 * Math.abs(Math.sin(f * 0.4)) }), ch(f, 'hall', 'team', 0.0, 0.6, { expr: 'laugh', R: 'up', L: 'hold', propL: 'cash' }), ch(f, 'hall', 'clerk', 2.4, 2.2, { expr: 'grin', L: 'wave', R: 'hip' }), ch(f, 'hall', 'stefan', 1.0, 0.7, { expr: 'smugsmile', L: 'hip', R: 'hold', propR: 'cash' })]; },
  dayB: (f, a) => { const out = []; ['helper', 'team', 'clerk', 'stefan', 'friend', 'helper', 'team'].forEach((w, k) => out.push(ch(f, 'hall', w, -6 + k * 2.1, [1.8, 0.4, 1.2, 0.0, 1.9, -0.6, 0.8][k], { expr: ['beam', 'grin', 'laugh', 'smugsmile', 'beam', 'shock', 'grin'][k], L: 'up', R: (f + k * 7) % 24 < 12 ? 'up' : 'wave', squash: 0.04 * Math.abs(Math.sin(f * 0.35 + k)) }))); return out; },
  draw: (f, a) => { const t = f - a; return [ch(f, 'studio', 'official', 2.0, -0.7, { y: 0.3, expr: 'shock', L: 'hold', R: 'point', talk: true }), ch(f, 'studio', 'stefan', -1.0, 0.8, { expr: t < 40 ? 'nervous' : 'shock', L: 'hold', propL: 'scroll', R: 'mouth', look: 0.6 }), ch(f, 'studio', 'helper', 0.6, 1.4, { expr: 'nervous', L: 'cross', R: 'mouth' }), ch(f, 'studio', 'team', -3.2, 1.8, { expr: 'shock', L: 'up' }), ch(f, 'studio', 'friend', 4.2, 1.6, { expr: 'shock', R: 'up' })]; },
  win: (f, a) => { const t = f - a; return [ch(f, 'studio', 'stefan', -0.4, 0.4, { y: 0.0, expr: t < 14 ? 'shock' : 'laugh', L: 'up', R: 'holdUp', propR: 'cash', squash: t > 14 ? 0.07 * Math.abs(Math.sin(f * 0.45)) : 0 }), ch(f, 'studio', 'helper', -2.2, 1.0, { expr: 'laugh', L: 'up', R: 'up', squash: 0.05 * Math.abs(Math.sin(f * 0.4)) }), ch(f, 'studio', 'team', 1.6, 1.0, { expr: 'beam', L: 'up', R: 'wave' }), ch(f, 'studio', 'official', 3.4, -0.6, { y: 0.3, expr: 'shock', L: 'up', R: 'up' }), ch(f, 'studio', 'friend', 4.3, 1.8, { expr: 'shock', L: 'mouth', R: 'mouth' })]; },
  fairA: (f, a) => { const t = f - a; return [ch(f, 'hall', 'team', -3.4, -0.4, { expr: 'beam', L: 'hold', propL: 'cash', R: 'point', talk: true }), ch(f, 'hall', 'helper', -1.0, -0.2, { expr: 'sly', L: 'holdUp', propL: 'cash', R: 'hold' }), ch(f, 'hall', 'friend', 1.0, 0.8, { expr: 'think', L: 'chin' }), ch(f, 'hall', 'clerk', 2.2, 0.0, { expr: 'bored', L: 'cross', R: 'cross' })]; },
  fairB: (f, a) => { const t = f - a; return [ch(f, 'hall', 'helper', 4.6, -0.6, { expr: 'smugsmile', L: 'up', R: 'hold', propR: 'cash', y: 0 }), ch(f, 'hall', 'official', 2.6, 0.4, { expr: 'shock', R: 'hold', L: 'cross', headTilt: -5 }), ch(f, 'hall', 'team', 6.2, 0.6, { expr: 'grin', L: 'wave' })]; },
  luck: (f, a) => { const t = f - a; return [ch(f, 'diner', 'friend', 2.6, 0.2, { expr: t < 30 ? 'shock' : 'smirk', L: 'holdUp', propL: 'coffee', R: 'hip' }), ch(f, 'diner', 'stefan', 1.0, -0.2, { expr: 'smugsmile', L: 'hip', R: 'thumb', look: 0.4 }), ch(f, 'diner', 'team', 4.3, 1.0, { expr: 'beam', R: 'wave' })]; },
  weekend: (f, a) => { const t = f - a; return [ch(f, 'hall', 'helper', -4.0, -0.2, { expr: 'sleepy', pose: 'stand', L: 'hold', propL: 'cash', R: 'hold', propR: 'cash', headTilt: 6 + 3 * Math.sin(f * 0.1) }), ch(f, 'hall', 'team', -2.2, -0.2, { expr: 'sleepy', R: 'chin' }), ch(f, 'hall', 'stefan', 0.0, 0.9, { expr: 'smugsmile', L: 'hip', R: 'hold', propR: 'scroll' })]; },
  rewrite: (f, a) => { const t = f - a; return [ch(f, 'shop', 'official', t < 50 ? 0.8 : 5.0, t < 50 ? -1.0 : 0.6, { expr: 'stern', R: 'hold', L: t < 50 ? 'point' : 'cross', talk: t < 40 }), ch(f, 'shop', 'clerk', t < 50 ? -1.4 : 3.6, t < 50 ? -3.5 : -0.6, { expr: 'smirk', L: 'cross' }), ch(f, 'shop', 'stefan', -2.6, 0.6, { expr: 'smirk', L: 'hip', R: 'cross' })]; },
  warm: (f, a) => { const t = f - a; return [ch(f, 'shop', 'clerk', 0.3, -3.5, { expr: t < 60 ? 'sleepy' : 'shock', L: 'chin', R: t < 60 ? 'hang' : 'point', headTilt: t < 60 ? 5 : 0, look: -0.9 }), ch(f, 'shop', 'stefan', -2.2, -0.4, { expr: 'wink', L: 'hip', R: 'thumb' }), ch(f, 'shop', 'helper', 1.6, -0.3, { expr: 'shock', L: 'up' })]; },
};
export const actorsAt = (f, T, sid) => { T_ = T; const S_ = byId(sid); return ACT[sid](f, S_.a); };
