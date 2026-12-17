"""Answer sketch for potential_integration P2: E(r) and V(r), sphere a (+Q) in shell b..c (-Q)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
out = __file__.rsplit("/", 1)[0] + "/"
K, Q, a, b, c = 8.99e9, 3.0e-9, 0.02, 0.05, 0.06
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.2))
ra = np.linspace(a, b, 100)
ax1.plot([0, a * 100], [0, 0], "b", lw=2); ax1.plot(ra * 100, K * Q / ra**2 / 1e3, "b", lw=2)
ax1.plot([b * 100, 8], [0, 0], "b", lw=2)
ax1.plot([a * 100] * 2, [0, K * Q / a**2 / 1e3], "b:", lw=1); ax1.plot([b * 100] * 2, [0, K * Q / b**2 / 1e3], "b:", lw=1)
ax1.set_xlabel("$r$ (cm)"); ax1.set_ylabel("$E$ (kV/m)"); ax1.set_title("E: jumps at $a$ and $b$", fontsize=9)
V = K * Q * (1 / ra - 1 / b)
ax2.plot([0, a * 100], [V[0]] * 2, "r", lw=2); ax2.plot(ra * 100, V, "r", lw=2); ax2.plot([b * 100, 8], [0, 0], "r", lw=2)
ax2.annotate(f"{V[0]:.0f} V", (a * 100, V[0]), textcoords="offset points", xytext=(5, 3))
ax2.set_xlabel("$r$ (cm)"); ax2.set_ylabel("$V$ (V)"); ax2.set_title("V: continuous, flat where $E=0$", fontsize=9)
for ax in (ax1, ax2):
    ax.set_xticks([0, 2, 5, 6, 8]); ax.grid(alpha=0.3)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(out + "potential_integration_ans_p2.svg"); fig.savefig(out + "potential_integration_ans_p2.png", dpi=150)
