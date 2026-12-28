"""Inti skill cari-ide-bisnis-lokasi. Stdlib saja, tanpa API key.

Semua angka katalog adalah estimasi berlabel untuk penyaringan awal,
bukan janji pendapatan.
"""
import json
import math
import os

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF_DIR = os.path.join(SKILL_DIR, "references")


def muat_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def katalog_ide():
    return muat_json(os.path.join(REF_DIR, "katalog-ide.json"))["ide"]


def katalog_13():
    data = muat_json(os.path.join(REF_DIR, "katalog-13-subagent.json"))
    peran = data["peran"]
    if len(peran) != 13:
        raise ValueError(f"Katalog subagent harus tepat 13 peran, ditemukan {len(peran)}")
    ids = [p["id"] for p in peran]
    if len(set(ids)) != 13:
        raise ValueError("ID peran subagent harus unik")
    return data


def haversine_km(lat1, lng1, lat2, lng2):
    """Jarak lingkaran besar dua koordinat dalam km."""
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def rupiah(n):
    return "Rp" + f"{int(round(n)):,}".replace(",", ".")


def dalam_radius(titik, tempat, radius_km):
    hasil = []
    for t in tempat:
        if t.get("lat") is None or t.get("lng") is None:
            continue
        d = haversine_km(titik["lat"], titik["lng"], t["lat"], t["lng"])
        if d <= radius_km:
            salin = dict(t)
            salin["jarak_km"] = round(d, 3)
            hasil.append(salin)
    return sorted(hasil, key=lambda x: x["jarak_km"])


def skor_ide(ide, masukan, jangkar_radius, pesaing_radius):
    """Skor transparan /30, enam kriteria masing-masing 0-5."""
    budget = masukan["budget_rupiah"]
    # 1 cocok budget
    if ide["modal_max"] <= budget:
        s_budget = 5
    elif ide["modal_min"] <= budget:
        rentang = max(ide["modal_max"] - ide["modal_min"], 1)
        s_budget = 3 + round(2 * (budget - ide["modal_min"]) / rentang)
    else:
        s_budget = 0
    # 2 bukti permintaan lokasi: jangkar cocok dalam radius
    cocok = [j for j in jangkar_radius if j.get("jenis") in ide["jangkar_cocok"]]
    s_minta = min(5, len(cocok) * 2) if cocok else 0
    if len(cocok) >= 2:
        s_minta = min(5, s_minta + 1)
    # 3 celah pesaing: pesaing kategori sama dalam radius
    n_pesaing = sum(1 for p in pesaing_radius if p.get("kategori_ide") == ide["id"]
                    or p.get("kategori") == ide["kategori"])
    s_celah = 5 if n_pesaing == 0 else 4 if n_pesaing == 1 else 3 if n_pesaing == 2 \
        else 2 if n_pesaing <= 4 else 1 if n_pesaing <= 7 else 0
    # 4 kecepatan pendapatan pertama
    hari = ide["kecepatan_hari"]
    s_cepat = 5 if hari <= 3 else 4 if hari <= 7 else 3 if hari <= 14 else 2 if hari <= 30 else 1 if hari <= 60 else 0
    # 5 cocok aset/waktu/tempat
    tempat = masukan.get("jenis_tempat")
    aset = set(masukan.get("aset", []))
    s_aset = 0
    if tempat and tempat in ide["tempat_cocok"]:
        s_aset += 2
    s_aset += min(2, len(aset.intersection(ide["aset_cocok"])))
    if masukan.get("waktu_jam_per_hari", 0) >= 4:
        s_aset += 1
    s_aset = min(5, s_aset)
    # 6 risiko terbalik
    s_risiko = 6 - ide["risiko"]
    rincian = {
        "cocok_budget": s_budget,
        "bukti_permintaan_lokasi": s_minta,
        "celah_pesaing": s_celah,
        "kecepatan_pendapatan_pertama": s_cepat,
        "cocok_aset_waktu": s_aset,
        "risiko_terbalik": s_risiko,
    }
    return {
        "skor_total": sum(rincian.values()),
        "rincian": rincian,
        "jangkar_cocok": [j["nama"] for j in cocok],
        "jumlah_pesaing_radius": n_pesaing,
    }


