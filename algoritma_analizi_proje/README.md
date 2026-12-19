# Arama Veri Yapılarının Kuramsal ve Deneysel Analizi

Sıralı dizide **Binary Search**, **Binary Search Tree (BST)**, **AVL Tree** ve **ayrı zincirlemeli Hash Table** yapılarının Python ile sıfırdan yazıldığı, ekleme/arama süreleri ve ağaç yüksekliklerinin hem rastgele hem sıralı girdilerle ölçülüp kuramsal karmaşıklıklarla karşılaştırıldığı bir algoritma analizi projesi.

> Bursa Teknik Üniversitesi, Bilgisayar Mühendisliği, Algoritma Analizi dersi, bireysel proje (2026–2027).

## Öne çıkanlar

- Dört arama yapısı da hazır kütüphane kullanılmadan uygulandı (AVL'de dört rotasyon durumu, hash tablosunda yeniden boyutlandırma).
- 1.000 ile 1.000.000 eleman arasında, her boyut için 5 tekrar ve 100.000 sorgu ile performans deneyi.
- En kötü durumu göstermek için **sıralı girdi** deneyi: dengesiz BST'nin bağlı listeye dönüşmesi.
- Gerçek veri: NYC 311 servis isteklerinden 100.000 benzersiz anahtar.
- Otomatik doğruluk testleri (80.000 arama doğrulaması, her denemede AVL denge kontrolü).

## Kuramsal karmaşıklıklar

| Yapı | Ekleme (ort.) | Ekleme (en kötü) | Arama (ort.) | Arama (en kötü) |
|---|---|---|---|---|
| Sıralı dizi + Binary Search | O(n) | O(n) | O(log n) | O(log n) |
| BST | O(log n) | O(n) | O(log n) | O(n) |
| AVL Tree | O(log n) | O(log n) | O(log n) | O(log n) |
| Hash Table (zincirleme) | O(1) | O(n) | O(1) | O(n) |

## Sonuçlardan örnekler

**Rastgele girdi, n = 1.000.000** (5 tekrarın ortalaması, 100.000 sorgu)

| Yapı | Toplam ekleme | 100.000 arama | Ağaç yüksekliği |
|---|---|---|---|
| Binary Search | – | 0,89 s | – |
| BST | 6,55 s | 0,70 s | ~51 |
| AVL Tree | 22,94 s | 0,57 s | 24 |
| Hash Table | 4,72 s | 0,11 s | – |

**Sıralı girdi, n = 10.000** (medyan): dengesiz BST'nin yüksekliği 10.000'e çıkıp aramalar 66 s sürerken, AVL 14 yükseklikte kalıp aynı aramaları 0,25 s'de bitiriyor.

| Rastgele girdi: arama | Sıralı girdi: ağaç yüksekliği |
|---|---|
| ![Rastgele arama](results/graphs/random_search.png) | ![Sıralı yükseklik](results/graphs/sorted_height.png) |

Tüm grafikler [`results/graphs/`](results/graphs), ham ve özet ölçümler [`results/`](results) klasöründe.

> Süreler ölçümün yapıldığı bilgisayara bağlıdır; başka makinede mutlak değerler değişir, büyüme eğilimleri aynı kalır.

## Kurulum ve çalıştırma

Python 3.10 veya üstü gerekir (proje Python 3.14 ile geliştirildi).

```bash
git clone <repo-adresi>
cd algoritma_analizi_proje
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

`main.py` bir menü açar; her adım ayrı da çalıştırılabilir:

| Komut | Ne yapar |
|---|---|
| `python test_structures.py` | Otomatik doğruluk testleri |
| `python benchmark.py --quick` | Küçük verilerle hızlı performans testi |
| `python benchmark.py --resume` | Tam deney (uzun sürer; yarıda kalırsa kaldığı yerden devam eder) |
| `python graphs.py` | Performans grafiklerini üretir |
| `python dataset_test.py` | Gerçek veri kümesi deneyi |
| `python dataset_graphs.py` | Gerçek veri grafiklerini üretir |

## Proje yapısı

```
binary_search.py     Sıralı dizide ikili arama
bst.py               Binary Search Tree
avl.py               AVL Tree (dengeleme rotasyonları)
hash_table.py        Ayrı zincirlemeli hash tablosu
data_generator.py    Deney verisi ve sorgu üretimi, deney parametreleri
benchmark.py         Performans deneyi
graphs.py            Performans grafikleri
dataset_test.py      Gerçek veri deneyi
dataset_graphs.py    Gerçek veri grafikleri
test_structures.py   Doğruluk testleri
main.py              Menü
data/                NYC 311 anahtarları (100.000 satır)
results/             Ölçüm CSV'leri ve grafikler
```

## Veri kaynağı

Gerçek veri deneyindeki anahtarlar [NYC Open Data](https://opendata.cityofnewyork.us/) üzerindeki 311 Service Requests veri setinin (`76ig-c548`) `unique_key` sütunundan alınmıştır. `data/nyc_311_keys.csv` dosyası silinirse `dataset_test.py` veriyi yeniden indirir.
