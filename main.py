import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def run_file(filename, *args):
    subprocess.run(
        [sys.executable, str(BASE / filename), *args],
        cwd=BASE
    )


def main():

    while True:

        print("\n" + "=" * 55)
        print("      ALGORITMA ANALIZI PROJESI")
        print("=" * 55)

        print("1 - Binary Search testi")
        print("2 - Binary Search Tree testi")
        print("3 - AVL Tree testi")
        print("4 - Hash Table testi")
        print("5 - Otomatik dogruluk testleri")
        print("6 - Hizli performans testi")
        print("7 - Tam performans deneyine devam et")
        print("8 - Performans grafiklerini olustur")
        print("9 - Gercek veri kumesi testi")
        print("10 - Gercek veri grafiklerini olustur")
        print("0 - Cikis")

        print("=" * 55)

        choice = input("Seciminiz: ").strip()

        if choice == "1":
            run_file("binary_search.py")

        elif choice == "2":
            run_file("bst.py")

        elif choice == "3":
            run_file("avl.py")

        elif choice == "4":
            run_file("hash_table.py")

        elif choice == "5":
            run_file("test_structures.py")

        elif choice == "6":
            run_file("benchmark.py", "--quick")

        elif choice == "7":
            confirm = input("Tam deney devam etsin mi? (e/h): ")
            if confirm.lower() == "e":
                run_file("benchmark.py", "--resume")

        elif choice == "8":
            run_file("graphs.py")

        elif choice == "9":
            confirm = input("Veri sonuclari yeniden yazilsin mi? (e/h): ")
            if confirm.lower() == "e":
                run_file("dataset_test.py")

        elif choice == "10":
            run_file("dataset_graphs.py")

        elif choice == "0":
            print("Program sonlandirildi.")
            break

        else:
            print("Gecersiz secim. Tekrar deneyiniz.")


if __name__ == "__main__":
    main()