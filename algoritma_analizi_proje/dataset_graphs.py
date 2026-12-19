import csv
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "results" / "dataset_results.csv"
OUTPUT = BASE / "results" / "graphs"
NAMES = ["Binary Search", "BST", "AVL", "Hash Table"]

def main():
    with SOURCE.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    expected = {(name, repeat) for name in NAMES for repeat in range(1, 6)}
    actual = {(row["structure"], int(row["repeat"])) for row in rows}
    if len(rows) != 20 or actual != expected:
        raise ValueError("20 deney ve 5 tekrar bekleniyor.")

    for row in rows:
        if (int(row["n"]) != 100000 or
            int(row["successful_queries"]) != 500 or
            int(row["unsuccessful_queries"]) != 500):
            raise ValueError("Deney parametreleri uyusmuyor.")

    OUTPUT.mkdir(parents=True, exist_ok=True)

    def plot(names, field, factor, title, ylabel, filename, errors=True):
        values = [
            [float(row[field]) * factor for row in rows
             if row["structure"] == name]
            for name in names
        ]
        means = [statistics.mean(v) for v in values]
        deviations = [statistics.stdev(v) for v in values]
        fig, ax = plt.subplots(figsize=(8, 5))
        bars = ax.bar(names, means, yerr=deviations if errors else None,
                      capsize=5 if errors else 0)
        labels = [f"{v:.4f}" if field != "height" else f"{v:.0f}"
                  for v in means]
        ax.bar_label(bars, labels=labels, padding=5)
        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.set_ylim(0, max(m + (s if errors else 0)
                           for m, s in zip(means, deviations)) * 1.23)
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.25)
        fig.text(0.5, 0.02,
                 "100.000 kayıt | 5 tekrar" +
                 (" | Hata çubukları: ±1 standart sapma" if errors else ""),
                 ha="center", fontsize=9)
        fig.tight_layout(rect=(0, 0.055, 1, 1))
        fig.savefig(OUTPUT / filename, dpi=200, bbox_inches="tight")
        plt.close(fig)
        print("Grafik:", filename)

    plot(NAMES, "search_seconds", 1000,
         "Gerçek veri kümesi – 1.000 sorgu", "Ortalama arama süresi (ms)",
         "dataset_search.png")
    plot(["BST", "AVL", "Hash Table"], "insert_seconds", 1,
         "Gerçek veri kümesi – Ekleme", "Ortalama ekleme süresi (s)",
         "dataset_insert.png")
    plot(["BST", "AVL"], "height", 1,
         "Gerçek veri kümesi – Ağaç yüksekliği", "Ortalama yükseklik (seviye)",
         "dataset_height.png", errors=False)
    print("GERCEK VERI GRAFIKLERI TAMAMLANDI.")

if __name__ == "__main__":
    main()