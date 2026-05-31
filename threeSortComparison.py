import random
import matplotlib.pyplot as plt
import sys

# Set recursion limit to prevent stack overflow in quicksort
sys.setrecursionlimit(1000000)


# ---------- Sorting Algorithms with Comparison Counting ----------
def bubble_sort(arr):
    """Bubble sort: returns sorted array and comparison count."""
    n = len(arr)
    count = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr, count


def merge_sort(arr):
    """Merge sort: returns sorted array and comparison count."""
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2
    left, left_count = merge_sort(arr[:mid])
    right, right_count = merge_sort(arr[mid:])

    merged, merge_count = merge(left, right)
    total = left_count + right_count + merge_count
    return merged, total


def merge(left, right):
    """Merges two sorted lists and counts comparisons."""
    result = []
    i = j = 0
    count = 0
    while i < len(left) and j < len(right):
        count += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result, count


def quick_sort(arr):
    """Quick sort (Lomuto partition): returns sorted array and comparison count."""

    def _quick_sort_helper(sub_arr):
        if len(sub_arr) <= 1:
            return sub_arr, 0

        pivot = sub_arr[-1]
        left = []
        right = []
        count = 0
        for x in sub_arr[:-1]:
            count += 1
            if x <= pivot:
                left.append(x)
            else:
                right.append(x)

        sorted_left, left_count = _quick_sort_helper(left)
        sorted_right, right_count = _quick_sort_helper(right)
        total = count + left_count + right_count
        return sorted_left + [pivot] + sorted_right, total

    return _quick_sort_helper(arr)


# ---------- Main Execution ----------
if __name__ == "__main__":
    sizes = [10, 100, 1000, 2000, 5000, 10000]
    bubble_counts = []
    merge_counts = []
    quick_counts = []

    for size in sizes:
        print(f"Processing data size: {size}")
        # Generate random integers in range [-1e9, 1e9]
        data = [random.randint(-10 ** 9, 10 ** 9) for _ in range(size)]

        # Bubble Sort (will be very slow for large n)
        arr_bubble = data.copy()
        _, b_count = bubble_sort(arr_bubble)
        bubble_counts.append(b_count)

        # Merge Sort
        arr_merge = data.copy()
        _, m_count = merge_sort(arr_merge)
        merge_counts.append(m_count)

        # Quick Sort
        arr_quick = data.copy()
        _, q_count = quick_sort(arr_quick)
        quick_counts.append(q_count)

    # ---------- Plotting Comparison ----------
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, bubble_counts, marker='o', label='Bubble Sort')
    plt.plot(sizes, merge_counts, marker='s', label='Merge Sort')
    plt.plot(sizes, quick_counts, marker='^', label='Quick Sort')

    plt.xlabel('Input Size (n)')
    plt.ylabel('Number of Comparisons')
    plt.title('Comparison Count of Three Sorting Algorithms')
    plt.legend()
    plt.grid(True, which="both", linestyle="--")
    plt.xscale('log')  # Log scale for better visualization
    plt.yscale('log')

    # Annotate values (optional)
    for i, size in enumerate(sizes):
        plt.annotate(f'{bubble_counts[i]}', (size, bubble_counts[i]),
                     textcoords="offset points", xytext=(0, 10), ha='center')
        plt.annotate(f'{merge_counts[i]}', (size, merge_counts[i]),
                     textcoords="offset points", xytext=(0, -15), ha='center')
        plt.annotate(f'{quick_counts[i]}', (size, quick_counts[i]),
                     textcoords="offset points", xytext=(0, 25), ha='center')

    plt.tight_layout()
    plt.show()