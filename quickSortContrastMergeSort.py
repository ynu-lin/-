import random
import sys
from collections import Counter

# 设置递归深度，防止快速排序递归过深导致栈溢出
sys.setrecursionlimit(1000000)

# 全局计数器
global_merge_comparisons = 0
global_quick_comparisons = 0

# 记录子问题规模的列表
merge_subproblem_sizes = []
quick_subproblem_sizes = []


def reset_counters():
    """重置全局计数器和子问题规模记录"""
    global global_merge_comparisons, global_quick_comparisons
    global merge_subproblem_sizes, quick_subproblem_sizes
    global_merge_comparisons = 0
    global_quick_comparisons = 0
    merge_subproblem_sizes = []
    quick_subproblem_sizes = []


# ---------- 排序算法及比较计数 ----------
def merge_sort_with_counter(arr):
    """归并排序，使用全局计数器，并记录子问题规模"""
    global global_merge_comparisons

    if len(arr) <= 1:
        return arr

    # 记录当前子问题规模
    merge_subproblem_sizes.append(len(arr))

    mid = len(arr) // 2
    left = merge_sort_with_counter(arr[:mid])
    right = merge_sort_with_counter(arr[mid:])

    return merge_with_counter(left, right)


def merge_with_counter(left, right):
    """合并两个有序列表，使用全局计数器"""
    global global_merge_comparisons

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        global_merge_comparisons += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort_with_counter(arr):
    """快速排序，使用全局计数器，并记录子问题规模"""
    global global_quick_comparisons

    def _quick_sort_helper(sub_arr):
        global global_quick_comparisons

        if len(sub_arr) <= 1:
            return sub_arr

        # 记录当前子问题规模
        quick_subproblem_sizes.append(len(sub_arr))

        pivot = sub_arr[-1]
        left = []
        right = []
        for x in sub_arr[:-1]:
            global_quick_comparisons += 1
            if x <= pivot:
                left.append(x)
            else:
                right.append(x)

        sorted_left = _quick_sort_helper(left)
        sorted_right = _quick_sort_helper(right)
        return sorted_left + [pivot] + sorted_right

    return _quick_sort_helper(arr)


# ---------- 主程序 ----------
if __name__ == "__main__":
    sizes = [10, 100, 1000, 2000, 5000, 10000]

    for size in sizes:
        print(f"测试数据规模: {size}")
        # 生成随机整数，范围 -1e9 ~ 1e9
        data = [random.randint(-10 ** 9, 10 ** 9) for _ in range(size)]

        # 重置全局计数器
        reset_counters()

        # 归并排序
        arr_merge = merge_sort_with_counter(data.copy())

        print(f"\n归并排序结果:")
        print(f"总比较次数: {global_merge_comparisons:,}")
        print(f"递归调用次数: {len(merge_subproblem_sizes)}")

        # 统计子问题规模的频率分布
        merge_size_counts = Counter(merge_subproblem_sizes)
        print("子问题规模分布")
        for size_val, count in merge_size_counts.most_common(4):
            print(f"{size_val}:{count}；")

        # 快速排序
        reset_counters()
        arr_quick = quick_sort_with_counter(data.copy())

        print(f"\n快速排序结果:")
        print(f"总比较次数: {global_quick_comparisons:,}")
        print(f"递归调用次数: {len(quick_subproblem_sizes)}")

        # 统计子问题规模的频率分布
        quick_size_counts = Counter(quick_subproblem_sizes)
        print("子问题规模分布")
        for size_val, count in quick_size_counts.most_common(4):
            print(f"{size_val}:{count}；")

        # 验证排序结果是否正确
        assert arr_merge == sorted(data), "归并排序失败！"
        assert arr_quick == sorted(data), "快速排序失败！"
        print("\n")