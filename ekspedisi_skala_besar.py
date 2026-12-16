import random
import time
import pandas as pd

# ==========================================
# 1. GENERATOR DATASET DUMMY (REPRODUCIBLE)
# ==========================================
def generate_dataset_ekspedisi(jumlah_paket, seed=42):
    """
    Menghasilkan dataset paket ekspedisi yang konsisten setiap kali dijalankan.
    seed=42 menjaga agar angka acak tetap sama setiap kali fungsi ini dipanggil.
    """
    random.seed(seed)
    
    kategori_barang = [
        ("Elektronik", (2, 15), (150000, 450000)),
        ("Pakaian & Tekstil", (5, 35), (80000, 220000)),
        ("Sparepart Otomotif", (10, 45), (120000, 350000)),
        ("Dokumen & Aksesoris", (1, 5), (50000, 180000)),
        ("Alat Kesehatan", (3, 20), (200000, 500000)),
        ("Makanan Kering", (5, 25), (70000, 160000)),
        ("Kosmetik & Perawatan", (2, 12), (100000, 280000)),
        ("Perabot & Bahan Baku", (15, 50), (90000, 250000)),
    ]
    
    dataset = []
    for i in range(1, jumlah_paket + 1):
        kat, (min_w, max_w), (min_p, max_p) = random.choice(kategori_barang)
        
        berat = random.randint(min_w, max_w)
        # Pembulatan profit ke kelipatan Rp 5.000 agar realistis
        profit = random.randrange(min_p, max_p + 1, 5000)
        rasio = round(profit / berat, 2)
        
        dataset.append({
            "id": f"PKT-{i:03d}",
            "nama": f"{kat} #{i}",
            "berat": berat,
            "profit": profit,
            "rasio": rasio
        })
        
    return dataset

# ==========================================
# 2. ALGORITMA GREEDY & DYNAMIC PROGRAMMING
# ==========================================
def greedy_knapsack(items, kapasitas, strategi="rasio"):
    start_time = time.perf_counter()
    
    if strategi == "profit":
        sorted_items = sorted(items, key=lambda x: x["profit"], reverse=True)
    elif strategi == "berat":
        sorted_items = sorted(items, key=lambda x: x["berat"], reverse=False)
    elif strategi == "rasio":
        sorted_items = sorted(items, key=lambda x: x["rasio"], reverse=True)

    total_berat = 0
    total_profit = 0
    jumlah_terpilih = 0

    for item in sorted_items:
        if total_berat + item["berat"] <= kapasitas:
            jumlah_terpilih += 1
            total_berat += item["berat"]
            total_profit += item["profit"]

    exec_time = (time.perf_counter() - start_time) * 1000 # ms
    return jumlah_terpilih, total_berat, total_profit, exec_time

def dp_knapsack(items, kapasitas):
    start_time = time.perf_counter()
    n = len(items)
    
    # Optimasi ruang 1D DP agar lebih cepat dan hemat memori untuk W besar
    dp = [0] * (kapasitas + 1)
    keep = [[False] * (kapasitas + 1) for _ in range(n)]

    for i in range(n):
        w_i = items[i]["berat"]
        v_i = items[i]["profit"]
        for w in range(kapasitas, w_i - 1, -1):
            if dp[w - w_i] + v_i > dp[w]:
                dp[w] = dp[w - w_i] + v_i
                keep[i][w] = True

    # Hitung total berat dan jumlah item terpilih
    w = kapasitas
    total_berat = 0
    jumlah_terpilih = 0
    for i in range(n - 1, -1, -1):
        if keep[i][w]:
            jumlah_terpilih += 1
            total_berat += items[i]["berat"]
            w -= items[i]["berat"]

    exec_time = (time.perf_counter() - start_time) * 1000 # ms
    return jumlah_terpilih, total_berat, dp[kapasitas], exec_time

# ==========================================
# 3. FUNGSI EKSEKUSI SKENARIO PENGUJIAN
# ==========================================
def jalankan_skenario(nama_skenario, n_paket, kapasitas_truk, file_csv):
    print(f"\n{'='*75}")
    print(f"SKENARIO: {nama_skenario} (N = {n_paket} Paket | Kapasitas = {kapasitas_truk} kg)")
    print(f"{'='*75}")
    
    # Generate dataset dummy paket ekspedisi
    data = generate_dataset_ekspedisi(n_paket, seed=42)
    df_data = pd.DataFrame(data)

    # Jalankan 4 algoritma
    hasil_dp = dp_knapsack(data, kapasitas_truk)
    profit_optimal = hasil_dp[2]

    daftar_uji = [
        ("Greedy by Profit", greedy_knapsack(data, kapasitas_truk, "profit")),
        ("Greedy by Weight", greedy_knapsack(data, kapasitas_truk, "berat")),
        ("Greedy by Density (Rasio)", greedy_knapsack(data, kapasitas_truk, "rasio")),
        ("Dynamic Programming (Optimal)", hasil_dp)
    ]

    tabel_hasil = []
    for nama, (jml, berat, profit, waktu) in daftar_uji:
        optimalitas = (profit / profit_optimal) * 100
        utilisasi_kapasitas = (berat / kapasitas_truk) * 100
        tabel_hasil.append({
            "Algoritma": nama,
            "Paket Terangkut": f"{jml}/{n_paket}",
            "Berat (kg)": f"{berat} ({utilisasi_kapasitas:.1f}%)",
            "Total Profit (Rp)": f"Rp {profit:,}",
            "Optimalitas": f"{optimalitas:.2f}%",
            "Waktu (ms)": f"{waktu:.4f}"
        })

    df_hasil = pd.DataFrame(tabel_hasil)
    print(df_hasil.to_string(index=False))

# ==========================================
# 4. MAIN PROGRAM (N=50 DAN N=200)
# ==========================================
if __name__ == "__main__":
    # Skenario 2: Skala Menengah (Truk Engkel / CDE kapasitas 300 kg)
    jalankan_skenario(
        nama_skenario="PENGUJIAN SKALA MENENGAH",
        n_paket=50,
        kapasitas_truk=100,
        file_csv="dataset_50_paket.csv"
    )

    # Skenario 3: Skala Besar (Truk CDD / Fuso kapasitas 1000 kg)
    jalankan_skenario(
        nama_skenario="PENGUJIAN SKALA BESAR",
        n_paket=200,
        kapasitas_truk=100,
        file_csv="dataset_200_paket.csv"
    )