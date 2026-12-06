# Simulator Cukai MBDK Berjenjang

Simulator web untuk membandingkan **tarif cukai berjenjang berbasis kadar gula** dengan **tarif tunggal Rp1.500/liter** pada minuman berpemanis dalam kemasan (MBDK), baik per kemasan maupun untuk seluruh pasar.

Pendamping makalah *"Ekstensifikasi Cukai MBDK Melalui Tarif Berjenjang di Indonesia: Mendorong Reformulasi Industri, Kepatuhan, dan Keberlanjutan Fiskal"* (Sidabalok, Fadly & Dewi, 2026).

> Seluruh angka adalah ilustrasi berbasis asumsi, bukan prediksi.

## Fitur

- **Menu pilihan minuman** per kategori, dengan opsi mengatur minuman sendiri
- **Analisis per kemasan**: skala kadar gula 4 lapisan, cukai berjenjang vs tarif tunggal, simulasi reformulasi
- **Dampak pasar** (per 1 miliar liter): gula beredar, volume penjualan, penerimaan, komposisi pasar, tabel 5 skenario
- **Metodologi**: rumus, asumsi yang dapat diubah, kode Python, istilah

## Struktur

```
.
├── index.html                    # seluruh aplikasi (HTML + CSS + JavaScript, tanpa build)
├── favicon.svg
├── vercel.json                   # konfigurasi Vercel (opsional)
└── python/
    └── simulasi_cukai_mbdk.py    # simulasi Python yang mereplikasi Tabel 4 & 6 makalah
```

## Menjalankan secara lokal

Buka `index.html` langsung di browser, atau jalankan server statis:

```bash
python3 -m http.server 8000
# buka http://localhost:8000
```

Simulasi Python:

```bash
python3 python/simulasi_cukai_mbdk.py
```

## Deploy ke Vercel

1. Unggah folder ini ke repositori GitHub.
2. Di [vercel.com](https://vercel.com), pilih **Add New → Project**, lalu impor repositori tersebut.
3. Pada **Framework Preset** pilih **Other**. Kosongkan *Build Command* dan *Output Directory*.
4. Klik **Deploy**.

Setiap `git push` ke cabang utama akan memicu deploy ulang secara otomatis.

## Asumsi bawaan

| Parameter | Nilai |
|---|---|
| Tarif berjenjang tahap awal (2027), Rp/liter | 0 · 500 · 1.500 · 2.500 |
| Tarif berjenjang tahap penuh (2029), Rp/liter | 0 · 1.000 · 2.000 · 3.000 |
| Batas lapisan (g gula/100 ml) | <5 · 5–<8 · 8–<11 · ≥11 |
| Tarif tunggal | Rp1.500/liter |
| Elastisitas harga | −1,09 (Widarjono et al., 2023) |
| Harga rata-rata | Rp12.000/liter |
| Komposisi pasar awal | 10 · 20 · 35 · 35 % |
| Komposisi setelah reformulasi | 45 · 25 · 20 · 10 % (acuan Scarborough et al., 2020) |

Enam profil minuman berasal dari Tabel 4 makalah; empat profil lainnya (teh susu, susu kotak berperisa, minuman energi, air rasa buah rendah gula) adalah profil ilustratif tambahan.

## Sumber

- Sidabalok, H. D., Fadly, K., & Dewi, N. K. (2026). *Ekstensifikasi Cukai MBDK Melalui Tarif Berjenjang di Indonesia.*
- Widarjono, A., et al. (2023). Taxing sugar sweetened beverages in Indonesia: Projections of demand change and fiscal revenue. *PLOS ONE, 18*(12). https://doi.org/10.1371/journal.pone.0293913
- Scarborough, P., et al. (2020). Impact of the announcement and implementation of the UK Soft Drinks Industry Levy. *PLOS Medicine, 17*(2).
