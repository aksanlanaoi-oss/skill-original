"""Pustaka bersama skill 1000-gaya-animasi.

Katalog dibangun sistematis: 25 keluarga x 8 palet x 5 gerakan = 1000 gaya unik.
Dua entri pertama diganti gaya bernama hasil clone malam 2026-12-27/28.
Hanya konsep gaya yang dipelajari dari referensi; semua entri orisinal.
"""
import json
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = SKILL_DIR / "assets" / "katalog-1000-gaya.json"

# (keluarga, deskripsi, cocok untuk topik)
FAMILIES = [
    ("kinetic-hitam", "Judul raksasa di latar hitam, kata menghantam berirama", "hook, opini, promosi"),
    ("panel-teknis", "Panel diagram gelap, kabel dan chip komponen bernomor", "teknologi, server, tutorial"),
    ("whiteboard", "Papan tulis putih, coretan spidol dan panah tangan", "edukasi, penjelasan konsep"),
    ("swiss-poster", "Tipografi grotesk raksasa di grid poster Swiss", "pengumuman, acara, manifesto"),
    ("riso-cetak", "Cetakan risograph dua warna, halftone, misregistrasi", "seni, budaya, zine"),
    ("komik-pop", "Panel komik pop-art, balon kata, ledakan warna", "hiburan, cerita, humor"),
    ("pixel-retro", "Pixel art 8-bit, layar game retro", "game, nostalgia, teknologi lama"),
    ("isometrik", "Dunia isometrik mini, bangunan dan tokoh kecil", "bisnis, kota, sistem"),
    ("blueprint", "Cetak biru teknis, garis putih di biru, ukuran dan label", "teknik, arsitektur, produk"),
    ("kolase-kertas", "Kolase kertas sobek, foto dan huruf potongan", "sejarah, dokumenter, opini"),
    ("peta-animasi", "Peta bergerak, rute digambar, penanda lokasi", "perjalanan, geografi, berita"),
    ("data-viz", "Grafik batang dan garis yang tumbuh, angka berputar", "data, keuangan, statistik"),
    ("manim-matematika", "Diagram matematika presisi ala papan kapur gelap", "matematika, sains, rumus"),
    ("neon-cyber", "Neon menyala di gelap, glitch dan garis scan", "teknologi, musik elektronik, game"),
    ("pastel-lembut", "Pastel lembut, bentuk membulat, gerak melayang", "anak, kesehatan, gaya hidup"),
    ("cat-air", "Sapuan cat air, tepi basah, warna merembes", "puisi, alam, perasaan"),
    ("tinta-wash", "Tinta hitam wash, ruang kosong besar, satu aksen merah", "filosofi, sejarah, sastra"),
    ("wayang-siluet", "Siluet hitam di layar terang, gerak bayangan", "budaya, cerita rakyat, sejarah"),
    ("rubber-hose", "Kartun karet klasik 1930-an, gerak memantul", "hiburan, anak, nostalgia"),
    ("manga-panel", "Panel manga, garis kecepatan, efek suara besar", "cerita, aksi, hiburan"),
    ("trailer-film", "Trailer sinematik, huruf emas, asap dan cahaya", "film, acara besar, peluncuran"),
    ("chat-story", "Gelembung chat muncul bergantian seperti percakapan", "cerita, drama, testimoni"),
    ("dashboard-ui", "Antarmuka aplikasi, kartu dan tombol meluncur masuk", "aplikasi, produk digital, tutorial"),
    ("poster-warna", "Blok warna solid berganti tiap ketukan", "musik, acara, promosi"),
    ("minimalis-editorial", "Editorial mewah, serif besar, garis rambut tipis", "bisnis, kemewahan, opini"),
]

# (nama palet, latar, utama, aksen, teks)
PALETTES = [
    ("hitam-kuning", "#000000", "#F5B700", "#FFFFFF", "#FFFFFF"),
    ("biru-gelap-oranye", "#041226", "#FF7A00", "#AADC00", "#FFFFFF"),
    ("putih-merah", "#FFFFFF", "#E63946", "#1D3557", "#1D3557"),
    ("krem-hijau", "#F4F1DE", "#3D405B", "#81B29A", "#3D405B"),
    ("ungu-neon", "#12002F", "#FF2E97", "#00E5FF", "#FFFFFF"),
    ("cokelat-emas", "#1E130A", "#D4A017", "#F5E6C8", "#F5E6C8"),
    ("abu-biru", "#101418", "#4CC9F0", "#F72585", "#FFFFFF"),
    ("hijau-daun", "#0B2E1F", "#95D5B2", "#FFD166", "#FFFFFF"),
]

