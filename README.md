# Visbi Postik 2026: Analisis Performa Digital Marketing

**Top 7 Finalist, National Dashboard Analysis VISBI 2026**

Pipeline pembersihan data pemasaran digital (11 tabel, star schema) untuk dashboard Power BI.

## Peran saya

Saya membangun dashboard Power BI secara mandiri, mencakup halaman penjualan dan pelanggan, performa marketing, serta anggaran. Laporan lomba disusun oleh rekan tim.

## Tampilan dashboard

**Penjualan dan pelanggan**
![Penjualan](images/dashboard-1.png)

**Performa marketing**
![Marketing](images/dashboard-2.png)

**Anggaran**
![Anggaran](images/dashboard-3.png)

## Struktur

```
├── Visbi_Postik_2026.ipynb   titik masuk
├── pipeline/                 kode pembersihan dan validasi
├── data/                     CSV mentah (tidak diunggah ke repo)
├── data_cleaned/             hasil, dibuat oleh pipeline
├── images/                   tangkapan layar dashboard
└── docs/                     laporan
```

## Menjalankan

Lokal:

```bash
pip install -r requirements.txt
jupyter notebook Visbi_Postik_2026.ipynb
```

Google Colab: letakkan notebook, `pipeline/`, dan `data/` di
`MyDrive/Lomba Visbi Postik 2026/`, lalu pilih **Run all**.

## Data

| Jenis | Tabel |
|---|---|
| Fakta | `fact_marketing_daily`, `fact_orders`, `fact_web_events`, `fact_budget` |
| Dimensi | `dim_customer`, `dim_product`, `dim_campaign`, `dim_channel`, `dim_ad_content`, `dim_kol`, `dim_date` |

Pipeline juga membentuk `dim_month` dari `dim_date`.

## Tim

Raihan Mufid dan Yafi Rafsanjani Hasyim, Sains Data, UPN "Veteran" Jawa Timur.
