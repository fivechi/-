import random
from collections import Counter


def roll_dice(n=6):
    """投掷n个骰子"""
    return [random.randint(1, 6) for _ in range(n)]


def judge_bobing(dice_result):
    """判断博饼结果"""
    counts = Counter(dice_result)
    dice_set = set(dice_result)

    # 检查六勃红（六个4）
    if counts[4] == 6:
        return "六勃红"

    # 检查六勃黑（六个相同但不是4）
    if len(counts) == 1 and 4 not in counts:
        return "六勃黑"

    # 检查状元插金花（四个4 + 两个1）
    if counts[4] == 4 and counts[1] == 2:
        return "状元插金花"

    # 检查五红（五个4）
    if counts[4] == 5:
        return "五红"

    # 检查五子登科（五个相同但不是4）
    if 5 in counts.values() and 4 not in [k for k, v in counts.items() if v == 5]:
        for num, count in counts.items():
            if count == 5:
                return f"五子({num})"

    # 检查对堂（顺子1-6）
    if len(dice_set) == 6 and dice_set == {1, 2, 3, 4, 5, 6}:
        return "对堂"

    # 检查四进（四个相同但不是4）
    if 4 in counts.values() and 4 not in [k for k, v in counts.items() if v == 4]:
        for num, count in counts.items():
            if count == 4:
                return f"四进({num})"

    # 检查三红（三个4）
    if counts[4] == 3:
        return "三红"

    # 检查二举（两个4）
    if counts[4] == 2:
        return "二举"

    # 检查一秀（一个4）
    if counts[4] == 1:
        return "一秀"

    return "无效"

num_simulations=10000000

results = {
        "六勃红": 0, "六勃黑": 0, "状元插金花": 0, "五红": 0,
        "五子(1)": 0, "五子(2)": 0, "五子(3)": 0, "五子(5)": 0, "五子(6)": 0,
        "对堂": 0, "四进(1)": 0, "四进(2)": 0, "四进(3)": 0, "四进(5)": 0, "四进(6)": 0,
        "三红": 0, "二举": 0, "一秀": 0, "无效": 0
    }

for i in range(num_simulations):
    dice = roll_dice()
    result = judge_bobing(dice)

    if result in results:
        results[result] += 1
    else:
        # 处理五子和四进的特定数字
        if result.startswith("五子"):
            num = result[3:-1]
            results[f"五子({num})"] += 1
        elif result.startswith("四进"):
            num = result[4:-1]
            results[f"四进({num})"] += 1

    # 计算概率
probabilities = {}
for key, count in results.items():
    probabilities[key] = count / num_simulations

# 合并五子和四进的总概率
total_wuzi = sum(v for k, v in results.items() if k.startswith("五子"))
total_sijin = sum(v for k, v in results.items() if k.startswith("四进"))

probabilities["五子(总计)"] = total_wuzi / num_simulations
probabilities["四进(总计)"] = total_sijin / num_simulations


def print_results(probabilities, results, num_simulations):
    """打印结果"""
    print(f"模拟次数: {num_simulations:,}")
    print("=" * 50)
    print("奖项\t\t\t次数\t\t概率")
    print("-" * 50)

    # 按奖项等级排序显示
    award_order = [
        "六勃红", "六勃黑", "状元插金花", "五红",
        "五子(1)", "五子(2)", "五子(3)", "五子(5)", "五子(6)", "五子(总计)",
        "对堂",
        "四进(1)", "四进(2)", "四进(3)", "四进(5)", "四进(6)", "四进(总计)",
        "三红", "二举", "一秀", "无效"
    ]

    for award in award_order:
        if award in results:
            count = results[award] if award in results else sum(
                v for k, v in results.items() if k.startswith(award.split('(')[0])
            )
            prob = probabilities[award]
            print(f"{award:15}\t{count:8,}\t{prob:.6f} ({prob * 100:.4f}%)")


print_results(probabilities, results, num_simulations)

# 输出理论概率对比
print("\n" + "=" * 50)
print("理论概率参考:")
print("一秀: ~40.19%")
print("二举: ~20.09%")
print("三红: ~5.36%")
print("四进: ~4.02%")
print("对堂: ~1.54%")
print("状元各类: ~0.43%")
print("无效: ~28.37%")
