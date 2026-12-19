
import random


# 32 bit isaretsiz tamsayi siniri
MAX_KEY = (2 ** 32) - 1

# Deney parametreleri
DATA_SIZES = [
    1000,
    5000,
    10000,
    50000,
    100000,
    500000,
    1000000
]

QUERY_COUNT = 100000
REPEAT_COUNT = 5
SORTED_BST_LIMIT = 20000


# Deney verilerini ve sorgulari olusturma
def generate_data(n, query_count=QUERY_COUNT, seed=42):

    if n < 1:
        raise ValueError("Veri boyutu pozitif olmalidir.")

    if query_count < 2 or query_count % 2 != 0:
        raise ValueError("Sorgu sayisi pozitif ve cift olmalidir.")

    rng = random.Random(seed)

    half = query_count // 2

    # Benzersiz rastgele anahtarlar
    pool = rng.sample(
        range(MAX_KEY + 1),
        n + half
    )

    random_keys = pool[:n]

    # Veri yapisinda bulunmayan anahtarlar
    unsuccessful = pool[n:]

    # Veri yapisinda bulunan anahtarlar
    successful = rng.choices(
        random_keys,
        k=half
    )

    # Basarili ve basarisiz sorgulari birlestir
    queries = successful + unsuccessful

    rng.shuffle(queries)

    # Artan sirali veri
    sorted_keys = sorted(random_keys)

    return random_keys, sorted_keys, queries


# Veri uretim testi
if __name__ == "__main__":

    random_keys, sorted_keys, queries = generate_data(
        n=1000
    )

    reference = set(random_keys)

    successful_count = sum(
        key in reference for key in queries
    )

    unsuccessful_count = (
        len(queries) - successful_count
    )

    print("=" * 50)
    print("VERI URETIM TESTI")
    print("=" * 50)

    print("Rastgele veri sayisi:", len(random_keys))
    print("Sirali veri sayisi:", len(sorted_keys))

    print("Benzersiz anahtar sayisi:", len(reference))

    print("Toplam sorgu sayisi:", len(queries))
    print("Basarili sorgu:", successful_count)
    print("Basarisiz sorgu:", unsuccessful_count)

    print("Minimum anahtar:", min(random_keys))
    print("Maksimum anahtar:", max(random_keys))

    print("=" * 50)
