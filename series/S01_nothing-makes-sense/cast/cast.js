// SERIES 1 — RECURRING CAST. Written ONCE here, used by EVERY episode of this series (Series Mode, RULEBOOK S1).
// Style is locked: characters/rick.js draws everyone. Options per character are the same ones story.js passes to rick():
//   outfit, top, tie, hair, hairStyle, glasses, moustache, hat, hatCol, ...  (see characters/rick.js + rick_ext.js)
// New outfits/hats/props for this series go ABOVE the CAST line (OUTFIT.x = ..., HATS.x = ..., PROPS.x = ...).
// After editing: MENU.bat option 6 in each episode you render (re-bundles web/toon.js + web/cast_data.js).
// Never change a recurring character's look mid-series; add a new key instead (e.g. tokoh_a_winter) if the story needs it.

export const CAST = {
  // ---- MAIN (tokoh tetap) — placeholders until the cast is designed and approved ----
  // NOTE: tokoh seri ini = damian, damian_bos, clara, victor, marcus, julian, anak_buah, anak_anak, figuran (lihat folder cast/<nama>/README.md). Belum dikodekan: menunggu design sheet.
  // tokoh_a: { name: 'NAMA A', role: 'tokoh utama', o: { outfit: 'suit', top: '#3d6f5c', tie: '#c0392b', hair: '#4a3326', hairStyle: 'hair' }, p: { expr: 'smugsmile' } },
  // tokoh_b: { name: 'NAMA B', role: 'sahabat', o: { outfit: 'hoodie', top: '#e07a3f', hat: 'beanie', hatCol: '#2f6fb0' }, p: { expr: 'laugh' } },

  // ---- GUEST (tokoh tamu satu episode; pindah ke MAIN kalau muncul lagi) ----
};
