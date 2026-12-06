"""
Simulasi Ilustratif Cukai MBDK Berjenjang vs Tarif Tunggal
==========================================================
Mereplikasi Tabel 4 (tingkat produk) dan Tabel 6 (tingkat agregat) dalam makalah
"Ekstensifikasi Cukai MBDK Melalui Tarif Berjenjang di Indonesia" (Sidabalok dkk., 2026).

Catatan: seluruh angka adalah ILUSTRASI berbasis asumsi, bukan prediksi.
Jalankan:  python simulasi_cukai_mbdk.py
"""

# ---------------------------------------------------------------------------
# 1. PARAMETER & ASUMSI
# ---------------------------------------------------------------------------
ELASTISITAS = -1.09        # elastisitas harga sendiri MBDK (Widarjono et al., 2023)
HARGA_PER_LITER = 12_000   # harga rata-rata MBDK (Rp/liter)
VOLUME_DASAR = 1_000_000_000  # 1 miliar liter (hasil dapat diskalakan)
TARIF_TUNGGAL = 1_500      # opsi tarif tunggal (Rp/liter)

# Batas lapisan (g gula / 100 ml) dan tarif (Rp/liter)
TIER_BATAS = [5, 8, 11]                     # <5 = Tier 0; 5-<8 = Tier 1; 8-<11 = Tier 2; >=11 = Tier 3
TARIF_AWAL = {0: 0, 1: 500, 2: 1_500, 3: 2_500}
TARIF_PENUH = {0: 0, 1: 1_000, 2: 2_000, 3: 3_000}

# Komposisi pasar per tier & kadar gula titik tengah (g/100 ml)
KADAR_TITIK_TENGAH = {0: 3.5, 1: 6.5, 2: 9.5, 3: 12.5}
PANGSA_AWAL = {0: 0.10, 1: 0.20, 2: 0.35, 3: 0.35}        # sebelum reformulasi
PANGSA_REFORMULASI = {0: 0.45, 1: 0.25, 2: 0.20, 3: 0.10}  # setelah reformulasi (acuan Inggris)


# ---------------------------------------------------------------------------
# 2. FUNGSI DASAR
# ---------------------------------------------------------------------------
def tentukan_tier(gula_per_100ml: float) -> int:
    """Kembalikan nomor tier berdasarkan kadar gula (g/100 ml)."""
    if gula_per_100ml < TIER_BATAS[0]:
        return 0
    if gula_per_100ml < TIER_BATAS[1]:
        return 1
    if gula_per_100ml < TIER_BATAS[2]:
        return 2
    return 3


def cukai_per_kemasan(volume_ml: float, tarif_per_liter: float) -> float:
    """Cukai per kemasan = tarif (Rp/liter) x volume (liter)."""
    return tarif_per_liter * volume_ml / 1_000


def perubahan_volume(tarif_per_liter: float) -> float:
    """Respons permintaan: dQ/Q = elastisitas x (t / P), dengan pass-through 100%."""
    return ELASTISITAS * (tarif_per_liter / HARGA_PER_LITER)


# ---------------------------------------------------------------------------
# 3. TINGKAT PRODUK (Tabel 4)
# ---------------------------------------------------------------------------
PRODUK = [
    # nama, volume (ml), gula (g/100ml), harga (Rp)
    ("Teh kemasan",               350, 10.0, 4_000),
    ("Minuman berkarbonasi",      390, 10.5, 6_500),
    ("Kopi susu siap minum",      220, 12.0, 6_000),
    ("Minuman isotonik",          500,  6.0, 6_500),
    ("Sari buah + tambahan gula", 250, 12.0, 4_000),
    ("Teh rendah gula",           350,  4.0, 4_500),
]


