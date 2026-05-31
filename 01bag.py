import time
import random
import math
import matplotlib.pyplot as plt
from openpyxl import Workbook
import sys

EXCEL_PATH = r"D:\study\22\算法分析实验\20241120128-林泓祺-数据.xlsx"
DATA_SIZES = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 20000, 40000, 80000, 160000, 320000]
CAPACITIES = [10000, 100000, 1000000]


def knapsack_bruteforce(items, W):
    n = len(items)
    max_val = 0
    # 遍历所有 2^n 种可能性
    for i in range(1 << n):
        curr_weight = 0
        curr_val = 0
        for j in range(n):
            if (i >> j) & 1:
                curr_weight += items[j]['w']
                curr_val += items[j]['v']
        if curr_weight <= W and curr_val > max_val:
            max_val = curr_val
    return max_val


def knapsack_dp(items, W):
    n = len(items)
    # 初始化 dp 数组，dp[j] 表示容量为 j 时的最大价值
    dp = [0] * (W + 1)

    for i in range(n):
        # 0-1背包需要从后往前遍历容量，防止重复选取
        for j in range(W, items[i]['w'] - 1, -1):
            dp[j] = max(dp[j], dp[j - items[i]['w']] + items[i]['v'])
    return dp[W]


def knapsack_greedy(items, W):
    # 按单位重量价值降序排序
    sorted_items = sorted(items, key=lambda x: x['v'] / x['w'], reverse=True)

    total_weight = 0
    total_value = 0

    for item in sorted_items:
        if total_weight + item['w'] <= W:
            total_weight += item['w']
            total_value += item['v']
        else:
            # 0-1背包不能拆分，所以这里直接跳出或跳过
            continue
    return total_value


def knapsack_backtrack(items, W):
    n = len(items)
    max_val = [0]  # 使用列表以便在递归中修改

    def backtrack(index, curr_weight, curr_val):
        if index == n:
            if curr_val > max_val[0]:
                max_val[0] = curr_val
            return

        # 1. 选择当前物品
        if curr_weight + items[index]['w'] <= W:
            backtrack(index + 1, curr_weight + items[index]['w'], curr_val + items[index]['v'])

        # 2. 不选当前物品
        backtrack(index + 1, curr_weight, curr_val)

    backtrack(0, 0, 0)
    return max_val[0]



def safe_exp_estimate(base, exponent, scale=1e6):
    """安全地估算指数增长的时间"""
    if exponent <= 50:  # 小数值直接计算
        return (base ** exponent) / scale
    elif exponent <= 100:  # 中等数值使用对数
        return math.exp(exponent * math.log(base) - math.log(scale))
    else:  # 大数值返回极大值
        return float('inf')


def run_experiment():
    results = {
        "Brute": {cap: [] for cap in CAPACITIES},
        "DP": {cap: [] for cap in CAPACITIES},
        "Greedy": {cap: [] for cap in CAPACITIES},
        "Backtrack": {cap: [] for cap in CAPACITIES}
    }

    print(f"{'Size (n)':<10} {'Cap (W)':<10} {'Algorithm':<12} {'Time (ms)':<15}")
    print("-" * 55)

    for n in DATA_SIZES:
        for W in CAPACITIES:
            items = []
            for i in range(n):
                weight = random.randint(1, 100)
                value = round(random.uniform(100, 1000), 2)
                items.append({'id': i + 1, 'w': weight, 'v': value})

            # --- 特殊处理 n=1000 的数据导出 ---
            if n == 1000:
                try:
                    wb = Workbook()
                    ws = wb.active
                    ws.title = "Knapsack Data"
                    ws.append(["物品编号", "物品重量", "物品价值"])
                    for item in items:
                        ws.append([item['id'], item['w'], item['v']])
                    wb.save(EXCEL_PATH)
                    print(f"[INFO] 数据已成功导出至: {EXCEL_PATH}")
                except Exception as e:
                    print(f"[ERROR] 无法写入Excel文件: {e}")
                    sys.exit(1)

            # --- 算法执行与计时 ---

            # 1. 蛮力法 (Brute Force)
            if n <= 20:
                start_time = time.time()
                knapsack_bruteforce(items, W)
                elapsed = (time.time() - start_time) * 1000
            else:
                # 使用对数安全估算，避免溢出
                if n <= 60:  # 可以计算的范围
                    elapsed = (2 ** n) / (10 ** 6)
                else:
                    # 对于大n，直接返回一个极大值
                    elapsed = float('inf')
            results["Brute"][W].append(elapsed)
            print(f"{n:<10} {W:<10} {'Bruteforce':<12} {elapsed if elapsed != float('inf') else 'Inf':<15}")

            # 2. 动态规划 (DP)
            if n * W <= 10 ** 6:
                start_time = time.time()
                knapsack_dp(items, W)
                elapsed = (time.time() - start_time) * 1000
            else:
                # 使用对数估算
                elapsed = (n * W) / (10 ** 5)
                if elapsed > 1e15:
                    elapsed = float('inf')
            results["DP"][W].append(elapsed)
            print(f"{n:<10} {W:<10} {'DP':<12} {elapsed if elapsed != float('inf') else 'Inf':<15}")

            # 3. 贪心法 (Greedy)
            start_time = time.time()
            knapsack_greedy(items, W)
            elapsed = (time.time() - start_time) * 1000
            results["Greedy"][W].append(elapsed)
            print(f"{n:<10} {W:<10} {'Greedy':<12} {elapsed:<15.2f}")

            # 4. 回溯法 (Backtrack)
            if n <= 20:
                start_time = time.time()
                knapsack_backtrack(items, W)
                elapsed = (time.time() - start_time) * 1000
            else:
                # 使用对数安全估算
                if n <= 80:  # 可以计算的范围
                    elapsed = (1.5 ** n) / (10 ** 5)
                else:
                    elapsed = float('inf')
            results["Backtrack"][W].append(elapsed)
            print(f"{n:<10} {W:<10} {'Backtrack':<12} {elapsed if elapsed != float('inf') else 'Inf':<15}")

            print("-" * 55)
    plt.figure(figsize=(14, 8))

    colors = {"Brute": "red", "DP": "blue", "Greedy": "green", "Backtrack": "orange"}

    # 过滤掉无穷大值
    for algo in results:
        for W in CAPACITIES:
            # 替换无穷大值为 None 以便绘图
            data_points = []
            for val in results[algo][W]:
                if val == float('inf'):
                    data_points.append(None)
                else:
                    data_points.append(min(val, 1e15))  # 限制最大值

            # 只绘制非None的点
            valid_sizes = [s for s, v in zip(DATA_SIZES, data_points) if v is not None]
            valid_vals = [v for v in data_points if v is not None]

            if valid_vals:
                plt.plot(valid_sizes, valid_vals,
                         label=f"{algo} (W={W})",
                         marker='o',
                         color=colors[algo],
                         linestyle='-',
                         alpha=0.7)

    plt.title('0-1 Knapsack Problem Execution Time Comparison', fontsize=16)
    plt.xlabel('Number of Items (n) - Log Scale', fontsize=12)
    plt.ylabel('Execution Time (ms) - Log Scale', fontsize=12)

    plt.xscale('log')
    plt.yscale('log')

    plt.xticks(DATA_SIZES, [str(x) for x in DATA_SIZES], rotation=45)
    plt.legend()
    plt.grid(True, which="both", ls="--", alpha=0.3)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run_experiment()