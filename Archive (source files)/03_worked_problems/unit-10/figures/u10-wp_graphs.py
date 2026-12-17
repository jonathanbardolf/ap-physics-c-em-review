"""All matplotlib graphs for unit-10 worked problems (blank answer axes + solution graphs)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name):
    fig.tight_layout(); fig.savefig(H / f"{name}.svg"); fig.savefig(H / f"{name}.png", dpi=110); plt.close(fig)

# --- 06 case 2 E_r(r), units kq/R^2, R = 1
fig, ax = plt.subplots(figsize=(6.6, 3.8))
segs = [(0.55, 1, lambda r: 1/r**2), (1, 2, lambda r: -2/r**2), (2, 3, lambda r: 0*r), (3, 4, lambda r: 3/r**2)]
for a, b, f in segs:
    r = np.linspace(a, b, 300); ax.plot(r, f(r), lw=2.2, color="C3")
for v in (1, 2, 3): ax.axvline(v, ls=":", color="gray")
ax.axhline(0, color="k", lw=0.8)
ax.set_xlim(0, 4.05); ax.set_ylim(-2.3, 3.4)
ax.set_xticks([0, 1, 2, 3, 4]); ax.set_xticklabels(["0", "$R$", "$2R$", "$3R$", "$4R$"])
ax.set_yticks([-2, 0, 1, 3]); ax.set_yticklabels([r"$-\frac{2kq}{R^2}$", "0", r"$\frac{kq}{R^2}$", r"$\frac{3kq}{R^2}$"])
ax.text(0.62, 2.9, r"$+\frac{kq}{r^2}$ (to $\infty$ at $r\to0$)", fontsize=10)
ax.text(1.15, -1.0, r"$-\frac{2kq}{r^2}$ (inward)", fontsize=10); ax.text(2.25, 0.15, "0 (metal)", fontsize=10)
ax.text(3.2, 0.6, r"$+\frac{3kq}{r^2}$ ($\frac{kq}{3R^2}$ at $3R$)", fontsize=10); ax.text(2.02, -0.8, r"$-\frac{kq}{2R^2}$", fontsize=9)
ax.set_xlabel("$r$"); ax.set_ylabel("$E_r$ (positive = outward)")
save(fig, "u10-wp-06_E-vs-r_solution")

# --- 08 U vs x, blank and solution
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.2, 4.0))
    ax.set_xlim(0, 3.2); ax.set_ylim(0, 3.4)
    ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "$d_0$", "$2d_0$", "$3d_0$"])
    ax.set_yticks([0, 1, 2, 3]); ax.set_yticklabels(["0", "$U_0$", "$2U_0$", "$3U_0$"])
    ax.grid(True, color="0.9"); ax.set_xlabel("plate separation $x$"); ax.set_ylabel("stored energy $U$")
    ax.plot([1], [1], "ko")
    if sol:
        x = np.linspace(1, 3, 200)
        ax.plot(x, 1/x, lw=2.2, color="C0", label=r"switch closed: $U=U_0\,d_0/x$")
        ax.plot(x, x, lw=2.2, color="C3", ls="--", label=r"switch opened at $d_0$: $U=U_0\,x/d_0$")
        ax.legend(frameon=False, loc="upper left")
    save(fig, "u10-wp-08_" + ("U-vs-x_solution" if sol else "axes"))

# --- 10 blank grid and solution
inv = np.array([1000, 666.7, 500, 333.3, 250]); C = np.array([386, 265, 209, 147, 119.])
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    ax.set_xlim(0, 1100); ax.set_ylim(0, 450); ax.grid(True, which="both", color="0.85"); ax.minorticks_on()
    if sol:
        ax.set_xticks(range(0, 1101, 100)); ax.set_yticks(range(0, 451, 50))
        ax.plot(inv, C, "ko"); xx = np.array([0, 1100]); ax.plot(xx, 0.3561*xx + 29.3, "C3", lw=1.8, label="best fit")
        ax.plot([200, 1000], [101, 385], "C0s", ms=7, mfc="none", label="points read off the line")
        ax.set_xlabel(r"$1/d$ (m$^{-1}$)"); ax.set_ylabel(r"$C$ (pF)"); ax.legend(frameon=False, loc="upper left")
    else:
        ax.set_xticklabels([]); ax.set_yticklabels([])
    save(fig, "u10-wp-10_" + ("graph_solution" if sol else "grid"))
