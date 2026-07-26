# Monte Carlo: Expected Value of the First Increasing Draw

<p align="center">
  <b>𝔼[X<sub>τ</sub>] = 2 − e/2 ≈ 0.640859</b>
</p>

Draw i.i.d. random numbers from Uniform(0, 1) sequentially. Stop the **first time** a draw exceeds the previous one. What is the expected value of that final number?

---

## Problem

$$X_1, X_2, X_3, \ldots \sim \text{Uniform}(0, 1)$$

**Stopping rule:** Stop at step $n$ if $X_n > X_{n-1}$. Let $\tau = \min\{n \ge 2 : X_n > X_{n-1}\}$.

**Goal:** Find $\mathbb{E}[X_\tau]$, the expected value of the final draw.

---

## Theoretical Derivation: Why $2 - e/2$?

Three independent approaches, all converging to the same answer.

---

### Method 1: Integral Equation (Markov Property)

Define $f(a) = \mathbb{E}[X_\tau \mid \text{the previous draw was } a]$.

Draw the next number $Y \sim \text{Uniform}(0, 1)$:

- **If $Y > a$** (probability $1-a$): stop. Since $Y \mid Y>a \sim \text{Uniform}(a,1)$, its conditional mean is $\frac{1+a}{2}$.
- **If $Y \le a$** (probability $a$): continue. $Y$ is uniform on $[0,a]$, so the expected final value is $\frac{1}{a}\int_0^a f(y)\,dy$.

Hence:

$$f(a) = (1-a)\frac{1+a}{2} + \int_0^a f(y)\,dy = \frac{1-a^2}{2} + \int_0^a f(y)\,dy$$

Differentiate (Fundamental Theorem of Calculus):

$$f'(a) = -a + f(a) \quad\Longrightarrow\quad f'(a) - f(a) = -a$$

This is a first-order linear ODE. Integrating factor $e^{-a}$:

$$\frac{d}{da}\big(e^{-a}f(a)\big) = -a e^{-a}$$

Integrate (by parts, $\int a e^{-a}da = -e^{-a}(a+1)$):

$$e^{-a}f(a) = e^{-a}(a+1) + C \quad\Longrightarrow\quad f(a) = a + 1 + C e^a$$

**Boundary condition:** When $a = 1$, no further draw can exceed it, so the $(1-a^2)/2$ term vanishes:

$$f(1) = \int_0^1 f(y)\,dy$$

Left: $f(1) = 2 + Ce$. Right: $\int_0^1(y+1+Ce^y)\,dy = \frac{3}{2} + C(e-1)$.

$$2 + Ce = \frac{3}{2} + C(e-1) \;\Longrightarrow\; 2 = \frac{3}{2} - C \;\Longrightarrow\; C = -\frac{1}{2}$$

$$\boxed{f(a) = a + 1 - \frac{e^a}{2}}$$

The first draw $X_1 \sim \text{Uniform}(0,1)$, so:

$$\boxed{\mathbb{E}[X_\tau] = \int_0^1 f(a)\,da = \left[\frac{a^2}{2} + a - \frac{e^a}{2}\right]_0^1 = 2 - \frac{e}{2} \approx 0.64085908577}$$

---

### Method 2: Stopping-Time Distribution + Order Statistics

Work directly with the stopping time $\tau$ without introducing $f(a)$.

#### 2.1 Distribution of $\tau$

The process stops at $n$ iff:
1. The first $n-1$ draws are non-increasing: $X_1 \ge X_2 \ge \cdots \ge X_{n-1}$
2. $X_n > X_{n-1}$

By symmetry, all $(n-1)!$ orderings of i.i.d. uniforms are equally likely:

$$\mathbb{P}(X_1 \ge \cdots \ge X_{n-1}) = \frac{1}{(n-1)!}$$

Conditional on non-increasing, $(X_1,\ldots,X_{n-1})$ are the descending order statistics, so $X_{n-1}$ is the minimum, with Beta(1, n−1) density:

$$f_{X_{n-1} \mid \text{non-inc}}(s) = (n-1)(1-s)^{n-2}$$

Given $X_{n-1}=s$, the probability $X_n > s$ is $1-s$. Therefore:

$$\mathbb{P}(\tau = n) = \frac{1}{(n-1)!}\int_0^1 (1-s) \cdot (n-1)(1-s)^{n-2}\,ds = \frac{n-1}{n!}$$

