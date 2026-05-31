import random
import sys

# 设置递归深度，防止快速排序递归过深导致栈溢出
sys.setrecursionlimit(1000000)


# ---------- 排序算法及比较计数 ----------
def bubble_sort(arr):
    """冒泡排序，返回排序后的数组和比较次数"""
    n = len(arr)
    count = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr, count


def merge_sort(arr):
    """归并排序，返回排序后的数组和比较次数"""
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2
    left, left_count = merge_sort(arr[:mid])
    right, right_count = merge_sort(arr[mid:])

    merged, merge_count = merge(left, right)
    total = left_count + right_count + merge_count
    return merged, total


def merge(left, right):
    """合并两个有序列表，返回合并结果和比较次数"""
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
    """快速排序（Lomuto分区），返回排序后的数组和比较次数"""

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


# ---------- 主程序 ----------
if __name__ == "__main__":
    # 设置随机数种子以确保可重复性（可选）
    # random.seed(42)

    # 第一次测试：生成100个随机数
    print("=" * 60)
    print("First Test: 100 Random Numbers")
    print("=" * 60)

    data1 = [random.randint(-10 ** 9, 10 ** 9) for _ in range(100)]

    # 在控制台输出这100个随机数
    print("\nGenerated 100 random numbers:")
    for i, num in enumerate(data1, 1):
        print(f"{num:>12}", end=" ")
        if i % 10 == 0:  # 每行显示10个数字
            print()
    print("\n")

    # 使用三种排序算法并统计比较次数
    arr_bubble = data1.copy()
    _, bubble_count = bubble_sort(arr_bubble)
    print(f"Bubble Sort Comparison Count: {bubble_count:,}")

    arr_merge = data1.copy()
    _, merge_count = merge_sort(arr_merge)
    print(f"Merge Sort Comparison Count: {merge_count:,}")

    arr_quick = data1.copy()
    _, quick_count = quick_sort(arr_quick)
    print(f"Quick Sort Comparison Count: {quick_count:,}")

    # 第二次测试：重新生成100个随机数
    print("\n" + "=" * 60)
    print("Second Test: Another 100 Random Numbers")
    print("=" * 60)

    data2 = [random.randint(-10 ** 9, 10 ** 9) for _ in range(100)]

    # 在控制台输出这100个随机数
    print("\nGenerated another 100 random numbers:")
    for i, num in enumerate(data2, 1):
        print(f"{num:>12}", end=" ")
        if i % 10 == 0:  # 每行显示10个数字
            print()
    print("\n")

    # 使用三种排序算法并统计比较次数
    arr_bubble = data2.copy()
    _, bubble_count = bubble_sort(arr_bubble)
    print(f"Bubble Sort Comparison Count: {bubble_count:,}")

    arr_merge = data2.copy()
    _, merge_count = merge_sort(arr_merge)
    print(f"Merge Sort Comparison Count: {merge_count:,}")

    arr_quick = data2.copy()
    _, quick_count = quick_sort(arr_quick)
    print(f"Quick Sort Comparison Count: {quick_count:,}")

    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)