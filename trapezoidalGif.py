import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import os

# ==============================
# フォルダ作成
# ==============================
os.makedirs("./img/gif", exist_ok=True)
os.makedirs("./img/png", exist_ok=True)

# ==============================
# 関数と積分区間
# ==============================


def f(x):
    return x * np.exp(-x)


a, b = 0.0, 1.0

# 刻み幅 N
N_values = [1, 2, 3, 4, 5, 10, 20, 30, 40, 50]
# 真値： ∫₀¹ x e^{-x} dx = 1 - 2/e
true_value = 1.0 - 2.0 / np.e

# XXXXX 台形公式 XXXXX


def trapezoidal_rule(f, a, b, N):
    x = np.linspace(a, b, N + 1)
    y = f(x)
    h = (b - a) / N
    return h * (0.5 * y[0] + y[1:-1].sum() + 0.5 * y[-1])


# プロット用データ
x_fine = np.linspace(a, b, 400)
y_fine = f(x_fine)

fig, ax = plt.subplots(figsize=(8, 4))

# ==============================
# 描画関数
# ==============================


def update(frame):
    ax.clear()

    N = N_values[frame]
    x = np.linspace(a, b, N + 1)
    y = f(x)
    approx = trapezoidal_rule(f, a, b, N)
    error = abs(true_value - approx)

    # f(x) の滑らかなグラフ
    ax.plot(x_fine, y_fine, label="f(x) = x * exp(-x)")

    # 台形部分
    for i in range(N):
        xs = [x[i], x[i], x[i+1], x[i+1]]
        ys = [0, y[i], y[i+1], 0]
        ax.fill(xs, ys, alpha=0.3)

    ax.plot(x, y, "o-", label="Trapezoid nodes")

    ax.set_xlim(a, b)
    ax.set_ylim(-0.05, 0.5)

    ax.set_title(
        f"Trapezoidal Rule f(x) = x * exp(-x) [{a},{b}]\n"
        f"N = {N}, Approx = {approx:.6f}, True = {true_value:.6f}, Error = {error:.2e}"
    )
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.legend(loc="upper right")
    ax.grid(True)

    # ★ フレーム画像を保存
    fig.savefig(f"./img/png/frame_{frame:03d}.png", dpi=150)


# ==============================
# アニメーション生成
# ==============================
anim = FuncAnimation(
    fig,
    update,
    frames=len(N_values),
    interval=1000,
    repeat=True
)

gif_path = "./img/gif/trapezoid_xexp.gif"
anim.save(gif_path, writer=PillowWriter(fps=1))

print(f"Saved GIF: {gif_path}")
print("Saved PNG frames: ./img/png/frame_000.png ...")
