"""Soal 4 CM DAA 2026 - Branch and Bound (least cost) untuk 0/1 Knapsack muatan ekspedisi.
Jalankan di folder yang sama dengan ekspedisi.py (kode tim)."""
import heapq
from fractions import Fraction
from ekspedisi import data_paket, greedy_knapsack, dp_knapsack

W = 100
ID_UJI = ["PKT-01", "PKT-02", "PKT-03", "PKT-05", "PKT-06", "PKT-14"]  # instansi n = 6


def c_hat(items, k, w, p):
    """Batas atas: sisa kapasitas diisi fractional knapsack (item sudah urut rasio menurun).
    Dalam bentuk minimisasi, c^ = -batas atas."""
    ub, sisa = Fraction(p), W - w
    for it in items[k:]:
        if it["berat"] <= sisa:
            sisa -= it["berat"]; ub += it["profit"]
        else:
            ub += Fraction(it["profit"] * sisa, it["berat"]); break
    return ub


def bnb_knapsack(items, verbose=False):
    items = sorted(items, key=lambda x: x["profit"] / x["berat"], reverse=True)
    n = len(items)
    node = {1: (0, 0, 0, c_hat(items, 0, 0, 0), None, None)}  # level, berat, profit, UB, induk, x
    hidup = [(-node[1][3], 1)]
    dibangkitkan, diekspansi = 1, 0
    while hidup:
        _, e = heapq.heappop(hidup)            # least cost; seri -> nomor simpul terkecil
        k, w, p, ub, _, _ = node[e]
        diekspansi += 1
        if verbose: print(f"simpul-E {e}: level {k}, berat {w}, profit {p:,}, UB {float(ub):,.0f}")
        if k == n:                             # daun terpilih sebagai simpul-E -> optimum
            pilih, c = [], e
            while node[c][4]:
                if node[c][5]: pilih.append(items[node[c][0] - 1]["id"])
                c = node[c][4]
            return p, w, sorted(pilih), dibangkitkan, diekspansi
        for x in (1, 0):                       # fungsi pembangkit: x_k = 1 lalu 0
            nw, np_ = w + x * items[k]["berat"], p + x * items[k]["profit"]
            if nw > W:                         # fungsi pembatas: kapasitas terlampaui
                continue
            dibangkitkan += 1
            node[dibangkitkan] = (k + 1, nw, np_, c_hat(items, k + 1, nw, np_), e, x)
            heapq.heappush(hidup, (-node[dibangkitkan][3], dibangkitkan))
            if verbose: print(f"   simpul {dibangkitkan}: {items[k]['id']} x={x}, UB {float(node[dibangkitkan][3]):,.0f}")


if __name__ == "__main__":
    data = [d for d in data_paket if d["id"] in ID_UJI]
    n = len(data)
    p, w, pilih, gen, eks = bnb_knapsack(data, verbose=True)
    g = greedy_knapsack(data, W, "rasio"); d = dp_knapsack(data, W)
    print(f"\nB&B   : {pilih}, {w} kg, Rp {p:,} | dibangkitkan {gen}, diekspansi {eks} (ruang penuh {2**(n+1)-1})")
    print(f"DP    : {[x['id'] for x in d[0]]}, {d[1]} kg, Rp {d[2]:,} | {n*W} iterasi sel tabel")
    print(f"Greedy: {[x['id'] for x in g[0]]}, {g[1]} kg, Rp {g[2]:,} | optimalitas {g[2]/d[2]*100:.2f}%")