def impas(ide, hari_per_bulan=30):
    """Pembeli per hari untuk menutup biaya tetap. Aritmetika ditunjukkan."""
    margin_per_transaksi = ide["harga_rata_rata"] * ide["margin_kotor_persen"] / 100
    tetap_per_hari = ide["biaya_tetap_bulan"] / hari_per_bulan
    pembeli = tetap_per_hari / margin_per_transaksi if margin_per_transaksi else float("inf")
    return {
        "margin_per_transaksi": margin_per_transaksi,
        "biaya_tetap_per_hari": tetap_per_hari,
        "pembeli_per_hari": pembeli,
        "pembeli_per_hari_bulat": math.ceil(pembeli),
        "rumus": (f"{rupiah(ide['biaya_tetap_bulan'])}/bulan / {hari_per_bulan} hari = "
                  f"{rupiah(tetap_per_hari)}/hari; margin per transaksi {rupiah(ide['harga_rata_rata'])} "
                  f"x {ide['margin_kotor_persen']}% = {rupiah(margin_per_transaksi)}; "
                  f"impas = {rupiah(tetap_per_hari)} / {rupiah(margin_per_transaksi)} = "
                  f"{pembeli:.2f} -> {math.ceil(pembeli)} pembeli/hari"),
    }


def sensitivitas(ide):
    baris = []
    for faktor_harga in (0.9, 1.0, 1.1):
        salin = dict(ide)
        salin["harga_rata_rata"] = ide["harga_rata_rata"] * faktor_harga
        hasil = impas(salin)
        baris.append({
            "harga": salin["harga_rata_rata"],
            "pembeli_impas_per_hari": hasil["pembeli_per_hari_bulat"],
        })
    return baris


def saring(masukan):
    """Saring katalog berdasarkan budget/tempat, beri skor, urutkan."""
    titik = masukan["titik"]
    radius = masukan.get("radius_km", 1.0)
    jangkar = dalam_radius(titik, masukan.get("jangkar", []), radius)
    pesaing = dalam_radius(titik, masukan.get("pesaing", []), radius)
    pantangan = [p.lower() for p in masukan.get("pantangan", [])]
    lolos, gugur = [], []
    for ide in katalog_ide():
        alasan = []
        if ide["modal_min"] > masukan["budget_rupiah"]:
            alasan.append(f"modal minimum {rupiah(ide['modal_min'])} melebihi budget {rupiah(masukan['budget_rupiah'])}")
        tempat = masukan.get("jenis_tempat")
        if tempat and tempat not in ide["tempat_cocok"]:
            alasan.append(f"tidak cocok jenis tempat {tempat}")
        if any(p in ide["nama"].lower() or p in ide["kategori"] for p in pantangan):
            alasan.append("masuk pantangan pemilik")
        if alasan:
            gugur.append({"id": ide["id"], "nama": ide["nama"], "alasan": alasan})
            continue
        nilai = skor_ide(ide, masukan, jangkar, pesaing)
        lolos.append({"ide": ide, "nilai": nilai, "impas": impas(ide),
                      "sensitivitas": sensitivitas(ide)})
    lolos.sort(key=lambda x: (-x["nilai"]["skor_total"], x["impas"]["pembeli_per_hari"]))
    return {"jangkar_radius": jangkar, "pesaing_radius": pesaing,
            "lolos": lolos, "gugur": gugur}


TAHAP_PERAN = [
    ("tetapkan titik dan jangkar", "pencari-titik-jangkar"),
    ("petakan pesaing", "pemeta-pesaing"),
    ("baca jam ramai", "pembaca-jam-ramai"),
    ("saring budget", "penjaga-budget"),
    ("gali kandidat ide", "penggali-ide"),
    ("hitung margin dan impas", "penghitung-margin-impas"),
    ("cek sewa dan izin", "pemeriksa-sewa-izin"),
    ("nilai risiko", "penilai-risiko"),
    ("rancang uji 7 hari", "perancang-uji-7-hari"),
    ("buat peta/tautan Google Maps", "pembuat-peta-google"),
    ("serang rekomendasi", "advokat-setan"),
    ("tulis laporan bos", "penulis-laporan-bos"),
    ("jaga gerbang persetujuan", "penjaga-gerbang-bos"),
]


def rencana_riset():
    """Rencana tahap riset dirutekan ke katalog 13 peran, antre maks 3 paralel."""
    katalog = katalog_13()
    nama = {p["id"]: p["nama"] for p in katalog["peran"]}
    tahap = []
    for i, (judul, peran_id) in enumerate(TAHAP_PERAN):
        tahap.append({
            "urutan": i + 1,
            "tahap": judul,
            "peran_id": peran_id,
            "peran": nama[peran_id],
            "batch_antrean": i // katalog["maks_paralel_berat"] + 1,
        })
    return {"jumlah_peran_katalog": len(katalog["peran"]),
            "maks_paralel_berat": katalog["maks_paralel_berat"],
            "catatan": katalog["catatan"], "tahap": tahap}
