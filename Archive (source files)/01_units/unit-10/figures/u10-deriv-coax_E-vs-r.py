"""E(r) for a charged coaxial capacitor (inner +Q at a, outer -Q at b): the CR 2025 Q1 sketch."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

a, b = 1.0, 2.5
r = np.linspace(a, b, 300)
fig, ax = plt.subplots(figsize=(5.2, 2.9))
ax.plot([0, a], [0, 0], color="#1f5fbf", lw=2)
ax.plot(r, a / r, color="#1f5fbf", lw=2)
ax.plot([b, 3.5], [0, 0], color="#1f5fbf", lw=2)
for x, y0, y1 in [(a, 0, 1), (b, a / b, 0)]:
    ax.plot([x, x], [y0, y1], ls=":", color="gray")
ax.plot(a, 0, "o", mfc="white", mec="#1f5fbf"); ax.plot(a, 1, "o", color="#1f5fbf")
ax.plot(b, a / b, "o", color="#1f5fbf"); ax.plot(b, 0, "o", mfc="white", mec="#1f5fbf")
ax.text(0.5, 0.08, "$E=0$\n($Q_{enc}=0$)", ha="center", fontsize=8)
ax.text(1.75, 0.72, r"$E=\dfrac{Q}{2\pi\varepsilon_0 L r}\propto\dfrac{1}{r}$", fontsize=10)
ax.text(3.0, 0.08, "$E=0$\n($Q_{enc}=0$)", ha="center", fontsize=8)
ax.set_xticks([0, a, b]); ax.set_xticklabels(["0", "$a$ (inner)", "$b$ (outer)"])
ax.set_yticks([0, 1]); ax.set_yticklabels(["0", r"$\dfrac{Q}{2\pi\varepsilon_0La}$"])
ax.set_xlabel("distance from axis, $r$"); ax.set_ylabel("$E$")
ax.set_xlim(0, 3.5); ax.set_ylim(0, 1.25)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
for ext in ("svg", "png"):
    fig.savefig(f"u10-deriv-coax_E-vs-r.{ext}", dpi=130)
