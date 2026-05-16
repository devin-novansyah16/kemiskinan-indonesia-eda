import pandas as pd
import numpy as np

np.random.seed(42)

provinces = [
    "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Jambi",
    "Sumatera Selatan", "Bengkulu", "Lampung", "Kep. Bangka Belitung",
    "Kep. Riau", "DKI Jakarta", "Jawa Barat", "Jawa Tengah", "DI Yogyakarta",
    "Jawa Timur", "Banten", "Bali", "Nusa Tenggara Barat", "Nusa Tenggara Timur",
    "Kalimantan Barat", "Kalimantan Tengah", "Kalimantan Selatan", "Kalimantan Timur",
    "Kalimantan Utara", "Sulawesi Utara", "Sulawesi Tengah", "Sulawesi Selatan",
    "Sulawesi Tenggara", "Gorontalo", "Sulawesi Barat", "Maluku", "Maluku Utara",
    "Papua Barat", "Papua"
]

poverty_rate = [
    14.75, 8.15, 5.96, 6.95, 7.62, 12.03, 14.01, 11.11, 4.52, 5.69,
    4.21, 7.62, 10.77, 11.04, 10.35, 5.54, 4.11, 13.83, 19.96,
    6.67, 5.07, 4.62, 6.10, 6.65, 7.12, 12.26, 8.47, 11.41, 15.15,
    11.74, 17.58, 6.27, 21.52, 26.03
]

pdrb_perkapita = [
    27.5, 52.3, 38.1, 89.4, 42.6, 45.8, 28.2, 29.4, 58.7, 95.2,
    267.5, 41.2, 31.5, 28.9, 42.8, 49.6, 52.3, 19.8, 15.2,
    31.4, 44.7, 38.9, 148.6, 122.3, 43.2, 35.6, 42.1, 33.5, 25.6,
    22.4, 24.8, 38.2, 56.4, 31.2
]

ipm = [
    72.84, 72.71, 73.26, 73.52, 71.63, 70.90, 71.40, 69.69, 72.45, 75.59,
    81.65, 73.12, 72.16, 80.22, 72.75, 72.72, 77.27, 69.46, 65.90,
    67.66, 71.63, 71.84, 77.44, 72.99, 73.81, 70.28, 72.82, 72.23, 68.68,
    66.36, 69.49, 70.51, 65.89, 61.52
]

pengangguran = [
    6.03, 6.15, 5.94, 4.47, 4.48, 4.82, 3.42, 4.15, 3.92, 7.02,
    7.17, 8.31, 5.13, 3.03, 4.88, 7.97, 2.69, 3.93, 3.44,
    4.32, 2.68, 3.82, 5.71, 4.02, 7.29, 3.06, 4.33, 3.12, 4.13,
    3.15, 6.90, 4.72, 6.15, 3.26
]

pengeluaran_perkapita = [
    947, 1148, 1106, 1283, 1040, 978, 912, 946, 1231, 1516,
    2126, 1156, 1024, 1346, 1096, 1283, 1387, 856, 768,
    921, 1032, 1048, 1589, 1356, 1089, 932, 1056, 938, 847,
    824, 856, 961, 884, 742
]

pulau = [
    "Sumatera", "Sumatera", "Sumatera", "Sumatera", "Sumatera",
    "Sumatera", "Sumatera", "Sumatera", "Sumatera", "Sumatera",
    "Jawa", "Jawa", "Jawa", "Jawa", "Jawa", "Jawa",
    "Bali & Nusa Tenggara", "Bali & Nusa Tenggara", "Bali & Nusa Tenggara",
    "Kalimantan", "Kalimantan", "Kalimantan", "Kalimantan", "Kalimantan",
    "Sulawesi", "Sulawesi", "Sulawesi", "Sulawesi", "Sulawesi", "Sulawesi",
    "Maluku & Papua", "Maluku & Papua", "Maluku & Papua", "Maluku & Papua"
]

df = pd.DataFrame({
    "provinsi": provinces,
    "pulau": pulau,
    "persentase_miskin": poverty_rate,
    "pdrb_perkapita_juta": pdrb_perkapita,
    "ipm": ipm,
    "tingkat_pengangguran": pengangguran,
    "pengeluaran_perkapita_ribu": pengeluaran_perkapita
})

years = list(range(2015, 2024))
poverty_national = [11.22, 10.86, 10.64, 9.82, 9.41, 9.78, 10.19, 9.54, 9.36]
df_timeseries = pd.DataFrame({
    "tahun": years,
    "persentase_miskin_nasional": poverty_national,
    "jumlah_miskin_juta": [28.51, 27.76, 26.58, 25.67, 24.79, 26.42, 27.54, 26.16, 25.90]
})

df.to_csv("/home/claude/kemiskinan-indonesia-eda/data/raw/kemiskinan_provinsi_2023.csv", index=False)
df_timeseries.to_csv("/home/claude/kemiskinan-indonesia-eda/data/raw/kemiskinan_nasional_timeseries.csv", index=False)
print("Data generated!")
print(df.shape)
