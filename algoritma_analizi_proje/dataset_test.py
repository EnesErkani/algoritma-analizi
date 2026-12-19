
import csv
import random

from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode

from binary_search import binary_search
from benchmark import measure_structure


BASE = Path(__file__).resolve().parent

DATA_DIR = BASE / "data"
RESULTS_DIR = BASE / "results"

DATA_FILE = DATA_DIR / "nyc_311_keys.csv"
RESULT_FILE = RESULTS_DIR / "dataset_results.csv"

DATA_COUNT = 100000
QUERY_COUNT = 1000
REPEAT_COUNT = 5
MAX_KEY = (2 ** 32) - 1

URL = (
    "https://data.cityofnewyork.us/"
    "resource/76ig-c548.csv"
)

STRUCTURES = [
    "Binary Search",
    "BST",
    "AVL",
    "Hash Table"
]


# Gercek verileri indirme
def download_dataset():

    DATA_DIR.mkdir(exist_ok=True)

    if DATA_FILE.exists():
        print("Veri dosyasi mevcut.")
        return

    print("Gercek veri kumesi indiriliyor...")

    keys = []
    batch_size = 10000

    for offset in range(0, DATA_COUNT, batch_size):

        params = urlencode({
            "$select": "unique_key",
            "$order": "unique_key",
            "$limit": batch_size,
            "$offset": offset
        })

        request_url = URL + "?" + params

        with urlopen(request_url, timeout=120) as response:

            content = response.read().decode("utf-8-sig")

        reader = csv.reader(content.splitlines())

        # CSV basligini atla
        next(reader)

        for row in reader:
            keys.append(int(row[0]))

        print(
            "Indirilen kayit:",
            len(keys),
            "/",
            DATA_COUNT,
            flush=True
        )

    if len(keys) != DATA_COUNT:
        raise ValueError("Eksik veri indirildi.")

    # Veri dogrulama
    if len(set(keys)) != DATA_COUNT:
        raise ValueError("Tekrar eden kayit bulundu.")

    with DATA_FILE.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(["unique_key"])

        for key in keys:
            writer.writerow([key])

    print("Gercek veri kumesi kaydedildi.")


# CSV dosyasindan anahtarlari okuma
def load_dataset():

    keys = []

    with DATA_FILE.open(
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            key = int(row[0])

            if not 0 <= key <= MAX_KEY:
                raise ValueError("32 bit siniri asildi.")

            keys.append(key)

    if len(keys) != DATA_COUNT:
        raise ValueError("Kayit sayisi hatali.")

    if len(set(keys)) != DATA_COUNT:
        raise ValueError("Benzersiz anahtar sayisi hatali.")

    return keys


# Arama sorgularini olusturma
def generate_queries(keys, sorted_keys):

    rng = random.Random(42)

    half = QUERY_COUNT // 2

    successful = rng.sample(keys, half)

    unsuccessful = []

    while len(unsuccessful) < half:

        key = rng.randint(0, MAX_KEY)

        if not binary_search(sorted_keys, key):
            unsuccessful.append(key)

    queries = successful + unsuccessful

    rng.shuffle(queries)

    # Sorgulari Python set ile dogrula
    reference = set(keys)

    found = sum(key in reference for key in queries)

    if found != half:
        raise ValueError("Sorgu dagilimi hatali.")

    return queries


# Gercek veri kumesi performans testi
def run_dataset_test():

    download_dataset()

    keys = load_dataset()

    sorted_keys = sorted(keys)

    # Ekleme sirasini rastgele yap
    rng = random.Random(42)
    rng.shuffle(keys)

    queries = generate_queries(keys, sorted_keys)

    RESULTS_DIR.mkdir(exist_ok=True)

    print("=" * 60)
    print("GERCEK VERI KUMESI TESTI")
    print("=" * 60)

    print("Veri kaynagi: NYC Open Data")
    print("Kayit sayisi:", len(keys))
    print("Sorgu sayisi:", len(queries))
    print("Tekrar sayisi:", REPEAT_COUNT)

    print("-" * 60)

    with RESULT_FILE.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "structure",
            "n",
            "repeat",
            "insert_seconds",
            "search_seconds",
            "height",
            "successful_queries",
            "unsuccessful_queries"
        ])

        for repeat in range(1, REPEAT_COUNT + 1):

            for name in STRUCTURES:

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
                    len(keys),
                    repeat,
                    insert_time,
                    search_time,
                    height,
                    found,
                    not_found
                ])

                file.flush()

                print(
                    f"{name} | Tekrar: {repeat}"
                )

                if insert_time is not None:
                    print(
                        f"Ekleme: {insert_time:.6f} s"
                    )
                else:
                    print("Ekleme: N/A")

                print(f"Arama: {search_time:.6f} s")
                print("Yukseklik:", height)
                print("Basarili sorgu:", found)
                print("Basarisiz sorgu:", not_found)

                print("-" * 60)

    print("=" * 60)
    print("GERCEK VERI KUMESI TESTI TAMAMLANDI")
    print("Toplam deney:", REPEAT_COUNT * len(STRUCTURES))
    print("Veri dosyasi:", DATA_FILE)
    print("Sonuc dosyasi:", RESULT_FILE)
    print("=" * 60)


if __name__ == "__main__":
    run_dataset_test()
