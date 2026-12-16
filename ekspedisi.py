import time
import pandas as pd

# ==========================================
# 1. DATASET SIMULASI PAKET EKSPEDISI
# ==========================================
# Kapasitas maksimal armada truk ekspedisi (dalam kg)
KAPASITAS_TRUK = 100 

# Data: ID Paket, Nama Barang, Berat (kg), Ongkir/Profit (Rp), Prioritas
data_paket = [
    {"id": "PKT-01", "nama": "Elektronik (Laptop)", "berat": 15, "profit": 250000},
    {"id": "PKT-02", "nama": "Pakaian Bal", "berat": 30, "profit": 180000},
    {"id": "PKT-03", "nama": "Sparepart Motor", "berat": 25, "profit": 210000},
    {"id": "PKT-04", "nama": "Dokumen Kilat", "berat": 2,  "profit": 120000},
    {"id": "PKT-05", "nama": "Alat Kesehatan", "berat": 10, "profit": 300000},
    {"id": "PKT-06", "nama": "Makanan Kering", "berat": 20, "profit": 150000},
    {"id": "PKT-07", "nama": "Kosmetik Box", "berat": 8,  "profit": 190000},
    {"id": "PKT-08", "nama": "Buku Pelajaran", "berat": 35, "profit": 140000},
    {"id": "PKT-09", "nama": "Aksesoris HP", "berat": 5,  "profit": 160000},
    {"id": "PKT-10", "nama": "Sepatu Kardus", "berat": 18, "profit": 170000},
    {"id": "PKT-11", "nama": "Mesin Kopi", "berat": 22, "profit": 280000},
    {"id": "PKT-12", "nama": "Pupuk Kemasan", "berat": 40, "profit": 130000},
    {"id": "PKT-13", "nama": "Mainan Anak", "berat": 12, "profit": 110000},
    {"id": "PKT-14", "nama": "Kamera DSLR", "berat": 4,  "profit": 240000},
    {"id": "PKT-15", "nama": "Perabot Plastik", "berat": 28, "profit": 165000},
]

# Hitung rasio profit per kg untuk kebutuhan Greedy by Density
for item in data_paket:
    item["rasio"] = round(item["profit"] / item["berat"], 2)


# ==========================================
# 2. ALGORITMA GREEDY (0/1 KNAPSACK)
# ==========================================
def greedy_knapsack(items, kapasitas, strategi="rasio"):
    """
    Strategi yang tersedia:
    - 'profit' : Memilih barang dengan ongkir/profit tertinggi lebih dulu.
    - 'berat'  : Memilih barang dengan berat paling ringan lebih dulu.
    - 'rasio'  : Memilih barang dengan rasio (profit/berat) tertinggi lebih dulu.
    """
    start_time = time.perf_counter()
    
    # Sorting berdasarkan strategi yang dipilih
    if strategi == "profit":
        sorted_items = sorted(items, key=lambda x: x["profit"], reverse=True)
    elif strategi == "berat":
        sorted_items = sorted(items, key=lambda x: x["berat"], reverse=False)
    elif strategi == "rasio":
        sorted_items = sorted(items, key=lambda x: x["rasio"], reverse=True)
    else:
        raise ValueError("Strategi tidak valid!")

    total_berat = 0
    total_profit = 0
    paket_terpilih = []

    for item in sorted_items:
        if total_berat + item["berat"] <= kapasitas:
            paket_terpilih.append(item)
            total_berat += item["berat"]
            total_profit += item["profit"]

    exec_time = (time.perf_counter() - start_time) * 1000 # dalam milidetik (ms)
    return paket_terpilih, total_berat, total_profit, exec_time


# ==========================================
# 3. ALGORITMA DYNAMIC PROGRAMMING (EXACT)
# ==========================================
# Digunakan sebagai pembanding (ground truth) untuk mengukur akurasi Greedy
def dp_knapsack(items, kapasitas):
    start_time = time.perf_counter()
    n = len(items)
    
    # Membuat tabel DP ukuran (n+1) x (kapasitas+1)
    dp = [[0 for _ in range(kapasitas + 1)] for _ in range(n + 1)]

    # Mengisi tabel DP
    for i in range(1, n + 1):
        berat_i = items[i - 1]["berat"]
        profit_i = items[i - 1]["profit"]
        for w in range(1, kapasitas + 1):
            if berat_i <= w:
                dp[i][w] = max(profit_i + dp[i - 1][w - berat_i], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtracking untuk mengetahui paket mana saja yang terpilih
    total_profit = dp[n][kapasitas]
    w = kapasitas
    paket_terpilih = []
    total_berat = 0

    for i in range(n, 0, -1):
        if total_profit <= 0:
            break
        if total_profit == dp[i - 1][w]:
            continue
        else:
            item = items[i - 1]
            paket_terpilih.append(item)
            total_berat += item["berat"]
            total_profit -= item["profit"]
            w -= item["berat"]

    exec_time = (time.perf_counter() - start_time) * 1000 # dalam milidetik (ms)
    return paket_terpilih[::-1], total_berat, dp[n][kapasitas], exec_time


# ==========================================
# 4. EKSEKUSI & EVALUASI HASIL
# ==========================================
if __name__ == "__main__":
    print(f"=== SIMULASI ALOKASI MUATAN EKSPEDISI (Kapasitas Max: {KAPASITAS_TRUK} kg) ===\n")
    
    # Tampilkan Dataset Awal
    df_awal = pd.DataFrame(data_paket)
    print("Daftar Paket Tersedia:")
    print(df_awal.to_string(index=False))
    print("\n" + "="*70 + "\n")

    # Jalankan semua metode
    metode_list = [
        ("Greedy by Profit", greedy_knapsack(data_paket, KAPASITAS_TRUK, "profit")),
        ("Greedy by Weight", greedy_knapsack(data_paket, KAPASITAS_TRUK, "berat")),
        ("Greedy by Density (Rasio)", greedy_knapsack(data_paket, KAPASITAS_TRUK, "rasio")),
        ("Dynamic Programming (Optimal)", dp_knapsack(data_paket, KAPASITAS_TRUK))
    ]

    ringkasan_hasil = []
    profit_optimal = metode_list[-1][1][2] # Ambil profit DP sebagai acuan 100%

    for nama_metode, (terpilih, berat, profit, waktu) in metode_list:
        akurasi = (profit / profit_optimal) * 100
        id_terpilih = [p["id"] for p in terpilih]
        
        ringkasan_hasil.append({
            "Algoritma": nama_metode,
            "Jml Paket": len(terpilih),
            "Total Berat (kg)": berat,
            "Total Profit (Rp)": f"Rp {profit:,}",
            "Optimalitas (%)": f"{akurasi:.2f}%",
            "Waktu (ms)": f"{waktu:.4f}"
        })
        
        print(f"--- {nama_metode} ---")
        print(f"Paket Terangkut : {', '.join(id_terpilih)}")
        print(f"Total Berat     : {berat}/{KAPASITAS_TRUK} kg | Total Profit: Rp {profit:,}\n")

    print("=== TABEL PERBANDINGAN PERFORMA (UNTUK ARTIKEL ILMIAH) ===")
    df_hasil = pd.DataFrame(ringkasan_hasil)
    print(df_hasil.to_string(index=False))