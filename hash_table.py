
# Hash Table - Separate Chaining

class HashTable:

    def __init__(self, capacity=8):

        if capacity < 1:
            raise ValueError("Kapasite pozitif olmalidir.")

        self.capacity = capacity
        self.size = 0
        self.buckets = [None] * capacity

    # Hash fonksiyonu
    def _hash(self, key):
        return key % self.capacity

    # Anahtari ilgili zincire yerlestirme
    def _place(self, key):

        index = self._hash(key)

        if self.buckets[index] is None:
            self.buckets[index] = []

        self.buckets[index].append(key)

    # Ekleme islemi
    def insert(self, key):

        # Ayni anahtar tekrar eklenmez
        if self.search(key):
            return

        self._place(key)
        self.size += 1

        # Doluluk orani kontrolu
        if self.load_factor() > 0.75:
            self._resize()

    # Arama islemi
    def search(self, key):

        index = self._hash(key)
        bucket = self.buckets[index]

        if bucket is not None:

            for value in bucket:

                if value == key:
                    return True

        return False

    # Doluluk oranini hesaplama
    def load_factor(self):
        return self.size / self.capacity

    # Tablo kapasitesini iki katina cikarma
    def _resize(self):

        old_buckets = self.buckets

        self.capacity *= 2

        self.buckets = [None] * self.capacity

        # Tum elemanlari yeniden hash etme
        for bucket in old_buckets:

            if bucket is not None:

                for key in bucket:
                    self._place(key)

    # Hash tablosunu ekrana yazdirma
    def display(self):

        for index, bucket in enumerate(self.buckets):

            if bucket is None:
                print(index, ":", [])

            else:
                print(index, ":", bucket)


# Algoritmanin kontrol edilmesi
if __name__ == "__main__":

    table = HashTable()

    numbers = [10, 18, 26, 11, 19, 15]

    for number in numbers:
        table.insert(number)

    print("HASH TABLE TESTI")
    print("------------------------------")

    print("Eklenen sayilar:", numbers)
    print("Kapasite:", table.capacity)
    print("Eleman sayisi:", table.size)
    print("Doluluk orani:", table.load_factor())

    print("------------------------------")
    print("HASH TABLOSU")

    table.display()

    print("------------------------------")
    print("YENIDEN BOYUTLANDIRMA TESTI")

    table.insert(27)

    print("Eklenen yeni sayi: 27")
    print("Yeni kapasite:", table.capacity)
    print("Eleman sayisi:", table.size)
    print("Yeni doluluk orani:", table.load_factor())

    print("------------------------------")
    print("YENI HASH TABLOSU")

    table.display()

    print("------------------------------")
    print("ARAMA TESTLERI")

    print("10 arama sonucu:", table.search(10))
    print("18 arama sonucu:", table.search(18))
    print("26 arama sonucu:", table.search(26))
    print("27 arama sonucu:", table.search(27))
    print("25 arama sonucu:", table.search(25))
    print("100 arama sonucu:", table.search(100))

    print("------------------------------")
    print("TEKRAR EDEN ANAHTAR TESTI")

    table.insert(10)

    print("10 tekrar eklendi.")
    print("Eleman sayisi:", table.size)
    print("Kapasite:", table.capacity)
