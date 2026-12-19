
import csv
import gc
import time
import argparse
import platform

from pathlib import Path

from binary_search import binary_search
from bst import BST
from avl import AVL
from hash_table import HashTable

from data_generator import (
    generate_data,
    DATA_SIZES,
    QUERY_COUNT,
    REPEAT_COUNT,
    SORTED_BST_LIMIT
)


# Veri yapilari
STRUCTURES = [
    "Binary Search",
    "BST",
    "AVL",
    "Hash Table"
]

INPUT_TYPES = [
    "Random",
    "Sorted"
]

# CSV sutunlari
HEADERS = [
    "structure",
    "input_type",
    "n",
    "repeat",
    "insert_seconds",
    "search_seconds",
    "height",
    "successful_queries",
    "unsuccessful_queries"
]


# Tek bir performans deneyini gerceklestirme
def measure_structure(name, keys, sorted_keys, queries):

    gc.collect()

    insert_time = None
    height = None
    found = 0

    # Binary Search
    if name == "Binary Search":

        start = time.perf_counter()

        for key in queries:
            if binary_search(sorted_keys, key):
                found += 1

        search_time = time.perf_counter() - start

    else:

        # Veri yapisini olusturma
        if name == "BST":
            structure = BST()

        elif name == "AVL":
            structure = AVL()

        elif name == "Hash Table":
            structure = HashTable()

        else:
            raise ValueError("Bilinmeyen veri yapisi.")

        # Ekleme suresini olcme
        insert = structure.insert

        start = time.perf_counter()

        for key in keys:
            insert(key)

        insert_time = time.perf_counter() - start

        # Arama suresini olcme
        search = structure.search

        start = time.perf_counter()

        for key in queries:
            if search(key):
                found += 1

        search_time = time.perf_counter() - start

        # Agac yuksekligi
        if name in ("BST", "AVL"):
            height = structure.height()

    not_found = len(queries) - found

    # Arama sonuclarinin kontrolu
    if found != len(queries) // 2:
        raise RuntimeError(
            f"Arama sonucu hatali: {name}"
        )

    return (
        insert_time,
        search_time,
        height,
        found,
        not_found
    )


# Ana performans deneyi
def run_benchmark(quick=False, resume=False):

    if quick:

        sizes = [1000]
        repeats = 1
        query_count = 1000
        filename = "benchmark_quick.csv"
        total_runs = 8

    else:

        sizes = sorted(
            DATA_SIZES + [SORTED_BST_LIMIT]
        )

        repeats = REPEAT_COUNT
        query_count = QUERY_COUNT
        filename = "benchmark_results.csv"
        total_runs = 265

    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    output_path = results_dir / filename

    completed = []

    # Yarim kalan deneyleri devam ettirme
    if resume and output_path.exists():

        with open(
            output_path,
            "r",
            encoding="utf-8",
            newline=""
        ) as file:

            reader = csv.reader(file)

            header = next(reader, None)

            if header != HEADERS:
                raise ValueError("CSV basliklari uyusmuyor.")

            for row in reader:

                if len(row) == len(HEADERS):
                    completed.append((
                        row[0],
                        row[1],
                        int(row[2]),
                        int(row[3])
                    ))

        mode = "a"

    else:
        mode = "w"

    run_number = len(completed)

    print("=" * 70)
    print("ARAMA VERI YAPILARI PERFORMANS ANALIZI")
    print("=" * 70)

    print("Python surumu:", platform.python_version())
    print("Isletim sistemi:", platform.platform())
    print("Islemci:", platform.processor())

    print("Deney modu:", "HIZLI TEST" if quick else "TAM DENEY")
    print("Tekrar sayisi:", repeats)
    print("Deney basina sorgu:", query_count)
    print("Toplam deney:", total_runs)

    print("-" * 70)

    with open(
        output_path,
        mode,
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.writer(file)

        if mode == "w":
            writer.writerow(HEADERS)
            file.flush()

        for n in sizes:

            for repeat in range(1, repeats + 1):

                # Her tekrarda farkli ama tekrar
                # uretilebilir veri kullanma
                seed = 42 + n * 100 + repeat

                random_keys, sorted_keys, queries = generate_data(
                    n,
                    query_count,
                    seed
                )

                for input_type in INPUT_TYPES:

                    if input_type == "Random":
                        keys = random_keys
                    else:
                        keys = sorted_keys

                    for name in STRUCTURES:

                        # 20.000 sadece sirali BST icin
                        if n == SORTED_BST_LIMIT:

                            if not (
                                name == "BST"
                                and input_type == "Sorted"
                            ):
                                continue

                        # Sirali BST ust siniri
                        if (
                            name == "BST"
                            and input_type == "Sorted"
                            and n > SORTED_BST_LIMIT
                        ):
                            continue

                        experiment = (
                            name,
                            input_type,
                            n,
                            repeat
                        )

                        # Tamamlanan deneyi tekrar yapma
                        if experiment in completed:
                            continue

                        print(
                            f"[{run_number + 1}/{total_runs}] "
                            f"{name} | {input_type} "
                            f"| n={n} | Tekrar={repeat}",
                            flush=True
                        )

                        result = measure_structure(
                            name,
                            keys,
                            sorted_keys,
                            queries
                        )

                        (
                            insert_time,
                            search_time,
                            height,
                            found,
                            not_found
                        ) = result

                        writer.writerow([
                            name,
                            input_type,
                            n,
                            repeat,
                            insert_time,
                            search_time,
                            height,
                            found,
                            not_found
                        ])

                        # Her deneyden sonra sonucu kaydet
                        file.flush()

                        run_number += 1

                        if insert_time is None:
                            insert_text = "N/A"
                        else:
                            insert_text = f"{insert_time:.6f} s"

                        print(
                            f"  Ekleme: {insert_text} "
                            f"| Arama: {search_time:.6f} s "
                            f"| Yukseklik: {height}"
                        )

                        print(
                            f"  Basarili: {found} "
                            f"| Basarisiz: {not_found}",
                            flush=True
                        )

    print("=" * 70)
    print("PERFORMANS DENEYLERI TAMAMLANDI")
    print("Tamamlanan deney:", run_number)
    print("Sonuc dosyasi:", output_path)
    print("=" * 70)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--quick",
        action="store_true",
        help="Kucuk veri ile hizli test"
    )

    parser.add_argument(
        "--resume",
        action="store_true",
        help="Yarim kalan deneyleri devam ettir"
    )

    args = parser.parse_args()

    run_benchmark(
        quick=args.quick,
        resume=args.resume
    )
