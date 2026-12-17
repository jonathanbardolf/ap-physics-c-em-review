"""All matplotlib graphs for unit-12 worked problems (blank answer axes + solution graphs)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name):
    fig.tight_layout(); fig.savefig(H / f"{name}.svg"); fig.savefig(H / f"{name}.png", dpi=110); plt.close(fig)

# --- 06 B(r) for J = J0(1 - r/R) wire + return shell at 2R; units of mu0 J0 R
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.set_xlim(0, 3); ax.set_ylim(0, 0.24)
    ax.set_xticks([0.5, 0.75, 1, 2, 3]); ax.set_xticklabels(["$R/2$", "$3R/4$", "$R$", "$2R$", "$3R$"])
    ax.set_yticks([1/6, 3/16]); ax.set_yticklabels([r"$\frac{\mu_0J_0R}{6}$", r"$\frac{3\mu_0J_0R}{16}$"])
    for yv in (1/6, 3/16): ax.axhline(yv, ls=":", color="gray", lw=0.7)
    ax.set_xlabel("$r$"); ax.set_ylabel("$B$")
    if sol:
        r = np.linspace(0, 1, 300); ax.plot(r, r/2 - r**2/3, lw=2.2, color="C3")
        r2 = np.linspace(1, 2, 300); ax.plot(r2, 1/(6*r2), lw=2.2, color="C3")
        ax.plot([2, 2], [1/12, 0], color="C3", lw=1.2, ls="--"); ax.plot([2, 3], [0, 0], lw=2.2, color="C3")
        ax.plot([0.5, 0.75, 1], [1/6, 3/16, 1/6], "ko", ms=4)
        ax.annotate("max inside the wire", (0.75, 3/16), (1.2, 0.215), arrowprops=dict(arrowstyle="->"))
        ax.annotate(r"$\propto 1/r$", (1.5, 1/9), (1.7, 0.14), arrowprops=dict(arrowstyle="->"))
        ax.annotate("drops to 0 at the shell", (2, 0.002), (2.1, 0.05), arrowprops=dict(arrowstyle="->"))
    save(fig, "u12-wp-06_B-vs-r_" + ("solution" if sol else "axes"))

# --- 08 Helmholtz B(z) in units of mu0 I / R, loops at z = +-R/2
def Bpair(z): return 0.5*((1+(z-0.5)**2)**-1.5 + (1+(z+0.5)**2)**-1.5)
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.set_xlim(-2, 2); ax.set_ylim(0, 0.85)
    ax.set_xticks([-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2]); ax.set_xticklabels(["$-2R$", "", "$-R$", "", "0", "", "$R$", "", "$2R$"])
    ax.set_yticks([0.2, 0.4, 0.6, 0.8]); ax.set_yticklabels([r"$0.2\frac{\mu_0I}{R}$", r"$0.4\frac{\mu_0I}{R}$", r"$0.6\frac{\mu_0I}{R}$", r"$0.8\frac{\mu_0I}{R}$"])
    ax.grid(color="gray", lw=0.4, alpha=0.6); ax.set_xlabel("position $z$ on the axis"); ax.set_ylabel("$B$ on the axis")
    for zl in (-0.5, 0.5): ax.axvline(zl, color="k", lw=0.8, ls="--")
    ax.text(-0.5, 0.82, "loop 1", ha="center", fontsize=9, bbox=dict(fc="white", ec="none")); ax.text(0.5, 0.82, "loop 2", ha="center", fontsize=9, bbox=dict(fc="white", ec="none"))
    if sol:
        z = np.linspace(-2, 2, 600); ax.plot(z, Bpair(z), lw=2.2, color="C3"); ax.plot(0, Bpair(0), "ko", ms=4)
        ax.annotate(r"$B_O=\frac{8\mu_0I}{5\sqrt{5}R}\approx0.72\frac{\mu_0I}{R}$" + "\n(flat maximum)", (0, Bpair(0)), (0.75, 0.52), fontsize=9, arrowprops=dict(arrowstyle="->"))
    save(fig, "u12-wp-08_B-vs-z_" + ("solution" if sol else "axes"))

# --- 09 Bx(y) for the slab, units of mu0 J d
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.set_xlim(-3, 3); ax.set_ylim(-1.4, 1.4)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.set_xticks([-3, -2, -1, 1, 2, 3]); ax.set_xticklabels(["$-3d$", "$-2d$", "$-d$", "$d$", "$2d$", "$3d$"])
    ax.set_yticks([-1, 1]); ax.set_yticklabels([r"$-\mu_0Jd$", r"$+\mu_0Jd$"])
    for yv in (-1, 1): ax.axhline(yv, ls=":", color="gray", lw=0.7)
    ax.set_xlabel("$y$", loc="right"); ax.set_ylabel("$B_x$", loc="top", rotation=0)
    if sol:
        ax.plot([-3, -1, 1, 3], [1, 1, -1, -1], lw=2.2, color="C3", label="slab thickness $2d$ (part C)")
        ax.plot([-3, -2, 2, 3], [1, 1, -1, -1], lw=1.8, ls="--", color="C0", label="thickness $4d$, $J/2$ (part D)")
        ax.plot(0.5, -0.5, "ko", ms=4); ax.plot(0.5, -0.25, "o", mfc="none", mec="C0", ms=6)
        ax.legend(frameon=False, loc="upper right", fontsize=9)
    save(fig, "u12-wp-09_Bx-vs-y_" + ("solution" if sol else "axes"))

# --- 10 blank grid and B vs 1/r solution
fig, ax = plt.subplots(figsize=(6.0, 5.0)); ax.set_xticks(np.arange(0, 21, 1)); ax.set_yticks(np.arange(0, 21, 1))
ax.set_xticklabels([]); ax.set_yticklabels([]); ax.grid(color="gray", lw=0.5); ax.set_xlim(0, 20); ax.set_ylim(0, 20)
ax.tick_params(length=0); save(fig, "u12-wp-10_grid")
r = np.array([1.5, 2.0, 3.0, 4.0, 6.0, 8.0])/100; B = np.array([81.6, 60.9, 40.3, 31.0, 21.1, 15.6])
x = 1/r; m, c = np.polyfit(x, B, 1)
fig, ax = plt.subplots(figsize=(6.4, 4.6)); ax.plot(x, B, "ko", ms=6, label="data")
xl = np.linspace(0, 75, 50); ax.plot(xl, m*xl + c, color="C3", lw=1.8, label="best-fit line")
for xp in (10, 70): ax.plot(xp, m*xp+c, "s", mfc="none", mec="C0", ms=9)
ax.annotate(f"(10 m$^{{-1}}$, {m*10+c:.1f} μT)", (10, m*10+c), (14, 4), arrowprops=dict(arrowstyle="->"))
ax.annotate(f"(70 m$^{{-1}}$, {m*70+c:.1f} μT)", (70, m*70+c), (38, 82), arrowprops=dict(arrowstyle="->"))
ax.set_xlim(0, 75); ax.set_ylim(0, 90); ax.set_xticks(range(0, 76, 10)); ax.set_yticks(range(0, 91, 10)); ax.grid(color="gray", lw=0.4)
ax.set_xlabel("$1/r$ (m$^{-1}$)"); ax.set_ylabel("$B$ (μT)"); ax.legend(frameon=False, loc="lower right")
save(fig, "u12-wp-10_graph_solution"); print("10 fit", m, c, "slope T m", m*1e-6, "mu0", 2*np.pi*m*1e-6/6.0, m*10+c, m*70+c)
