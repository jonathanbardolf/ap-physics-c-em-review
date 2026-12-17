"""Figures for field_by_region drill + answer key."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10})
out = __file__.rsplit("/", 1)[0] + "/"

def style(ax, xt, xl, yl):
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xticks([v for v, _ in xt]); ax.set_xticklabels([s for _, s in xt])
    ax.set_yticks([]); ax.set_xlabel(xl); ax.set_ylabel(yl)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

# Problem 7 given graph
fig, ax = plt.subplots(figsize=(5, 3))
r1 = np.linspace(0, 1, 50); r2 = np.linspace(1, 2, 80); r3 = np.linspace(2, 4, 80)
ax.plot(r1, r1, "b", lw=2); ax.plot(r2, 1 / r2**2, "b", lw=2); ax.plot(r3, 2 / r3**2, "b", lw=2)
ax.plot([2, 2], [0.25, 0.5], "b:", lw=1.2)
ax.plot(1, 1, "bo", ms=3)
ax.set_yticks([0.25, 0.5, 1]); ax.set_yticklabels(["$E_0/4$", "$E_0/2$", "$E_0$"])
ax.set_xticks([0, 1, 2, 3, 4]); ax.set_xticklabels(["0", "$R$", "$2R$", "$3R$", "$4R$"])
ax.set_xlabel("distance from centre $r$"); ax.set_ylabel("radial field $E$")
ax.grid(alpha=0.3); ax.set_xlim(0, 4.1); ax.set_ylim(0, 1.15)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(out + "field_by_region_p7_graph.svg"); fig.savefig(out + "field_by_region_p7_graph.png", dpi=150)

# Answer sketches: P2, P3, P4, P6
fig, axs = plt.subplots(2, 2, figsize=(9, 6))
ax = axs[0, 0]
ax.plot(r1, r1, "b", lw=2); r = np.linspace(1, 3, 80); ax.plot(r, 1 / r**2, "b", lw=2)
style(ax, [(0, "0"), (1, "$R$"), (2, "$2R$"), (3, "$3R$")], "$r$", "$E$")
ax.set_yticks([1]); ax.set_yticklabels([r"$kQ/R^2$"]); ax.set_title("P2: linear inside, $1/r^2$ outside, no jump", fontsize=9)
ax = axs[0, 1]
a, b, c = 1, 2, 2.6
ra = np.linspace(a, b, 60); rc = np.linspace(c, 4, 60)
ax.plot([0, a], [0, 0], "b", lw=2); ax.plot(ra, 2 / ra**2, "b", lw=2)
ax.plot([b, c], [0, 0], "b", lw=2); ax.plot(rc, 1 / rc**2, "b", lw=2)
for x0, y0 in [(a, 2), (b, 0.5), (c, 1 / c**2)]: ax.plot([x0, x0], [0, y0], "b:", lw=1)
style(ax, [(0, "0"), (a, "$a$"), (b, "$b$"), (c, "$c$")], "$r$", "$E$")
ax.set_yticks([2, 0.5, 1 / c**2]); ax.set_yticklabels([r"$2kQ/a^2$", r"$2kQ/b^2$", r"$kQ/c^2$"])
ax.set_title("P3: jumps at $a$, $b$, $c$ (surface charges)", fontsize=9)
ax = axs[1, 0]
ra = np.linspace(1, 2, 60); rb = np.linspace(2, 4, 60)
ax.plot([0, 1], [0, 0], "b", lw=2); ax.plot(ra, 1 / ra, "b", lw=2); ax.plot(rb, -1 / rb, "b", lw=2)
ax.plot([1, 1], [0, 1], "b:", lw=1); ax.plot([2, 2], [0.5, -0.5], "b:", lw=1)
style(ax, [(0, "0"), (1, "$a$"), (2, "$b$")], "$r$", "$E_r$ (+ = outward)")
ax.set_yticks([1, 0.5, -0.5]); ax.set_yticklabels([r"$\frac{\lambda}{2\pi\varepsilon_0 a}$", r"$\frac{\lambda}{2\pi\varepsilon_0 b}$", r"$-\frac{\lambda}{2\pi\varepsilon_0 b}$"])
ax.set_title("P4: $1/r$ between, flips sign (inward) outside $b$", fontsize=9)
ax = axs[1, 1]
r1 = np.linspace(0, 1, 60); r2 = np.linspace(1, 2, 60)
ax.plot(r1, r1**2, "b", lw=2); ax.plot(r2, 1 / r2**2, "b", lw=2); ax.plot([2, 3], [0, 0], "b", lw=2)
ax.plot([2, 2], [0, 0.25], "b:", lw=1)
style(ax, [(0, "0"), (1, "$R$"), (2, "$2R$"), (3, "$3R$")], "$r$", "$E$")
ax.set_yticks([1, 0.25]); ax.set_yticklabels([r"$\frac{\rho_0R}{4\varepsilon_0}$", r"$\frac{\rho_0R}{16\varepsilon_0}$"])
ax.set_title("P6: $r^2$ (curving up), then $1/r^2$, drops to 0 at $2R$", fontsize=9)
fig.tight_layout(); fig.savefig(out + "field_by_region_ans_sketches.svg"); fig.savefig(out + "field_by_region_ans_sketches.png", dpi=150)