Check: $\sum_{n=2}^{\infty} \frac{n-1}{n!} = 1$. ✓  
Expected stopping time: $\mathbb{E}[\tau] = \sum n\cdot\frac{n-1}{n!} = e \approx 2.718$ draws.

#### 2.2 Conditional Expectation of $X_\tau$

Given $\tau=n$, Bayes' rule gives the conditional density of $X_{n-1}$:

$$f_{X_{n-1} \mid \tau=n}(s) = n(1-s)^{n-1} \quad (\text{Beta}(1,n))$$

Given $X_{n-1}=s$ and $X_n > s$, we have $X_n \mid X_n>s \sim \text{Uniform}(s,1)$ with mean $\frac{1+s}{2}$:

$$\begin{aligned}
\mathbb{E}[X_\tau \mid \tau = n] &= \int_0^1 \frac{1+s}{2} \cdot n(1-s)^{n-1}\,ds \\
&= \frac{n}{2}\left[\frac{1}{n} + B(2,n)\right]
 = \frac{n+2}{2(n+1)}
\end{aligned}$$

#### 2.3 Law of Total Expectation

$$\mathbb{E}[X_\tau] = \sum_{n=2}^{\infty} \frac{n+2}{2(n+1)} \cdot \frac{n-1}{n!}$$

The summand simplifies via partial fractions:

$$\frac{(n+2)(n-1)}{2(n+1)n!} = \frac{1}{2}\!\left[\frac{1}{(n-1)!} - \frac{1}{(n+1)!}\right]$$

Sum over $n=2$ to $\infty$:

$$\sum_{n=2}^\infty \frac{1}{(n-1)!} = e-1, \qquad \sum_{n=2}^\infty \frac{1}{(n+1)!} = e - \frac{5}{2}$$

$$\boxed{\mathbb{E}[X_\tau] = \frac{1}{2}\Big[(e-1) - \big(e - \tfrac{5}{2}\big)\Big] = 2 - \frac{e}{2}}$$

---

### Method 3: Geometric View — Contracting Random Walk in the Unit Square

Think of each step as a point $(x_{k-1}, x_k)$ in the unit square $[0,1]^2$:

- Above the diagonal ($x_k > x_{k-1}$) → **stop**
- Below the diagonal ($x_k \le x_{k-1}$) → **continue**, with the search rectangle shrinking to $[0, x_k] \times [0,1]$

This is a *contracting random walk*: the x-coordinate shrinks each step until a point lands above the diagonal, at which point its y-coordinate is the answer $X_\tau$.

The process state depends only on the current x-coordinate (the previous draw), which is exactly the $f(a)$ of Method 1. The integral equation $f(a) = \frac{1-a^2}{2} + \int_0^a f(y)\,dy$ describes the expected final y-coordinate when sampling uniformly from the rectangle $[0,a]\times[0,1]$: if above the diagonal, take the y-coordinate; otherwise, recurse in a narrower rectangle.

---

## Monte Carlo Simulation

### Core Logic

```python
def single_experiment():
    prev = random.random()          # x1
    while True:
        curr = random.random()      # x2, x3, ...
        if curr > prev:             # stop when current > previous
            return curr
        prev = curr
```

Average the final $X_n$ over $N$ independent trials to obtain the Monte Carlo estimate.

### Experiment Scale

Cumulative design: run **1,000,000** trials once, compute running averages at 46 checkpoints spanning 5 orders of magnitude:

| Scale | Range | Count |
|---|---|---|
| Tens | 10–90 | 9 |
| Hundreds | 100–900 | 9 |
| Thousands | 1,000–9,000 | 9 |
| Ten-thousands | 10,000–90,000 | 9 |
| Hundred-thousands | 100,000–900,000 | 9 |
| Million | 1,000,000 | 1 |

### Technical Notes

- **RNG:** Python `random.random()` (Mersenne Twister, period $2^{19937}-1$)
- **Seed:** 42 for reproducibility
- **Cost:** ~1M trials × 2.718 draws/trial ≈ 2.72M `random()` calls
- **Strategy:** Cumulative — all trials run once, each N uses the first N results

---

## Experimental Results

> Data from `monte_carlo_results.csv`, generated with `random.seed(42)`.

### Error by Order of Magnitude

Monte Carlo error scales as $O(1/\sqrt{N})$. Grouping 46 checkpoints by magnitude and comparing with the theoretical bound:

