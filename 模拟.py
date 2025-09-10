import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def a(n):
    randoms = np.random.uniform(-1, 1, size=n)
    return np.sum(randoms ** 2) / n


def b(n):
    randoms1 = np.random.uniform(-1, 1, size=n)
    randoms2 = np.random.uniform(-1, 1, size=n)
    eps = 1e-8
    return np.sum(((randoms1 - randoms2) / (randoms1 + randoms2 + eps))**2) / n


N = 1000
lists = [10, 100, 1000]

for i in lists:
    x = np.arange(N)
    y = []
    y2 = []
    for j in range(N):
        y.append(b(i))
        y2.append(b(i))

    plt.figure(figsize=(12, 8))
    plt.plot(x, y2)
    plt.xlabel('采样序号')
    plt.ylabel(f'A({i})')
    plt.show()
    y_array = np.array(y)

    # 计算理论参数
    # 对于均匀分布U(0,1):
    # E[X^2] = ∫x^2 dx from 0 to 1 = 1/3
    # Var[X^2] = E[X^4] - (E[X^2])^2 = ∫x^4 dx - (1/3)^2 = 1/5 - 1/9 = 4/45
    theoretical_mean = 1 / 3
    theoretical_variance = 4 / 45 / i  # 根据中心极限定理，方差缩小n倍
    theoretical_std = np.sqrt(theoretical_variance)

    # 计算实际统计量
    actual_mean = np.mean(y_array)
    actual_std = np.std(y_array)

    # 创建图形
    plt.figure(figsize=(12, 8))

    # 绘制直方图（显示出现次数）
    counts, bins, patches = plt.hist(y_array, bins=30, alpha=0.7, color='skyblue',
                                     edgecolor='black', label=f'经验分布 (n={i})')

    # 绘制理论正态分布曲线（需要转换为出现次数）
    x = np.linspace(bins[0], bins[-1], 1000)
    theoretical_pdf = norm.pdf(x, theoretical_mean, theoretical_std)

    # 将概率密度转换为出现次数：pdf * 总样本数 * 箱宽
    bin_width = bins[1] - bins[0]
    theoretical_counts = theoretical_pdf * N * bin_width

    plt.plot(x, theoretical_counts, 'r-', linewidth=3, label='中心极限定理预测')

    # 设置标题和标签
    plt.title(f'n = {i} 时 A(N) 的分布 (N={N}次采样)', fontsize=16)
    plt.xlabel('A(N) 值', fontsize=14)
    plt.ylabel('出现次数', fontsize=14)
    plt.legend(fontsize=12)

    # 添加网格
    plt.grid(alpha=0.3, linestyle='--')

    # 添加统计信息文本框
    text_str = f'''理论参数:
均值 μ = {theoretical_mean:.4f}
标准差 σ = {theoretical_std:.4f}

实际统计:
均值 = {actual_mean:.4f}
标准差 = {actual_std:.4f}

样本数: {N}
每次计算使用: {i} 个均匀分布随机数'''

    plt.text(0.02, 0.98, text_str, transform=plt.gca().transAxes, fontsize=10,
             verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

    plt.tight_layout()
    plt.show()

    # 打印详细统计信息
    print(f"=== n = {i} 的统计结果 ===")
    print(f"理论均值: {theoretical_mean:.6f}")
    print(f"实际均值: {actual_mean:.6f}")
    print(f"理论标准差: {theoretical_std:.6f}")
    print(f"实际标准差: {actual_std:.6f}")
    print(f"均值误差: {abs(actual_mean - theoretical_mean):.6f}")
    print(f"标准差误差: {abs(actual_std - theoretical_std):.6f}")
    print("=" * 50)