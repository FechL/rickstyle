// SERI 2 "CARA KERJA" — TOKOH TETAP. Ditulis SEKALI di sini, dipakai SEMUA episode seri ini (Series Mode, RULEBOOK S1).
// Gaya terkunci: characters/rick.js menggambar semua tokoh (gaya Ricks Clips). Opsi tiap tokoh = opsi rick().
// Tambahan topi/props KHUSUS seri ini ada di bawah (di atas baris CAST); dibundel ke toon.js oleh MENU.bat opsi 6.
// Jangan ubah tampilan tokoh tetap di tengah seri; kalau cerita butuh variasi, tambah kunci baru (mis. nara_jas_hujan).

// ---- Topi khas Kak Nara: rambut + kacamata las (goggles) bertengger di atas kepala, alis tetap terlihat ----
HATS.nara = (g, cx, cy, o) => { HATS.hair(g, cx, cy, o);
  line(g, qc([cx - 98, cy - 64], [cx, cy - 112], [cx + 98, cy - 64]), 10, "#3b3f52");
  for (const s of [-1, 1]) { ell(g, cx + s * 34, cy - 96, 26, 21, "#59c3c3", 5); ell(g, cx + s * 38, cy - 101, 8, 6, "rgba(255,255,255,0.85)", 0); } };
// ---- Props seri ----
PROPS.tablet = (g, x, y) => { P(g, sup(x, y, 30, 40, 4, 4)); fillLine(g, "#22232b", 3.5); P(g, sup(x, y - 2, 24, 32, 4, 4)); fillLine(g, "#7cc4ff", 0);
  ell(g, x, y - 4, 7, 7, "#e2453c", 2.5); line(g, [[x, y + 3], [x, y + 12]], 3, "#e2453c"); };
PROPS.stopwatch = (g, x, y) => { ell(g, x, y, 24, 24, "#f2c14e", 4); ell(g, x, y, 17, 17, "#fffdf6", 2.5); line(g, [[x, y], [x + 8, y - 10]], 3.5); line(g, [[x, y - 24], [x, y - 34]], 5); ell(g, x, y - 37, 7, 5, "#f2c14e", 3); };
PROPS.mapPaper = (g, x, y) => { P(g, [[x - 40, y - 30], [x - 12, y - 24], [x + 14, y - 32], [x + 40, y - 26], [x + 40, y + 30], [x + 14, y + 24], [x - 12, y + 32], [x - 40, y + 26]]); fillLine(g, "#f3e6bf", 3.5);
  line(g, [[x - 12, y - 24], [x - 12, y + 32]], 2); line(g, [[x + 14, y - 32], [x + 14, y + 24]], 2); line(g, qc([x - 32, y + 14], [x - 4, y - 18], [x + 30, y + 4]), 3, "#c0392b"); };

export const CAST = {
  // ---- MAIN (tokoh tetap, muncul di (hampir) semua episode) ----
  nara:  { name: 'KAK NARA', role: 'pemandu (narator)', o: { outfit: 'lab', shirt: '#f28c38', hair: '#3b2a5a', hairStyle: 'nara', hat: 'nara', shoes: '#c0392b' }, p: { expr: 'grin', R: 'point', L: 'hold', propL: 'tablet' } },
  dodo:  { name: 'DODO', role: 'si penanya "kok bisa?"', o: { kid: true, outfit: 'tee', top: '#3fa66b', pants: '#2f5f9e', hat: 'cap', hatCol: '#f2c14e', backpack: '#e2453c', shoes: '#f4f1ea' }, p: { expr: 'shock', R: 'up', L: 'hang' } },
  bu_tari: { name: 'BU TARI', role: 'insinyur lapangan', o: { outfit: 'vest', top: '#2f6fb0', hat: 'hardhat', hatCol: '#f5c02e', hair: '#1e1714', hairStyle: 'bun' }, p: { expr: 'smile', R: 'holdUp', propR: 'wrench', L: 'hip' } },
  pak_odi: { name: 'PAK ODI', role: 'orang biasa yang kena masalah', o: { outfit: 'suit', top: '#8a4f7d', shirt: '#f6f3ee', tie: '#f2c14e', hat: 'flatcap', hatCol: '#6b5a48', moustache: '#3a2a22', pants: '#3b3f52' }, p: { expr: 'nervous', R: 'hold', propR: 'mapPaper', L: 'hang' } },
  // ---- GUEST (tokoh tamu satu episode; pindah ke MAIN kalau muncul lagi) ----
};