def simulasi_produk():
    hasil = []
    for nama, vol, gula, harga in PRODUK:
        tier = tentukan_tier(gula)
        tunggal = cukai_per_kemasan(vol, TARIF_TUNGGAL)
        awal = cukai_per_kemasan(vol, TARIF_AWAL[tier])
        penuh = cukai_per_kemasan(vol, TARIF_PENUH[tier])
        hasil.append({
            "produk": nama, "volume_ml": vol, "gula": gula, "harga": harga, "tier": tier,
            "tunggal": tunggal, "tunggal_pct": tunggal / harga * 100,
            "awal": awal, "penuh": penuh, "penuh_pct": penuh / harga * 100,
        })
    return hasil


# ---------------------------------------------------------------------------
# 4. TINGKAT AGREGAT (Tabel 6)
# ---------------------------------------------------------------------------
def gula_beredar_ton(volume_per_tier: dict) -> float:
    """Gula (ton) = sum(Q_i liter x s_i g/100ml x 10 g/L per g/100ml) / 1e6."""
    return sum(volume_per_tier[i] * KADAR_TITIK_TENGAH[i] * 10 for i in volume_per_tier) / 1e6


def simulasi_agregat(nama, tarif_per_tier, pangsa):
    """Hitung volume setelah respons, penerimaan, dan gula beredar."""
    q_sesudah = {}
    for i, s in pangsa.items():
        q0 = VOLUME_DASAR * s
        q_sesudah[i] = q0 * (1 + perubahan_volume(tarif_per_tier[i]))
    penerimaan = sum(q_sesudah[i] * tarif_per_tier[i] for i in q_sesudah)
    vol_total = sum(q_sesudah.values())
    return {
        "skenario": nama,
        "penerimaan_triliun": penerimaan / 1e12,
        "d_volume_pct": (vol_total / VOLUME_DASAR - 1) * 100,
        "gula_ton": gula_beredar_ton(q_sesudah),
    }


def jalankan_skenario():
    nol = {i: 0 for i in range(4)}
    tunggal = {i: TARIF_TUNGGAL for i in range(4)}
    skenario = [
        ("Tanpa cukai (dasar)",                       nol,         PANGSA_AWAL),
        ("Tarif tunggal Rp1.500/liter",               tunggal,     PANGSA_AWAL),
        ("Berjenjang tahap awal, tanpa reformulasi",  TARIF_AWAL,  PANGSA_AWAL),
        ("Berjenjang tahap awal, dengan reformulasi", TARIF_AWAL,  PANGSA_REFORMULASI),
        ("Berjenjang tahap penuh, tanpa reformulasi", TARIF_PENUH, PANGSA_AWAL),
        ("Berjenjang tahap penuh, dengan reformulasi", TARIF_PENUH, PANGSA_REFORMULASI),
    ]
    hasil = [simulasi_agregat(*s) for s in skenario]
    gula_dasar = hasil[0]["gula_ton"]
    for h in hasil:
        h["d_gula_pct"] = (h["gula_ton"] / gula_dasar - 1) * 100
    return hasil


# ---------------------------------------------------------------------------
# 5. CETAK HASIL
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=== TINGKAT PRODUK (per kemasan) ===")
    print(f"{'Produk':28}{'Tier':>5}{'Tunggal':>10}{'%':>7}{'Awal':>8}{'Penuh':>8}{'%':>7}")
    for r in simulasi_produk():
        print(f"{r['produk']:28}{r['tier']:>5}{r['tunggal']:>10,.0f}{r['tunggal_pct']:>6.1f}%"
              f"{r['awal']:>8,.0f}{r['penuh']:>8,.0f}{r['penuh_pct']:>6.1f}%")

    print("\n=== TINGKAT AGREGAT (per 1 miliar liter) ===")
    print(f"{'Skenario':45}{'Rp T':>7}{'dVol':>9}{'dGula':>9}")
    for h in jalankan_skenario():
        print(f"{h['skenario']:45}{h['penerimaan_triliun']:>7.2f}"
              f"{h['d_volume_pct']:>8.1f}%{h['d_gula_pct']:>8.1f}%")
