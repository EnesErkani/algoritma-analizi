
# AVL Tree

# Dugum sinifi
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def __init__(self):
        self.root = None

    # Dugum yuksekligini alma
    def get_height(self, node):
        if node is None:
            return 0

        return node.height

    # Dugum yuksekligini guncelleme
    def update_height(self, node):
        node.height = 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    # Denge faktorunu hesaplama
    def get_balance(self, node):
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )

    # Saga donus
    def right_rotate(self, z):
        y = z.left
        t2 = y.right

        y.right = z
        z.left = t2

        self.update_height(z)
        self.update_height(y)

        return y

    # Sola donus
    def left_rotate(self, z):
        y = z.right
        t2 = y.left

        y.left = z
        z.right = t2

        self.update_height(z)
        self.update_height(y)

        return y

    # Ekleme islemi
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):

        # Normal BST ekleme islemi
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert(node.left, key)

        elif key > node.key:
            node.right = self._insert(node.right, key)

        else:
            # Ayni anahtar tekrar eklenmez
            return node

        # Yuksekligi guncelle
        self.update_height(node)

        # Denge faktorunu hesapla
        balance = self.get_balance(node)

        # LL durumu
        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)

        # RR durumu
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)

        # LR durumu
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # RL durumu
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    # Arama islemi
    def search(self, key):
        current = self.root

        while current is not None:

            if key == current.key:
                return True

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return False

    # Agacin toplam yuksekligi
    def height(self):
        return self.get_height(self.root)

    # AVL denge kontrolu
    def is_balanced(self):

        def check(node):
            if node is None:
                return True, 0

            left_ok, left_height = check(node.left)
            right_ok, right_height = check(node.right)

            actual_height = 1 + max(
                left_height,
                right_height
            )

            balanced = (
                left_ok
                and right_ok
                and abs(left_height - right_height) <= 1
                and node.height == actual_height
            )

            return balanced, actual_height

        result, _ = check(self.root)

        return result


# Algoritmanin kontrol edilmesi
if __name__ == "__main__":

    tree = AVL()

    numbers = [50, 30, 70, 20, 40, 60, 80]

    for number in numbers:
        tree.insert(number)

    print("AVL TREE TESTI")
    print("------------------------------")

    print("Eklenen sayilar:", numbers)

    print("30 arama sonucu:", tree.search(30))
    print("60 arama sonucu:", tree.search(60))
    print("80 arama sonucu:", tree.search(80))
    print("25 arama sonucu:", tree.search(25))
    print("100 arama sonucu:", tree.search(100))

    print("Agac yuksekligi:", tree.height())
    print("Agac dengeli mi:", tree.is_balanced())

    # Artan sirali ekleme testi
    sorted_tree = AVL()

    sorted_numbers = [10, 20, 30, 40, 50, 60, 70]

    for number in sorted_numbers:
        sorted_tree.insert(number)

    print("------------------------------")
    print("ARTAN SIRALI EKLEME TESTI")

    print("Eklenen sayilar:", sorted_numbers)
    print("Agac yuksekligi:", sorted_tree.height())
    print("Agac dengeli mi:", sorted_tree.is_balanced())

    # Dort donme durumunun testi
    print("------------------------------")
    print("DONME TESTLERI")

    rotation_tests = [
        ("LL", [30, 20, 10]),
        ("RR", [10, 20, 30]),
        ("LR", [30, 10, 20]),
        ("RL", [10, 30, 20])
    ]

    for name, values in rotation_tests:

        test_tree = AVL()

        for value in values:
            test_tree.insert(value)

        print(
            name,
            "| Kok:", test_tree.root.key,
            "| Yukseklik:", test_tree.height(),
            "| Dengeli:", test_tree.is_balanced()
        )
