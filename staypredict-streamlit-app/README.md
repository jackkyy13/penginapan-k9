# Stay Predict — Dashboard Streamlit (Kelompok 9)

Dashboard penginapan **Stay Predict** — Pengantar Sains Data STA1381, IPB University.
Desain halaman dipotong persis dari `dashboard_staypredict_final.html`: hero, kartu KPI,
grafik SVG, filter interaktif, dan form **Prediksi Nama Hotel** semuanya identik.

## Struktur

```
staypredict-streamlit-app/
├── app.py                # entry point Streamlit (main file untuk deploy)
├── dashboard_assets.py   # HTML utuh dashboard (FULL_HTML) — sumber tampilan app
├── requirements.txt
└── README.md
```

## Jalankan lokal / di Colab

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy ke Streamlit Community Cloud

1. Push seluruh folder ini ke repositori GitHub (mis. `staypredict-streamlit`).
2. Buka [share.streamlit.io](https://share.streamlit.io) → **New app** → pilih repo &
   branch `main`, Main file path: `app.py` → **Deploy**.
3. Selesai — tiap push ke `main` otomatis di-deploy ulang.