| Magnitude | N Range | Max Error | Avg Error | $1/\sqrt{N_{\text{median}}}$ |
|---|---|---|---|---|
| $10^1$ | 10–90 | 0.121650 | 0.053008 | 0.141421 |
| $10^2$ | 100–900 | 0.013695 | 0.009291 | 0.044721 |
| $10^3$ | 1,000–9,000 | 0.004932 | 0.001142 | 0.014142 |
| $10^4$ | 10,000–90,000 | 0.001575 | 0.000613 | 0.004472 |
| $10^5$ | 100,000–900,000 | 0.000962 | 0.000266 | 0.001414 |
| $10^6$ | 1,000,000 | 0.000213 | 0.000213 | 0.001000 |

**Observations:**
- Average error tracks $1/\sqrt{N}$ closely across all magnitudes
- Each 100× increase in N reduces error by ~10×, matching $\sqrt{100} = 10$
- Within each magnitude, natural Monte Carlo fluctuation is visible

### Convergence Milestones

| Error < | Achieved at N | Estimate | Relative Accuracy |
|---|---|---|---|
| 0.01 | 200 | 0.633350 | 98.83 % |
| 0.005 | 900 | 0.645855 | 99.22 % |
| 0.001 | 3,000 | 0.641631 | 99.88 % |
| 0.0005 | 5,000 | 0.640504 | 99.94 % |
| 0.0001 | 20,000 | 0.640948 | 99.99 % |

**Key takeaway:** ~3,000 trials suffice for 0.1 % accuracy; ~20,000 trials for 0.01 %. Each 10× precision gain requires 100× more trials — the $O(1/\sqrt{N})$ signature of Monte Carlo.

### Best & Worst Single Estimates

| | N | Estimate | Error |
|---|---|---|---|
| **Best** | 60,000 | 0.64086881 | 0.00000972 |
| **Worst** | 10 | 0.51920919 | 0.12164989 |

The best estimate occurs at N = 60,000, not at N = 1,000,000 — a reminder that Monte Carlo error oscillates around the truth rather than decaying monotonically.

### Final Result

```
N = 1,000,000
Estimate       = 0.64064596
Error          = 0.00021312
Relative error = 0.0333 %
```

After one million trials, the Monte Carlo estimate differs from $2 - e/2$ by only **0.0002** (0.033 %). The convergence plot `monte_carlo_convergence.png` visualizes this approach to the theoretical limit.

---

## How to Run

```bash
cd /path/to/repo
python monte_carlo_expect.py
```

Or with the exact conda environment:

```bash
conda activate py310
python monte_carlo_expect.py
```

### Output Files

| File | Contents |
|---|---|
| `monte_carlo_convergence.png` | Convergence plot (log-scale x-axis, theoretical reference line) |
| `monte_carlo_results.csv` | All data points: N, Estimate, Error, Theoretical |

---

## Dependencies

- Python 3.10+
- `matplotlib`
- Standard library: `random`, `math`, `csv`, `sys`

---

---

# 蒙特卡洛：首个递增抽取值的数学期望

<p align="center">
  <b>𝔼[X<sub>τ</sub>] = 2 − e/2 ≈ 0.640859</b>
</p>

在 $[0,1]$ 上独立均匀随机取数，直到某次取到的数**大于**前一次——最终那个数的期望是多少？

---

## 问题描述

$$X_1, X_2, X_3, \ldots \sim \text{Uniform}(0, 1)$$

**停止条件：** 当第 $n$ 次取到的数大于前一次时停止，即 $X_n > X_{n-1}$。记 $\tau = \min\{n \ge 2 : X_n > X_{n-1}\}$。

**求：** 最终停止时 $X_\tau$ 的数学期望。

---

## 理论推导：为什么答案是 $2 - \dfrac{e}{2} \approx 0.640859$？

以下用三种不同的方法推导理论值。

---

### 方法一：积分方程（马尔可夫决策过程）

这是最标准、最简洁的方法。

**定义** $f(a) = \mathbb{E}[\text{最终的 }X_\tau \mid \text{上一个抽到的数是 } a]$。

抽下一个数 $Y \sim \text{Uniform}(0, 1)$：

- **若 $Y > a$**（概率 $1-a$）：停止。此时 $Y$ 在 $[a, 1]$ 上均匀分布，条件期望为 $\frac{1+a}{2}$。
- **若 $Y \le a$**（概率 $a$）：继续。$Y$ 在 $[0, a]$ 上均匀分布，期望为 $\int_0^a f(y) \cdot \frac{1}{a} dy$。

