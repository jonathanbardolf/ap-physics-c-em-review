"""Answer plot for linearization Problem 5: F vs 1/r^2 with best-fit line."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
out = __file__.rsplit("/", 1)[0] + "/"
rcm = np.array([3.0, 4.0, 5.0, 6.0, 7.0, 8.0]); FmN = np.array([25.6, 14.1, 9.4, 6.4, 5.0, 3.7])
X = 1 / (rcm / 100) ** 2; m, b = np.polyfit(X, FmN, 1)
fig, ax = plt.subplots(figsize=(5.5, 3.6))
ax.plot(X, FmN, "ko", ms=5, label="data")
xx = np.linspace(0, 1200, 10); ax.plot(xx, m * xx + b, "b-", lw=1.5, label="best-fit line")
for xp in (200, 1000):
    ax.plot(xp, m * xp + b, "bs", mfc="none", ms=8)
ax.annotate("(200, 4.7)", (200, m * 200 + b), textcoords="offset points", xytext=(10, -14), color="b")
ax.annotate("(1000, 23.0)", (1000, m * 1000 + b), textcoords="offset points", xytext=(-90, 4), color="b")
ax.set_xlabel(r"$1/r^2$ (m$^{-2}$)"); ax.set_ylabel("$F$ (mN)")
ax.set_xlim(0, 1200); ax.set_ylim(0, 30); ax.grid(alpha=0.35); ax.legend(loc="upper left", frameon=False)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(out + "linearization_ans_p5.svg"); fig.savefig(out + "linearization_ans_p5.png", dpi=150)
print(m, b, X, m*200+b, m*1000+b)
