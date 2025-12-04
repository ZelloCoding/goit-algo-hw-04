from sort_algorithms import benchmark
from merge_k_lists import merge_k_lists

if __name__ == "__main__":
    print("=== БЕНЧМАРК АЛГОРИТМІВ СОРТУВАННЯ ===")
    benchmark()

    print("\n=== MERGE K SORTED LISTS ===")
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged = merge_k_lists(lists)
    print("Відсортований список:", merged)