因此：

$$f(a) = (1-a) \cdot \frac{1+a}{2} + a \cdot \frac{1}{a}\int_0^a f(y)\,dy = \frac{1-a^2}{2} + \int_0^a f(y)\,dy$$

对 $a$ 求导（利用微积分基本定理）：

$$f'(a) = -a + f(a) \quad \Longrightarrow \quad f'(a) - f(a) = -a$$

一阶线性常微分方程。积分因子 $e^{-a}$：

$$\frac{d}{da}\big(e^{-a} f(a)\big) = -a e^{-a}$$

积分（分部积分 $\int a e^{-a}da = -e^{-a}(a+1)$）：

$$e^{-a} f(a) = e^{-a}(a+1) + C \quad \Longrightarrow \quad f(a) = a + 1 + C e^a$$

**边界条件：** 当 $a=1$ 时，下一个数不可能 $>1$：

$$f(1) = 0 \cdot \frac{1+1}{2} + \int_0^1 f(y)\,dy = \int_0^1 f(y)\,dy$$

左边：$f(1) = 2 + Ce$

右边：$\int_0^1 (y+1+Ce^y)\,dy = \left[\frac{y^2}{2} + y + Ce^y\right]_0^1 = \frac{3}{2} + C(e-1)$

$$2 + Ce = \frac{3}{2} + C(e-1) \;\Longrightarrow\; 2 = \frac{3}{2} - C \;\Longrightarrow\; C = -\frac{1}{2}$$

因此：

$$\boxed{f(a) = a + 1 - \frac{e^a}{2}}$$

初始 $X_1$ 服从 $\text{Uniform}(0,1)$，故最终答案：

$$\boxed{\mathbb{E}[X_\tau] = \int_0^1 f(a)\,da = \left[\frac{a^2}{2} + a - \frac{e^a}{2}\right]_0^1 = 2 - \frac{e}{2} \approx 0.6408590857704774}$$

---

### 方法二：停时分布 + 顺序统计量直接求和

不引入 $f(a)$，直接从停时 $\tau$ 的概率分布出发。

#### 2.1 停时分布 $\mathbb{P}(\tau = n)$

序列在 $n$ 处停止，意味着：
1. 前 $n-1$ 个数非增（$X_1 \ge X_2 \ge \cdots \ge X_{n-1}$），否则更早就停了
2. $X_n > X_{n-1}$

对于 $n-1$ 个独立同分布的均匀样本，所有 $(n-1)!$ 种排列等可能：

$$\mathbb{P}(X_1 \ge X_2 \ge \cdots \ge X_{n-1}) = \frac{1}{(n-1)!}$$

在此条件下，$(X_1, \ldots, X_{n-1})$ 的联合分布等同于将 $n-1$ 个均匀样本从大到小排列，因此 $X_{n-1}$ 刚好是最小值，其概率密度为 Beta 分布：

$$f_{X_{n-1} \mid \text{非增}}(s) = (n-1)(1-s)^{n-2}, \quad 0 \le s \le 1$$

给定 $X_{n-1}=s$，$X_n > s$ 的概率为 $1-s$。所以：

$$\begin{aligned}
\mathbb{P}(\tau = n) &= \mathbb{P}(\text{非增}) \cdot \mathbb{E}[1 - X_{n-1} \mid \text{非增}] \\
&= \frac{1}{(n-1)!} \int_0^1 (1-s) \cdot (n-1)(1-s)^{n-2}\,ds \\
&= \frac{n-1}{(n-1)!} \int_0^1 (1-s)^{n-1}\,ds = \frac{n-1}{n!}
\end{aligned}$$

验证：$\sum_{n=2}^{\infty} \frac{n-1}{n!} = \sum_{n=2}^{\infty}\left(\frac{1}{(n-1)!} - \frac{1}{n!}\right) = 1$。✓

停时的期望：$\mathbb{E}[\tau] = \sum_{n=2}^{\infty} n \cdot \frac{n-1}{n!} = \sum_{n=2}^{\infty} \frac{1}{(n-2)!} = e$。平均约 **2.718** 次抽取后停止。

#### 2.2 给定 $\tau=n$ 时 $X_\tau$ 的条件期望

给定 $\tau=n$，$X_{n-1}$ 的条件密度（贝叶斯公式）：

$$f_{X_{n-1} \mid \tau=n}(s) = \frac{\frac{1}{(n-1)!} \cdot (n-1)(1-s)^{n-2} \cdot (1-s)}{\frac{n-1}{n!}} = n(1-s)^{n-1}$$

