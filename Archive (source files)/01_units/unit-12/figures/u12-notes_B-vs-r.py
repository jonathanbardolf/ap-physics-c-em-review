"""B(r) by region for Ampere's-law cases, normalised to B(R) = 1 (or B(a) = 1 for coax)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

r = np.linspace(1e-4, 3, 900)
a, b, c = 1.0, 1.8, 2.2
coax = np.where(r < a, r / a, np.where(r < b, a / r, np.where(r < c, (a / r) * (c**2 - r**2) / (c**2 - b**2), 0)))
cases = [
    (r"Long wire, uniform $J$", np.where(r < 1, r, 1 / r), [(0.5, 1.1, r"$\propto r$"), (2.1, 0.62, r"$\propto 1/r$")], [1]),
    (r"Long wire, $J=\alpha r$", np.where(r < 1, r**2, 1 / r), [(0.45, 1.1, r"$\propto r^2$"), (2.1, 0.62, r"$\propto 1/r$")], [1]),
    ("Coaxial cable (core $+I$, shell $-I$)", coax, [(0.45, 1.1, r"$\propto r$"), (1.4, 0.85, r"$\propto 1/r$"), (2.6, 0.12, "0")], [a, b, c]),
]
fig, axes = plt.subplots(1, 3, figsize=(10.5, 2.9), sharey=True)
for ax, (title, B, labels, edges) in zip(axes, cases):
    ax.plot(r, B, color="#1f5fbf", lw=2)
    for e in edges:
        ax.axvline(e, color="gray", lw=0.6, ls="--")
    for (xx, yy, t) in labels:
        ax.text(xx, yy, t, ha="center", fontsize=10)
    ax.set_title(title, fontsize=10)
    if len(edges) == 1:
        ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "R", "2R", "3R"])
    else:
        ax.set_xticks([0, a, b, c]); ax.set_xticklabels(["0", "a", "b", "c"])
    ax.set_xlabel("distance from axis, $r$")
    ax.set_ylim(0, 1.3); ax.set_xlim(0, 3)
axes[0].set_ylabel(r"$B$ / $B$(surface)", fontsize=9)
fig.text(0.5, -0.04, "B is continuous everywhere (no surface currents); it peaks at the conductor's surface.", ha="center", fontsize=9)
fig.tight_layout()
fig.savefig("u12-notes_B-vs-r.svg", bbox_inches="tight")
fig.savefig("u12-notes_B-vs-r.png", dpi=110, bbox_inches="tight")
