"""Answer sketches for the ampere_loops drill (Problems 4, 5, 7, 8)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10})
out = __file__.rsplit("/", 1)[0] + "/"

def style(ax, title, xt, yl):
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xticks([v for v, _ in xt]); ax.set_xticklabels([s for _, s in xt])
    ax.set_xlabel("distance from axis $r$"); ax.set_ylabel(yl); ax.set_title(title, fontsize=10)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

fig, axs = plt.subplots(2, 2, figsize=(9.5, 6.4))
# P4 uniform cylinder, R = 2 mm, I = 8 A; B in units of 1e-4 T
ax = axs[0, 0]
r1 = np.linspace(0, 2, 50); r2 = np.linspace(2, 8, 120)
ax.plot(r1, 4 * r1, "b", lw=2); ax.plot(r2, 16 / r2, "b", lw=2)
ax.plot([1, 4], [4, 4], "ro", ms=4); ax.axhline(4, color="r", ls=":", lw=1)
ax.set_yticks([4, 8]); ax.set_yticklabels(["0.40", "0.80"])
style(ax, "P4: uniform wire", [(0, "0"), (1, "1"), (2, "$R$ = 2"), (4, "4"), (8, "8")], "$B$ (mT)")
ax.set_xlabel("$r$ (mm)")
# P5 coax, CCW positive; units mu0 I/(2 pi a), take b = 2.5a
ax = axs[0, 1]
a, b = 1, 2.5
r1 = np.linspace(0, a, 40); r2 = np.linspace(a, b, 60); r3 = np.linspace(b, 5, 80)
ax.plot(r1, r1 / a, "b", lw=2); ax.plot(r2, 1 / r2, "b", lw=2); ax.plot(r3, -1 / r3, "b", lw=2)
ax.plot([b, b], [1 / b, -1 / b], "b:", lw=1.2)
ax.set_yticks([-1 / b, 0, 1 / b, 1]); ax.set_yticklabels([r"$-\frac{\mu_0 I}{2\pi b}$", "0", r"$\frac{\mu_0 I}{2\pi b}$", r"$\frac{\mu_0 I}{2\pi a}$"])
style(ax, "P5: coax (CCW taken as +)", [(0, "0"), (a, "$a$"), (b, "$b$")], "$B$ (CCW +)")
# P7 J0(1 - r/R); units mu0 J0 R
ax = axs[1, 0]
r1 = np.linspace(0, 1, 80); r2 = np.linspace(1, 3, 80)
ax.plot(r1, r1 / 2 - r1**2 / 3, "b", lw=2); ax.plot(r2, 1 / (6 * r2), "b", lw=2)
ax.plot(0.75, 3 / 16, "ro", ms=4); ax.annotate("max at $3R/4$", (0.75, 3 / 16), (1.25, 0.13), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_yticks([1 / 6, 3 / 16]); ax.set_yticklabels([r"$\frac{\mu_0 J_0 R}{6}$", r"$\frac{3\mu_0 J_0 R}{16}$"])
style(ax, r"P7: $J = J_0(1 - r/R)$", [(0, "0"), (0.75, "$3R/4$"), (1, "$R$"), (2, "$2R$"), (3, "$3R$")], "$B$")
# P8 wire + alpha/r shell, b = 2a; units mu0 I/(2 pi a)
ax = axs[1, 1]
a, b = 1, 2
r1 = np.linspace(0.25, a, 60); r2 = np.linspace(a, b, 60); r3 = np.linspace(b, 3, 30)
ax.plot(r1, 1 / r1, "b", lw=2); ax.plot(r2, (b - r2) / (r2 * (b - a)), "b", lw=2); ax.plot(r3, 0 * r3, "b", lw=2)
ax.set_ylim(0, 4.2)
ax.set_yticks([1]); ax.set_yticklabels([r"$\frac{\mu_0 I}{2\pi a}$"])
style(ax, r"P8: wire + shell with $J=\alpha/r$", [(0, "0"), (a, "$a$"), (b, "$b$"), (3, "")], "$B$")
fig.tight_layout(); fig.savefig(out + "ampere_loops_ans_sketches.svg"); fig.savefig(out + "ampere_loops_ans_sketches.png", dpi=130)