给定 $X_{n-1}=s$ 且 $X_n > s$，$X_n$ 在 $[s, 1]$ 上均匀分布，故 $\mathbb{E}[X_n \mid X_{n-1}=s, X_n > s] = \frac{1+s}{2}$：

$$\begin{aligned}
\mathbb{E}[X_\tau \mid \tau = n] &= \int_0^1 \frac{1+s}{2} \cdot n(1-s)^{n-1}\,ds \\
&= \frac{n}{2}\left[\int_0^1 (1-s)^{n-1}ds + \int_0^1 s(1-s)^{n-1}ds\right] \\
&= \frac{n}{2}\left[\frac{1}{n} + B(2,n)\right] \quad\text{(Beta 积分)} \\
&= \frac{n}{2}\left[\frac{1}{n} + \frac{1}{n(n+1)}\right] = \frac{n+2}{2(n+1)}
\end{aligned}$$

#### 2.3 全期望求和

$$\mathbb{E}[X_\tau] = \sum_{n=2}^{\infty} \frac{n+2}{2(n+1)} \cdot \frac{n-1}{n!}$$

化简被加项：

$$\begin{aligned}
\frac{(n+2)(n-1)}{2(n+1)n!}
&= \frac{1}{2}\left[\frac{n}{n!} + \frac{1}{n!} - \frac{2}{(n+1)!}\right] \quad\text{（部分分式）}\\
&= \frac{1}{2}\left[\frac{1}{(n-1)!} - \frac{1}{(n+1)!}\right]
\end{aligned}$$

对 $n=2$ 到 $\infty$ 求和：

$$\begin{aligned}
\sum_{n=2}^\infty \frac{1}{(n-1)!} &= \sum_{k=1}^\infty \frac{1}{k!} = e-1 \\[4pt]
\sum_{n=2}^\infty \frac{1}{(n+1)!} &= \sum_{k=3}^\infty \frac{1}{k!} = e - \frac{5}{2}
\end{aligned}$$

$$\boxed{\mathbb{E}[X_\tau] = \frac{1}{2}\Big[(e-1) - \big(e - \tfrac{5}{2}\big)\Big] = \frac{1}{2}\Big[\frac{3}{2}\Big] = 2 - \frac{e}{2}}$$

---

### 方法三：几何视角——二维单位正方形中的随机游走

把每次「前一个值 → 下一个值」看作单位正方形 $[0,1]^2$ 中的一个点 $(x_{k-1}, x_k)$。

- 点落在对角线**上方**（$x_k > x_{k-1}$）→ 停止
- 点落在对角线**下方**（$x_k \le x_{k-1}$）→ 继续，但搜索区域缩小到 $[0, x_k] \times [0,1]$

这定义了一个在单位正方形内的**收缩式随机游走**：每次未停止，横坐标就缩减到当前值以下。停止时，最终点的纵坐标 $X_\tau$ 就是答案。

由于每一步的点均匀分布在当前允许的矩形内，这个过程等价于依次生成均匀随机点，直到首次出现一个点在对角线上方。问题的「状态」只有当前横坐标（上一个值），这正是方法一中 $f(a)$ 的直观几何来源。积分方程 $f(a) = \frac{1-a^2}{2} + \int_0^a f(y)dy$ 可理解为：在矩形 $[0,a] \times [0,1]$ 中均匀取点，若在对角线上方则取纵坐标，否则在更窄的矩形中递归。

---

## 蒙特卡洛模拟

### 核心逻辑

```python
def single_experiment():
    prev = random.random()          # x1
    while True:
        curr = random.random()      # x2, x3, ...
        if curr > prev:             # 停止条件
            return curr
        prev = curr
```

每次实验返回最终的 $X_n$。对 $N$ 次实验取平均即得蒙特卡洛估值。

### 实验规模

累积式实验：一次运行从 N=10 直到 N=1,000,000（一百万），覆盖：

| 数量级 | 数据点 |
|---|---|
| 整十 (10–90) | 9 个 |
| 整百 (100–900) | 9 个 |
| 整千 (1,000–9,000) | 9 个 |
| 整万 (10,000–90,000) | 9 个 |
| 整十万 (100,000–900,000) | 9 个 |
| 百万 (1,000,000) | 1 个 |

共 **46 个数据点**，横跨 5 个数量级。

### 技术细节

