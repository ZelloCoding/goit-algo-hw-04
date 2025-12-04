import random
import timeit

# ---------- INSERTION SORT ----------
def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# ---------- MERGE SORT ----------
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def timsort(arr):
    return sorted(arr)


# ---------- BENCHMARK ----------
def benchmark():
    sizes = [1000, 5000, 10000]

    print("Порівняння часу виконання:")
    print("Розмір | InsertionSort | MergeSort | Timsort\n")

    for size in sizes:
        data = [random.randint(0, 100000) for _ in range(size)]

        t_insert = timeit.timeit(lambda: insertion_sort(data), number=1)
        t_merge = timeit.timeit(lambda: merge_sort(data), number=1)
        t_timsort = timeit.timeit(lambda: timsort(data), number=1)

        print(f"{size:<6} | {t_insert:.5f} s | {t_merge:.5f} s | {t_timsort:.5f} s")
