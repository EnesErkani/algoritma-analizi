
import random

from binary_search import binary_search
from bst import BST
from avl import AVL
from hash_table import HashTable


# Test parametreleri
TEST_COUNT = 50
MIN_SIZE = 100
MAX_SIZE = 500
QUERY_COUNT = 200

MAX_KEY = (2 ** 32) - 1

# Deneylerin tekrar edilebilir olmasi
random.seed(42)


# Veri yapilarini olusturma
def build_structures(keys):

    sorted_array = sorted(keys)

    bst = BST()
    avl = AVL()
    hash_table = HashTable()

    for key in keys:
        bst.insert(key)
        avl.insert(key)
        hash_table.insert(key)

    return sorted_array, bst, avl, hash_table


# Arama sorgularini olusturma
def generate_queries(keys):

    reference = set(keys)

    # 100 basarili arama sorgusu
    successful = random.sample(
        keys,
        QUERY_COUNT // 2
    )

    # 100 basarisiz arama sorgusu
    unsuccessful = []

    while len(unsuccessful) < QUERY_COUNT // 2:

        key = random.randint(0, MAX_KEY)

        if key not in reference:
            unsuccessful.append(key)

    queries = successful + unsuccessful

    random.shuffle(queries)

    return queries


# Tek bir veri kumesini test etme
def test_dataset(keys, queries):

    reference = set(keys)

    array, bst, avl, hash_table = build_structures(keys)

    comparison_count = 0

    for key in queries:

        expected = key in reference

        # Binary Search kontrolu
        assert binary_search(array, key) == expected, (
            f"Binary Search hatasi: {key}"
        )

        # BST kontrolu
        assert bst.search(key) == expected, (
            f"BST hatasi: {key}"
        )

        # AVL kontrolu
        assert avl.search(key) == expected, (
            f"AVL hatasi: {key}"
        )

        # Hash Table kontrolu
        assert hash_table.search(key) == expected, (
            f"Hash Table hatasi: {key}"
        )

        comparison_count += 4

    # AVL denge kontrolu
    assert avl.is_balanced(), (
        "AVL denge kosulu saglanmiyor."
    )

    # Hash Table eleman sayisi kontrolu
    assert hash_table.size == len(reference), (
        "Hash Table eleman sayisi hatali."
    )

    # Hash Table doluluk orani kontrolu
    assert hash_table.load_factor() <= 0.75, (
        "Hash Table doluluk orani hatali."
    )

    return comparison_count


# Bos veri yapisi testi
def test_empty():

    keys = []
    queries = [0, 10, 100, MAX_KEY]

    test_dataset(keys, queries)

    print("Bos veri yapisi testi: BASARILI")


# Sinir degerleri testi
def test_boundary_values():

    keys = [
        0,
        1,
        2 ** 31,
        MAX_KEY - 1,
        MAX_KEY
    ]

    queries = keys + [2, 100, 500]

    test_dataset(keys, queries)

    print("32 bit sinir degerleri testi: BASARILI")


# Tekrar eden anahtar testi
def test_duplicates():

    keys = [
        10, 10, 20, 20,
        30, 30, 40, 40
    ]

    queries = [10, 20, 30, 40, 50, 60]

    test_dataset(keys, queries)

    print("Tekrar eden anahtar testi: BASARILI")


# Ana test fonksiyonu
def run_tests():

    total_comparisons = 0
    balance_checks = 0

    print("=" * 60)
    print("ARAMA VERI YAPILARI OTOMATIK TEST SISTEMI")
    print("=" * 60)

    print("Test kumesi sayisi:", TEST_COUNT)
    print("Kume basina sorgu:", QUERY_COUNT)
    print("Anahtar araligi: 0 -", MAX_KEY)

    print("-" * 60)

    for test_number in range(1, TEST_COUNT + 1):

        size = random.randint(MIN_SIZE, MAX_SIZE)

        # Benzersiz rastgele 32 bit anahtarlar
        keys = random.sample(
            range(MAX_KEY + 1),
            size
        )

        queries = generate_queries(keys)

        # Rastgele sirayla ekleme testi
        total_comparisons += test_dataset(
            keys,
            queries
        )

        balance_checks += 1

        # Artan sirayla ekleme testi
        total_comparisons += test_dataset(
            sorted(keys),
            queries
        )

        balance_checks += 1

        print(
            f"Test {test_number:02d}/{TEST_COUNT}"
            f" | n = {size:3d}"
            f" | Rastgele: BASARILI"
            f" | Sirali: BASARILI"
            f" | AVL: DENGELI"
        )

    print("-" * 60)
    print("EK DOGRULUK TESTLERI")
    print("-" * 60)

    test_empty()
    test_boundary_values()
    test_duplicates()

    print("=" * 60)
    print("TEST SONUCLARI")
    print("=" * 60)

    print("Basarili rastgele anahtar kumesi:", TEST_COUNT)

    print(
        "Toplam veri kumesi ve girdi kombinasyonu:",
        TEST_COUNT * 2
    )

    print(
        "Ana testlerde toplam arama dogrulamasi:",
        total_comparisons
    )

    print(
        "Ana testlerde AVL denge kontrolu:",
        balance_checks
    )

    print("Ek dogruluk testleri: 3/3")
    print("Basarisiz test: 0")
    print("BUTUN TESTLER BASARIYLA TAMAMLANDI.")

    print("=" * 60)


if __name__ == "__main__":
    run_tests()