MOTIONS = [
    ("hantam", "kata menghantam masuk dengan skala besar lalu menetap"),
    ("meluncur", "elemen meluncur dari tepi dengan easing keluar"),
    ("memantul", "elemen jatuh dan memantul elastis"),
    ("memudar-zoom", "elemen memudar sambil membesar perlahan"),
    ("berputar-masuk", "elemen berputar masuk dari sudut kecil"),
]

FONTS = ["sans-tebal", "serif-display", "grotesk", "mono-teknis", "rounded"]
TRANSITIONS = ["potong-keras", "crossfade-cepat", "geser-panel", "zoom-through", "dip-warna"]
CAPTIONS = ["karaoke-sorot", "kata-per-kata", "baris-bawah", "tanpa-caption", "sorot-garis"]


def build_catalog():
    styles = []
    n = 0
    for fi, (fam, desc, topic) in enumerate(FAMILIES):
        for pi, (pal, bg, main, accent, text) in enumerate(PALETTES):
            for mi, (motion, motion_desc) in enumerate(MOTIONS):
                n += 1
                styles.append({
                    "id": f"gaya-{n:04d}",
                    "nama": f"{fam} {pal} {motion}",
                    "keluarga": fam,
                    "deskripsi": desc,
                    "palet": {"nama": pal, "latar": bg, "utama": main, "aksen": accent, "teks": text},
                    "font": FONTS[(fi + pi + mi) % len(FONTS)],
                    "gerakan_masuk": motion,
                    "gerakan_deskripsi": motion_desc,
                    "transisi": TRANSITIONS[(fi * 2 + pi + mi) % len(TRANSITIONS)],
                    "gaya_caption": CAPTIONS[(fi + pi * 2 + mi) % len(CAPTIONS)],
                    "cocok_untuk": topic,
                })
    # Dua gaya bernama hasil clone malam ini menggantikan dua entri pertama.
    styles[0].update({
        "nama": "kinetic hitam-kuning maskot caption karaoke",
        "keluarga": "kinetic-hitam",
        "deskripsi": "Latar hitam, judul besar kuning-putih, maskot orisinal kecil di pojok, kartu tokoh dengan gelombang suara menyala bergantian, langkah bernomor, caption karaoke kata-per-kata sorotan kuning",
        "palet": {"nama": "hitam-kuning", "latar": "#000000", "utama": "#F5B700", "aksen": "#FFFFFF", "teks": "#FFFFFF"},
        "font": "serif-display", "gerakan_masuk": "hantam",
        "transisi": "potong-keras", "gaya_caption": "karaoke-sorot",
        "cocok_untuk": "edukasi kreator, hook, promosi, penjelasan suara tokoh",
    })
    styles[1].update({
        "nama": "panel biru gelap komponen caption oranye",
        "keluarga": "panel-teknis",
        "deskripsi": "Latar biru gelap bertitik, label oranye, angka komponen besar samar, panel diagram kabel dengan titik data berjalan, chip layanan berwarna, caption karaoke sorotan oranye di kotak bawah",
        "palet": {"nama": "biru-gelap-oranye", "latar": "#041226", "utama": "#FF7A00", "aksen": "#AADC00", "teks": "#FFFFFF"},
        "font": "sans-tebal", "gerakan_masuk": "meluncur",
        "transisi": "geser-panel", "gaya_caption": "karaoke-sorot",
        "cocok_untuk": "teknologi, server, homeserver, tutorial komponen",
    })
    return styles


def load_catalog(path=None):
    p = Path(path) if path else CATALOG_PATH
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return build_catalog()


def search(styles, query="", family="", topic=""):
    q, fam, top = query.lower(), family.lower(), topic.lower()
    out = []
    for s in styles:
        hay = json.dumps(s, ensure_ascii=False).lower()
        if q and q not in hay:
            continue
        if fam and fam not in s["keluarga"].lower():
            continue
        if top and top not in s["cocok_untuk"].lower():
            continue
        out.append(s)
    return out
