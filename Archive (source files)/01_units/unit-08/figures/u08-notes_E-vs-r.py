"""E(r) by region for three Gauss's-law cases, normalised to E(R) = 1."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

r = np.linspace(0, 3, 600)
cases = [
    ("Uniform insulating sphere", np.where(r < 1, r, 1/np.maximum(r, 1e-9)**2), r"$\propto r$", r"$\propto 1/r^2$"),
    (r"Sphere with $\rho = Ar$", np.where(r < 1, r**2, 1/np.maximum(r, 1e-9)**2), r"$\propto r^2$", r"$\propto 1/r^2$"),
    ("Uniform long cylinder", np.where(r < 1, r, 1/np.maximum(r, 1e-9)), r"$\propto r$", r"$\propto 1/r$"),
    ("Conducting sphere / thin shell", np.where(r < 1, 0, 1/np.maximum(r, 1e-9)**2), r"$0$", r"$\propto 1/r^2$"),
]
fig, axes = plt.subplots(1, 4, figsize=(12, 2.9), sharey=True)
for ax, (title, E, lin, lout) in zip(axes, cases):
    inside = r < 1
    ax.plot(r[inside], E[inside], color="#1f5fbf", lw=2)
    ax.plot(r[~inside], E[~inside], color="#1f5fbf", lw=2)
    if title.startswith("Conducting"):
        ax.plot([1, 1], [0, 1], ls=":", color="gray")
        ax.plot(1, 0, "o", mfc="white", mec="#1f5fbf"); ax.plot(1, 1, "o", color="#1f5fbf")
        ax.annotate("jump at the\ncharged surface", (1, 0.55), (1.45, 0.75), fontsize=8,
                    arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.axvline(1, color="gray", lw=0.6, ls="--")
    ax.text(0.5, 1.12, lin, ha="center", fontsize=10)
    ax.text(2.1, 0.55 if "cylinder" in title else 0.35, lout, ha="center", fontsize=10)
    ax.set_title(title, fontsize=10)
    ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "R", "2R", "3R"])
    ax.set_xlabel("distance from centre/axis, $r$")
    ax.set_ylim(0, 1.3); ax.set_xlim(0, 3)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("$E\\,/\\,E(R)$")
fig.tight_layout()
for ext in ("svg", "png"):
    fig.savefig(f"u08-notes_E-vs-r.{ext}", dpi=130)
