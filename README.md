# Optimasi Muatan Ekspedisi: Greedy vs Dynamic Programming (0/1 Knapsack)

Final project tim (Kelompok 4, Kelas C) mata kuliah Desain & Analisis Algoritma, Informatika UNS.
Artikel: *Analisis Perbandingan Algoritma Greedy dan Dynamic Programming pada Penyelesaian 0/1 Knapsack Problem untuk Optimasi Muatan Ekspedisi*.

## Isi repositori

| File | Keterangan |
|---|---|
| `ekspedisi.py` | Greedy (profit, berat, rasio) dan Dynamic Programming pada 15 paket sampel (kerja tim) |
| `ekspedisi_skala_besar.py` | Generator dataset sintetis dan pengujian n = 50 dan n = 200 (kerja tim) |
| `bnb_knapsack.py` | Branch and Bound (least cost) untuk Soal 4 Case Method DAA 2026 (kerja individu, L0125011) |

## Cara menjalankan

```
pip install pandas
python ekspedisi.py
python ekspedisi_skala_besar.py
python bnb_knapsack.py
```

Letakkan ketiga file dalam satu folder, karena `bnb_knapsack.py` mengimpor `ekspedisi.py`.

## Kontribusi Febi Febrian Fahrani (L0125011)

Pada artikel tim, saya mengerjakan:
- Abstrak (Bahasa Indonesia dan Inggris)
- Pendahuluan / latar belakang
- Landasan teori

Pada ujian Case Method DAA 2026 (Soal 4, individu), saya mengerjakan sendiri:
- Formulasi 0/1 Knapsack dalam paradigma Branch and Bound
- Implementasi `bnb_knapsack.py`
- Penyelesaian manual instansi n = 6 dan perbandingannya dengan Greedy dan DP

Kode `ekspedisi.py` dan `ekspedisi_skala_besar.py` serta bagian artikel lainnya merupakan hasil kerja tim. Rincian lengkap dapat ditelusuri melalui riwayat commit (`git log`).
