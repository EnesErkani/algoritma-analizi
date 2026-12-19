
# Binary Search Tree (BST)

# Dugum sinifi
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Ekleme islemi
    def insert(self, key):
        new_node = Node(key)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:

            if key < current.key:

                if current.left is None:
                    current.left = new_node
                    return

                current = current.left

            elif key > current.key:

                if current.right is None:
                    current.right = new_node
                    return

                current = current.right

            else:
                # Ayni anahtar tekrar eklenmez
                return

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

    # Agac yuksekligini hesaplama
    def height(self):

        if self.root is None:
            return 0

        stack = [(self.root, 1)]
        max_height = 0

        while stack:

            node, depth = stack.pop()

            if depth > max_height:
                max_height = depth

            if node.left is not None:
                stack.append((node.left, depth + 1))

            if node.right is not None:
                stack.append((node.right, depth + 1))

        return max_height


# Algoritmanin kontrol edilmesi
if __name__ == "__main__":

    tree = BST()

    numbers = [50, 30, 70, 20, 40, 60, 80]

    for number in numbers:
        tree.insert(number)

    print("BINARY SEARCH TREE TESTI")
    print("------------------------------")

    print("Eklenen sayilar:", numbers)

    print("30 arama sonucu:", tree.search(30))
    print("60 arama sonucu:", tree.search(60))
    print("80 arama sonucu:", tree.search(80))
    print("25 arama sonucu:", tree.search(25))
    print("100 arama sonucu:", tree.search(100))

    print("Agac yuksekligi:", tree.height())

    # Artan sirali ekleme testi
    sorted_tree = BST()

    sorted_numbers = [10, 20, 30, 40, 50, 60, 70]

    for number in sorted_numbers:
        sorted_tree.insert(number)

    print("------------------------------")
    print("ARTAN SIRALI EKLEME TESTI")
    print("Eklenen sayilar:", sorted_numbers)
    print("Agac yuksekligi:", sorted_tree.height())
