def comp_and_swap(arr, i, j, direction):
    if (direction == 1 and arr[i] > arr[j]) or (direction == 0 and arr[i] < arr[j]):
        arr[i], arr[j] = arr[j], arr[i]


def bit_merge(arr, low, cnt, direction):
    if cnt > 1:
        k = cnt // 2
        for i in range(low, low + k):
            comp_and_swap(arr, i, i + k, direction)
        bit_merge(arr, low, k, direction)
        bit_merge(arr, low + k, k, direction)


def bit_sort(arr, low, cnt, direction):
    if cnt > 1:
        k = cnt // 2
        bit_sort(arr, low, k, 1)
        bit_sort(arr, low + k, k, 0)
        bit_merge(arr, low, cnt, direction)


def sort_array(arr, ascending=True):
    bit_sort(arr, 0, len(arr), 1 if ascending else 0)


def is_power_of_two(n):
    return n > 0 and (n & (n - 1) == 0)


if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    arr = []

    print("Enter the elements:")
    for _ in range(n):
        arr.append(int(input()))

    if not is_power_of_two(n):
        print("Error: Bit Sort works best when the number of elements is a power of 2.")
        print("Please enter 1, 2, 4, 8, 16, ... elements.")
    else:
        sort_array(arr, ascending=True)
        print("Sorted array:", arr)