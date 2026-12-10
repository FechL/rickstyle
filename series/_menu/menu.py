"""Series menu for ai-animate-workflow. Started by MENU.bat (repo root) or: python series/_menu/menu.py

Mechanical steps only (folders, voice, timing, captions, character bundle, info).
Creative work (script, story.js, sets, cast design) is done with Claude in chat.
UI text is Indonesian (owner's language); code/comments English. See docs/14_SERIES_MODE.md.
"""
import os, re, sys, glob, shutil, subprocess, json

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SERIES = os.path.join(ROOT, "series")
TOOLS = os.path.join(ROOT, "tools")
PY = sys.executable or "python"
EP_SUBDIRS = ["audio", "work", "stills", "out"]


def rel(p):
    return os.path.relpath(p, ROOT)


def ask(msg, default=None):
    try:
        v = input(msg).strip()
    except EOFError:
        v = ""
    return v or (default or "")


def pause():
    ask("\nTekan Enter untuk kembali ke menu...")


def run(cmd):
    print("\n> " + " ".join(f'"{c}"' if " " in c else c for c in cmd))
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print(f"\n[!] Perintah gagal (kode {r.returncode}). Screenshot pesan di atas dan kirim ke Claude.")
    return r.returncode == 0


# ---------- discovery ----------
def list_series():
    return sorted(d for d in glob.glob(os.path.join(SERIES, "S[0-9][0-9]_*")) if os.path.isdir(d))


def list_episodes(series_dir):
    # episodes may sit directly in episodes/ or inside a phase folder: episodes/F1_<fase>/E01_<slug>/
    found = glob.glob(os.path.join(series_dir, "episodes", "E[0-9][0-9]_*")) + \
        glob.glob(os.path.join(series_dir, "episodes", "F[0-9]_*", "E[0-9][0-9]_*"))
    return sorted((d for d in found if os.path.isdir(d)), key=lambda d: os.path.basename(d))


