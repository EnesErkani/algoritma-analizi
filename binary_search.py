
def binary_search(array, target):
    left = 0
    right = len(array) - 1

    while left <= right:
        mid = (left + right) // 2

        if array[mid] == target:
            return True

        elif array[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return False


# Algoritmanin kontrol edilmesi
if __name__ == "__main__":

    numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    print("BINARY SEARCH TESTI")
    print("------------------------------")

    print("Veri dizisi:", numbers)

    print("30 arama sonucu:", binary_search(numbers, 30))
    print("70 arama sonucu:", binary_search(numbers, 70))
    print("100 arama sonucu:", binary_search(numbers, 100))
    print("25 arama sonucu:", binary_search(numbers, 25))
    print("150 arama sonucu:", binary_search(numbers, 150))
