# 🇮🇩 Analisis Kemiskinan & Ekonomi Indonesia

Exploratory Data Analysis (EDA) terhadap data kemiskinan 34 provinsi di Indonesia berdasarkan data publik BPS (Badan Pusat Statistik) 2023.

## 📊 Preview Visualisasi

| Top & Bottom Provinsi | Tren Nasional 2015–2023 |
|---|---|
| ![Top Bottom](outputs/figures/01_top_bottom_provinsi.png) | ![Tren](outputs/figures/05_tren_kemiskinan_nasional.png) |

| Korelasi Faktor Ekonomi | Peta Kuadran IPM vs Kemiskinan |
|---|---|
| ![Korelasi](outputs/figures/03_korelasi_faktor_ekonomi.png) | ![Kuadran](outputs/figures/06_kuadran_ipm_kemiskinan.png) |

---

## 🔍 Pertanyaan Penelitian

1. Provinsi mana yang memiliki tingkat kemiskinan tertinggi dan terendah?
2. Apakah ada pola kemiskinan berdasarkan wilayah (pulau)?
3. Seberapa kuat korelasi antara IPM, PDRB, dan tingkat kemiskinan?
4. Bagaimana tren kemiskinan nasional dari 2015–2023?
5. Faktor apa yang paling memengaruhi kemiskinan?

---

## 💡 Temuan Utama

- **Kesenjangan regional sangat besar**: Papua (26.03%) vs Bali (4.11%) — selisih lebih dari 22%
- **IPM adalah prediktor terkuat** kemiskinan dengan korelasi negatif kuat (r ≈ -0.85)
- **COVID-19** menyebabkan lonjakan kemiskinan nasional dari 9.41% (2019) ke 10.19% (2021)
- **Maluku & Papua** secara konsisten berada di atas rata-rata nasional (9.36%)
- **Pengeluaran per kapita** dan kemiskinan berkorelasi negatif kuat (r ≈ -0.87)

---

## 📁 Struktur Project

```
kemiskinan-indonesia-eda/
│
├── data/
│   ├── raw/
│   │   ├── kemiskinan_provinsi_2023.csv    # Data 34 provinsi
│   │   └── kemiskinan_nasional_timeseries.csv  # Tren 2015–2023
│   └── processed/                          # Data hasil preprocessing
│
├── notebooks/
│   └── eda_kemiskinan_indonesia.ipynb      # Notebook utama EDA
│
├── src/
│   └── helpers.py                          # Utility functions
│
├── outputs/
│   └── figures/                            # Semua visualisasi hasil EDA
│
├── requirements.txt
└── README.md
```

---

## 🚀 Cara Menjalankan

### 1. Clone repository
```bash
git clone https://github.com/username/kemiskinan-indonesia-eda.git
cd kemiskinan-indonesia-eda
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Jalankan notebook
```bash
jupyter notebook notebooks/eda_kemiskinan_indonesia.ipynb
```

---

## 📦 Dependencies

```
pandas >= 2.0
numpy >= 1.24
matplotlib >= 3.7
seaborn >= 0.12
jupyter >= 1.0
```

---

## 🗂️ Sumber Data

| Sumber | Keterangan | Link |
|--------|-----------|------|
| BPS RI | Profil Kemiskinan Indonesia 2023 | [bps.go.id](https://www.bps.go.id) |
| Satu Data Indonesia | Open data pemerintah | [data.go.id](https://data.go.id) |
| UNDP | Human Development Index | [hdr.undp.org](https://hdr.undp.org) |

> **Catatan:** Data dalam repository ini adalah pendekatan dari data publik BPS untuk keperluan pembelajaran. Untuk analisis kebijakan, gunakan data resmi dari portal BPS.

---

## 🔭 Rencana Pengembangan

- [ ] Tambahkan analisis regresi multivariat
- [ ] Dashboard interaktif dengan Streamlit
- [ ] Peta choropleth dengan GeoPandas
- [ ] Update data 2024 saat tersedia

---

## 👤 Author

**Devin Novansyah**
- GitHub: [@devin-novansyah16](https://github.com/devin-novansyah16) 
Inspired by open data dari [BPS Indonesia](https://www.bps.go.id).

---

⭐ Jika project ini bermanfaat, jangan lupa beri bintang!