def series_cast(series_dir):
    """Return {key: entry} parsed from cast/cast.js (export const CAST = {...})."""
    p = os.path.join(series_dir, "cast", "cast.js")
    if not os.path.exists(p):
        return {}
    txt = open(p, encoding="utf-8").read()
    if "export const CAST" not in txt:
        return {}
    body = txt[txt.index("export const CAST"):]
    body = re.sub(r"//[^\n]*", "", body)
    keys = re.findall(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\{", body, re.M)
    names = re.findall(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\{[^\n]*?name\s*:\s*'([^']*)'", body, re.M)
    nm = dict(names)
    return {k: nm.get(k, k) for k in keys if k not in ("o", "p")}


def series_sets(series_dir):
    p = os.path.join(series_dir, "sets", "sets.py")
    if not os.path.exists(p):
        return []
    txt = open(p, encoding="utf-8").read()
    m = re.search(r"SERIES_SETS\s*=\s*\{(.*?)\n\}", txt, re.S)
    if not m:
        return []
    return re.findall(r"^\s*'([^']+)'\s*:", re.sub(r"#[^\n]*", "", m.group(1)), re.M)


def episode_status(ep):
    def has(*pats):
        return any(glob.glob(os.path.join(ep, p)) for p in pats)
    s = os.path.join(ep, "script.txt")
    steps = [
        ("naskah", os.path.exists(s) and open(s, encoding="utf-8").read().strip() != ""),
        ("suara", has("audio/voice*.mp3")),
        ("suara rapi", has("audio/voice_tight.wav")),
        ("timing", has("work/words.json")),
        ("caption", has("work/captions.ass")),
        ("tokoh", has("web/toon.js")),
        ("story", has("web/story.js")),
        ("video", has("out/*.mp4")),
    ]
    return steps


def episode_md_field(ep, field):
    p = os.path.join(ep, "EPISODE.md")
    if not os.path.exists(p):
        return ""
    m = re.search(rf"^\*\*{field}:\*\*\s*(.*)$", open(p, encoding="utf-8").read(), re.M)
    return m.group(1).strip() if m else ""


# ---------- pickers ----------
def pick(items, label, show=lambda x: os.path.basename(x)):
    if not items:
        print(f"Belum ada {label}.")
        return None
    if len(items) == 1:
        print(f"{label.capitalize()}: {show(items[0])}")
        return items[0]
    for i, it in enumerate(items, 1):
        print(f"  {i}. {show(it)}")
    v = ask(f"Pilih {label} (angka): ")
    try:
        return items[int(v) - 1]
    except (ValueError, IndexError):
        print("Pilihan tidak valid.")
        return None


def pick_episode():
    s = pick(list_series(), "seri")
    if not s:
        return None, None
    eps = list_episodes(s)
    if not eps:
        print("Seri ini belum punya episode. Pilih menu 2 untuk membuat episode.")
        return s, None
    return s, pick(eps, "episode")


# ---------- actions ----------
def act_list():
    for s in list_series():
        cast = series_cast(s)
        print(f"\n=== {os.path.basename(s)} ===  tokoh tetap: {len(cast)}  tempat tetap: {len(series_sets(s))}")
        eps = list_episodes(s)
        if not eps:
            print("  (belum ada episode)")
        for ep in eps:
            st = episode_status(ep)
            done = sum(1 for _, ok in st if ok)
            nxt = next((n for n, ok in st if not ok), "selesai")
            print(f"  {os.path.basename(ep):32s} {done}/{len(st)} langkah   berikutnya: {nxt}")
    if not list_series():
        print("Belum ada seri di folder series/.")


def act_new_episode():
    s = pick(list_series(), "seri")
    if not s:
        return
    eps = list_episodes(s)
    n = 1 + max([int(os.path.basename(e)[1:3]) for e in eps] or [0])
    title = ask(f"Judul singkat episode E{n:02d} (huruf kecil, pakai tanda -, contoh: trik-lotere): ")
    slug = re.sub(r"[^a-z0-9-]+", "-", title.lower()).strip("-") or "judul"
    ep = os.path.join(s, "episodes", f"E{n:02d}_{slug}")
    os.makedirs(ep)
    for d in EP_SUBDIRS:
        os.makedirs(os.path.join(ep, d))
    w = os.path.join(ep, "web")
    os.makedirs(w)
    for f in os.listdir(os.path.join(ROOT, "engine", "web")):
        src = os.path.join(ROOT, "engine", "web", f)
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(w, f))
    shutil.copy(os.path.join(ROOT, "engine", "web", "main_template.js"), os.path.join(w, "main.js"))
    shutil.copy(os.path.join(ROOT, "kit", "example", "soldier", "story.js"), os.path.join(w, "story_reference.js"))
    open(os.path.join(ep, "script.txt"), "w", encoding="utf-8").write("")
    tpl = open(os.path.join(SERIES, "_template", "EPISODE.md"), encoding="utf-8").read()
    open(os.path.join(ep, "EPISODE.md"), "w", encoding="utf-8").write(
        tpl.replace("{{EP}}", f"E{n:02d}").replace("{{SLUG}}", slug).replace("{{SERIES}}", os.path.basename(s)))
    # add a line to the series bible episode list
    bible = os.path.join(s, "SERI.md")
    if os.path.exists(bible):
        with open(bible, "a", encoding="utf-8") as fh:
            fh.write(f"| E{n:02d} | {slug} | (ringkasan 1 baris) | draft |\n")
    print(f"\nEpisode dibuat: {rel(ep)}")
    print("Langkah berikutnya: minta Claude menulis naskahnya (script.txt) berdasarkan SERI.md.")


def act_info():
    s, ep = pick_episode()
    if not ep:
        return
    cast = series_cast(s)
    sets = series_sets(s)
    print("\n" + "=" * 70)
    print(f"SERI    : {os.path.basename(s)}")
    print(f"EPISODE : {os.path.basename(ep)}")
    print("=" * 70)
    sp = os.path.join(ep, "script.txt")
    txt = open(sp, encoding="utf-8").read().strip() if os.path.exists(sp) else ""
    print("\n--- NASKAH (script.txt) ---")
    print(txt if txt else "(masih kosong)")
    words = len(re.sub(r"\[[^\]]*\]", "", txt).split())
    if words:
        print(f"\n({words} kata, kira-kira {words / 3:.0f} detik dalam bahasa Indonesia)")

    used = [k.strip() for k in episode_md_field(ep, "Tokoh").split(",") if k.strip()]
    story = os.path.join(ep, "web", "story.js")
    if os.path.exists(story):
        st = open(story, encoding="utf-8").read()
        for k in cast:
            if k not in used and re.search(rf"['\"]{k}['\"]", st):
                used.append(k)
    print("\n--- TOKOH YANG DIPAKAI ---")
    print(f"Sumber tokoh seri: {rel(os.path.join(s, 'cast', 'cast.js'))}")
    print(f"Gambar pratinjau : {rel(os.path.join(s, 'cast', 'cast_sheet.png'))}")
    if not used:
        print("(belum ditulis di baris **Tokoh:** di EPISODE.md)")
    for k in used:
        ok = k in cast
        print(f"  - {k:16s} {cast.get(k, ''):20s} {'OK (tokoh tetap seri)' if ok else '!! TIDAK ADA di cast.js seri'}")

    used_sets = [k.strip() for k in episode_md_field(ep, "Tempat").split(",") if k.strip()]
    print("\n--- TEMPAT YANG DIPAKAI ---")
    print(f"Sumber tempat seri: {rel(os.path.join(s, 'sets', 'sets.py'))}")
    if not used_sets:
        print("(belum ditulis di baris **Tempat:** di EPISODE.md)")
    for k in used_sets:
        print(f"  - {k:16s} {'OK (tempat tetap seri)' if k in sets else '!! TIDAK ADA di sets.py seri'}")

    print("\n--- LOKASI FILE ---")
    files = [
        ("Kitab seri", os.path.join(s, "SERI.md")),
        ("Catatan episode", os.path.join(ep, "EPISODE.md")),
        ("Naskah", sp),
        ("Suara mentah", os.path.join(ep, "audio", "voice.mp3")),
        ("Suara rapi", os.path.join(ep, "audio", "voice_tight.wav")),
        ("Timing kata", os.path.join(ep, "work", "words.json")),
        ("Caption", os.path.join(ep, "work", "captions.ass")),
        ("Bundel tokoh", os.path.join(ep, "web", "toon.js")),
        ("Adegan + kamera", story),
        ("Musik + SFX", os.path.join(ep, "audio", "mix.wav")),
        ("Foto cek", os.path.join(ep, "stills")),
        ("Video jadi", os.path.join(ep, "out")),
    ]
    for label, p in files:
        print(f"  {'[ada]  ' if os.path.exists(p) else '[belum]'} {label:16s} {rel(p)}")
    print("\n--- STATUS ---")
    for n, ok in episode_status(ep):
        print(f"  {'[x]' if ok else '[ ]'} {n}")


def act_voice():
    s, ep = pick_episode()
    if not ep:
        return
    sp = os.path.join(ep, "script.txt")
    if not open(sp, encoding="utf-8").read().strip():
        print("Naskah masih kosong. Tulis naskah dulu.")
        return
    print("  1. Gratis (Edge, suara Indonesia): Ardi (pria) dan Gadis (wanita), dua-duanya dibuat")
    print("  2. ElevenLabs (berbayar): HANYA menampilkan biaya kredit, tidak membuat suara")
    v = ask("Pilih (1/2): ", "1")
    if v == "1":
        run([PY, "-m", "pip", "install", "-q", "edge-tts"])
        for name, voice in (("ardi", "id-ID-ArdiNeural"), ("gadis", "id-ID-GadisNeural")):
            run([PY, os.path.join(TOOLS, "tts_free.py"), sp, os.path.join(ep, "audio", f"voice_{name}.mp3"), "--voice", voice, "--rate", "+8%"])
        print("\nDengarkan audio/voice_ardi.mp3 dan audio/voice_gadis.mp3.")
        print("Pilih satu, lalu ganti namanya jadi audio/voice.mp3 (suara seri sebaiknya selalu sama).")
    else:
        vid = ask("Voice ID ElevenLabs: ")
        run([PY, os.path.join(TOOLS, "tts.py"), sp, os.path.join(ep, "audio", "voice.mp3"), "--voice", vid])
        print("\nIni baru biaya. Suara berbayar hanya dibuat setelah kamu setuju di chat (aturan: satu kali ambil).")


def act_timing():
    s, ep = pick_episode()
    if not ep:
        return
    a = os.path.join(ep, "audio")
    voice = os.path.join(a, "voice.mp3")
    if not os.path.exists(voice):
        print("Belum ada audio/voice.mp3. Jalankan menu 4 lalu ganti nama suara pilihanmu jadi voice.mp3.")
        return
    tight = os.path.join(a, "voice_tight.wav")
    work = os.path.join(ep, "work")
    if not run([PY, os.path.join(TOOLS, "tighten_voice.py"), voice, tight]):
        return
    if not run([PY, os.path.join(TOOLS, "timing.py"), tight, os.path.join(ep, "script.txt"), "--out", work, "--lang", "id"]):
        return
    if run([PY, os.path.join(TOOLS, "captions.py"), os.path.join(work, "words.json"), os.path.join(work, "captions.ass")]):
        print("\nSelesai. Baca ulang work/captions.ass: kata yang salah dengar diperbaiki lewat Claude (--fix).")


def act_build_cast():
    s, ep = pick_episode()
    if not ep:
        return
    cp = os.path.join(s, "cast", "cast.js")
    c = open(cp, encoding="utf-8").read()
    i = c.index("export const CAST") if "export const CAST" in c else len(c)
    parts = [open(os.path.join(ROOT, "engine", "web", "toonbase.js"), encoding="utf-8").read(),
             open(os.path.join(ROOT, "characters", "rick.js"), encoding="utf-8").read(),
             open(os.path.join(ROOT, "characters", "rick_ext.js"), encoding="utf-8").read(),
             c[:i]]
    w = os.path.join(ep, "web")
    open(os.path.join(w, "toon.js"), "w", encoding="utf-8").write("\n".join(parts))
    open(os.path.join(w, "cast_data.js"), "w", encoding="utf-8").write(
        "// AUTO-COPIED from the series cast file by MENU.bat option 6. Do not edit here: edit "
        + rel(cp).replace("\\", "/") + "\n" + c[i:])
    shutil.copy(os.path.join(SERIES, "_menu", "sheet.html"), os.path.join(w, "sheet.html"))
    print(f"Tokoh seri ({len(series_cast(s))}) dibundel ke {rel(os.path.join(w, 'toon.js'))}")
    print(f"Data tokoh untuk story.js: {rel(os.path.join(w, 'cast_data.js'))}  (import {{ CAST }} from './cast_data.js')")
    print("Jalankan lagi setiap kali cast.js seri diubah.")


def act_render(full):
    print("\nBelum tersedia untuk episode seri.")
    print("Alasannya: bagian Blender (blender/) sedang dipakai untuk render video lotere.")
    print("Setelah render itu selesai, Claude akan menyiapkan render per episode supaya")
    print("tempat dari seri yang berbeda tidak tercampur. Sementara itu, render tetap lewat Claude.")


MENU = [
    ("1", "Lihat daftar episode + statusnya", act_list),
    ("2", "Buat episode baru", act_new_episode),
    ("3", "Info episode (naskah, tokoh, tempat, lokasi file)", act_info),
    ("4", "Buat suara", act_voice),
    ("5", "Rapikan suara + timing + caption", act_timing),
    ("6", "Bangun tokoh seri untuk episode", act_build_cast),
    ("7", "Tes render (proxy) + cek QA", lambda: act_render(False)),
    ("8", "Render penuh di GPU", lambda: act_render(True)),
]


def main():
    if len(sys.argv) > 1:  # non-interactive: python menu.py 1
        dict((k, f) for k, _, f in MENU)[sys.argv[1]]()
        return
    while True:
        print("\n" + "=" * 50)
        print("  RICKSCLIPS - MENU SERI")
        print("=" * 50)
        for k, label, _ in MENU:
            print(f"  {k}. {label}")
        print("  0. Keluar")
        v = ask("\nPilih angka: ")
        if v == "0":
            return
        for k, _, f in MENU:
            if v == k:
                try:
                    f()
                except Exception as e:  # keep the menu alive, show the error
                    print(f"\n[!] Error: {e}")
                pause()
                break
        else:
            print("Angka tidak ada di menu.")


if __name__ == "__main__":
    main()