- **随机数**：Python `random.random()`（Mersenne Twister，周期 $2^{19937}-1$）
- **种子**：`random.seed(42)` 保证可复现
- **计算量**：一百万次实验 × 平均 2.718 次抽取 ≈ 272 万次随机数调用
- **累积策略**：所有试验运行一次（最多到 N=1,000,000），每个 N 取前 N 个结果的平均值

---

## 实验结果分析

> 以下数据来自 `monte_carlo_results.csv`，使用种子 `random.seed(42)` 生成。

### 按数量级的误差统计

蒙卡特罗方法的理论收敛速度为 $O(1/\sqrt{N})$——误差随试验次数的平方根减小。将 46 个数据点按数量级分组，对比实际误差与 $1/\sqrt{N}$ 的理论标度：

| 数量级 | N 范围 | 最大误差 | 平均误差 | $1/\sqrt{N_{\text{中位数}}}$ |
|---|---|---|---|---|
| $10^1$ | 10–90 | 0.121650 | 0.053008 | 0.141421 |
| $10^2$ | 100–900 | 0.013695 | 0.009291 | 0.044721 |
| $10^3$ | 1,000–9,000 | 0.004932 | 0.001142 | 0.014142 |
| $10^4$ | 10,000–90,000 | 0.001575 | 0.000613 | 0.004472 |
| $10^5$ | 100,000–900,000 | 0.000962 | 0.000266 | 0.001414 |
| $10^6$ | 1,000,000 | 0.000213 | 0.000213 | 0.001000 |

**观察：**
- 实际平均误差随数量级递减，趋势与 $1/\sqrt{N}$ 高度吻合
- 每个数量级内，误差存在自然波动（蒙卡特罗的随机性），但数量级之间的跳跃清晰可见
- N 每扩大 100 倍（两个数量级），误差约减小 10 倍，符合 $\sqrt{100} = 10$ 的理论预期

### 收敛里程碑

以误差降到指定阈值为目标，记录首次达标时的 N：

| 误差阈值 | 首次达标 N | 此时的估计值 | 相对精度 |
|---|---|---|---|
| < 0.01 | 200 | 0.633350 | 98.83% |
| < 0.005 | 900 | 0.645855 | 99.22% |
| < 0.001 | 3,000 | 0.641631 | 99.88% |
| < 0.0005 | 5,000 | 0.640504 | 99.94% |
| < 0.0001 | 20,000 | 0.640948 | 99.99% |

**关键结论：** 
- N=200 时误差已降至 0.01 以内，说明即使很少的试验也能给出大致合理的估计
- 达到 0.1% 精度（误差 < 0.001）约需 3,000 次试验
- 达到 0.01% 精度（误差 < 0.0001）约需 20,000 次试验
- 这些数字与蒙特卡洛的 $O(1/\sqrt{N})$ 收敛率一致：精度每提高 10 倍，需要 100 倍的试验次数

### 最佳与最差

| | N | 估计值 | 误差 |
|---|---|---|---|
| **最优单点** | 60,000 | 0.64086881 | 0.00000972 |
| **最差单点** | 10 | 0.51920919 | 0.12164989 |

最优单点出现在 N=60,000 而非 N=1,000,000——这是蒙特卡洛的典型特征：误差并非单调递减，而是围绕理论值上下振荡，振幅随 $1/\sqrt{N}$ 衰减。单次运行的「运气成分」始终存在。

### 最终结果

```
N = 1,000,000
Estimate      = 0.64064596
Error         = 0.00021312
Relative error = 0.0333%
```

一百万次实验后，蒙特卡洛估计值与理论值 $2 - e/2 \approx 0.64085909$ 相差仅 **0.0002**，相对误差约 **0.033%**。收敛图 `monte_carlo_convergence.png` 直观地展示了估计值随 N 增大逐步逼近理论红线的全过程。

---

## 运行方法

```bash
cd /path/to/repo
python monte_carlo_expect.py
```

或使用 conda 环境：

```bash
conda activate py310
python monte_carlo_expect.py
```

### 输出文件

| 文件 | 内容 |
|---|---|
| `monte_carlo_convergence.png` | 收敛图（横轴对数刻度，含理论值 $2-e/2$ 红色虚线参考线） |
| `monte_carlo_results.csv` | 所有数据点：N, Estimate, Error, Theoretical 四列 |

---

## 依赖

- Python 3.10+
- `matplotlib` — 绘图
- 标准库：`random`、`math`、`csv`、`sys`
