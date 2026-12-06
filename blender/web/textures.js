// Canvas textures for the lottery video: in-world signs (rulebook G37: 3-6 signs that carry a joke or a fact), napkin, checker floor.
const C = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
const sign = (lines, bg, fg, w = 1024, h = 512, border = '#f0c75a') => C(w, h, (g, W, H) => {
  g.fillStyle = bg; g.fillRect(0, 0, W, H); g.strokeStyle = border; g.lineWidth = 26; g.strokeRect(13, 13, W - 26, H - 26);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = fg;
  const n = lines.length, sz = Math.min(170, (H - 80) / n * 0.82);
  lines.forEach((t, i) => { g.font = `bold ${sz * (i === 0 ? 1 : 0.75)}px Impact, Arial Black, sans-serif`; g.fillText(t, W / 2, H * (i + 0.5) / n, W - 80); });
});
export const TEXTURES = {
  coin: () => C(256, 256, (g, w, h) => { g.fillStyle = '#e0ac3a'; g.beginPath(); g.arc(w / 2, h / 2, w / 2, 0, 7); g.fill(); g.fillStyle = '#a8731c'; g.font = 'bold 150px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', w / 2, h / 2 + 8); }),
  bill: () => C(256, 120, (g, w, h) => { g.fillStyle = '#8fbf6a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#2f5f2a'; g.lineWidth = 6; g.strokeRect(5, 5, w - 10, h - 10); g.fillStyle = '#2f5f2a'; g.font = 'bold 70px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', w / 2, h / 2); }),
  sign_diner: () => sign(['DINER STEFAN', 'kopi gratis tiap jam'], '#d8363a', '#fff6d8', 1024, 288),
  sign_tiket: () => sign(['TIKET', '$1'], '#2f7fd0', '#ffffff', 512, 300),
  poster_odds: () => sign(['6 dari 44', '= 7.059.052', 'kombinasi'], '#f2b733', '#2a1d16', 400, 560),
  sign_lotere: () => sign(['LOTERE VIRGINIA'], '#ff4f9a', '#ffffff', 1024, 256),
  sign_jackpot: () => sign(['JACKPOT', '$27.000.000'], '#ffd84a', '#d8363a', 800, 400),
  sign_pilih: () => sign(['PILIH 6 ANGKA', 'dari 44'], '#4fb06a', '#ffffff', 800, 400),
  sign_buka: () => sign(['BUKA 24 JAM'], '#3f86c9', '#ffffff', 640, 256),
  sign_aturan: () => sign(['ATURAN', 'tidak ada yang melarang'], '#ffffff', '#2a1d16', 800, 500, '#d8363a'),
  sign_angka: () => sign(['7.059.052', 'KOMBINASI'], '#2a2f6a', '#ffd84a', 900, 380),
  sign_tim: () => sign(['TIM STEFAN'], '#a45cd1', '#ffffff', 600, 220),
  sign_kupon: () => sign(['5.000.000 KUPON'], '#f08a3a', '#ffffff', 600, 220),
  screen_draw: () => C(1024, 440, (g, W, H) => { g.fillStyle = '#10143a'; g.fillRect(0, 0, W, H); g.fillStyle = '#ffd84a'; g.font = 'bold 90px Impact, sans-serif'; g.textAlign = 'center'; g.fillText('UNDIAN MALAM INI', W / 2, 110);
    ['07', '14', '21', '28', '33', '41'].forEach((n, i) => { g.fillStyle = ['#e8453c', '#f2b733', '#3f86c9', '#4fb06a', '#a45cd1', '#f08a3a'][i]; g.beginPath(); g.arc(110 + i * 160, 290, 62, 0, 7); g.fill(); g.fillStyle = '#fff'; g.font = 'bold 70px Impact, sans-serif'; g.fillText(n, 110 + i * 160, 316); }); }),
  napkin: () => C(512, 512, (g, W, H) => { g.fillStyle = '#fbf7ea'; g.fillRect(0, 0, W, H); g.strokeStyle = '#d8d0b8'; g.lineWidth = 6; g.strokeRect(8, 8, W - 16, H - 16);
    g.fillStyle = '#243a8a'; g.font = 'bold 64px Comic Sans MS, sans-serif'; g.textAlign = 'center'; g.fillText('44 x 43 x 42', W / 2, 130); g.fillText('x 41 x 40 x 39', W / 2, 205); g.fillText('/ 720', W / 2, 280); g.fillStyle = '#d8363a'; g.font = 'bold 74px Comic Sans MS, sans-serif'; g.fillText('= 7.059.052', W / 2, 380);
    g.strokeStyle = '#d8363a'; g.lineWidth = 8; g.beginPath(); g.ellipse(W / 2, 372, 215, 56, 0, 0, 7); g.stroke(); g.fillStyle = '#243a8a'; g.font = '48px sans-serif'; g.fillText('beli semuanya!', W / 2, 460); }),
  checker: () => C(256, 256, (g) => { for (let y = 0; y < 2; y++) for (let x = 0; x < 2; x++) { g.fillStyle = (x + y) % 2 ? '#2a2a30' : '#f4efe4'; g.fillRect(x * 128, y * 128, 128, 128); } }),
};
