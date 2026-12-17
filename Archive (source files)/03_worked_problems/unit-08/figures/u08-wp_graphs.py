"""All matplotlib graphs for unit-08 worked problems (blank answer axes + solution graphs)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name):
    fig.tight_layout(); fig.savefig(H / f"{name}.svg"); fig.savefig(H / f"{name}.png", dpi=110); plt.close(fig)
def axes_through_zero(ax):
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")

# --- 04 sphere + thick shell, a=1,b=2,c=3 (units kQ/a^2)
r = np.linspace(1e-3, 4.0, 2000)
E = np.where(r < 1, r, np.where(r < 2, 1/r**2, np.where(r < 3, (1-2*(r**3-8)/19)/r**2, -1/r**2)))
fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.plot(r, E, lw=2.2, color="C3"); ax.axhline(0, color="k", lw=0.8)
for v in (1, 2, 3): ax.axvline(v, ls=":", color="gray")
r0 = (35/2)**(1/3); ax.plot(r0, 0, "ko"); ax.annotate(r"$E_r=0$ at $r_0=\left(\frac{b^3+c^3}{2}\right)^{1/3}$", (r0, 0), (2.7, 0.55), arrowprops=dict(arrowstyle="->"))
ax.set_xticks([0, 1, 2, 3, 4]); ax.set_xticklabels(["0", "$a$", "$b$", "$c$", "$4a$"]); ax.set_xlim(0, 4.05); ax.set_yticks([-1/9, 0, 0.25, 1]); ax.set_yticklabels([r"$-\frac{kQ}{c^2}$", "0", r"$\frac{kQ}{b^2}$", r"$\frac{kQ}{a^2}$"])
ax.set_xlabel("$r$"); ax.set_ylabel("$E_r$ (radial component)")
save(fig, "u08-wp-04_E-vs-r")

# --- 06 rho0(1-r/R) sphere (units rho0 R/eps0)
r = np.linspace(0, 3, 1500); E = np.where(r < 1, r/3 - r**2/4, 1/(12*r**2))
fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.plot(r, E, lw=2.2, color="C3", label=r"$\rho=\rho_0(1-r/R)$")
ax.plot(r, np.where(r < 1, r/12, 1/(12*r**2)), "--", color="C0", label="uniform sphere, same $Q$")
ax.plot(2/3, 1/9, "ko"); ax.annotate(r"max $\frac{\rho_0R}{9\varepsilon_0}$ at $r=\frac{2R}{3}$", (2/3, 1/9), (1.05, 0.100), arrowprops=dict(arrowstyle="->"))
ax.axvline(1, ls=":", color="gray"); ax.set_xticks([0, 2/3, 1, 2, 3]); ax.set_xticklabels(["0", r"$\frac{2R}{3}$", "$R$", "$2R$", "$3R$"])
ax.set_yticks([0, 1/12, 1/9]); ax.set_yticklabels(["0", r"$\frac{\rho_0R}{12\varepsilon_0}$", r"$\frac{\rho_0R}{9\varepsilon_0}$"])
ax.set_xlabel("$r$"); ax.set_ylabel("$E$"); ax.legend(frameon=False, loc="center right"); save(fig, "u08-wp-06_E-vs-r")

# --- 07 cylinder C/r + shell, a=1,b=2,c=3 (units Ca/eps0 ... E/(C/eps0))
r = np.linspace(1e-3, 4, 2000); E = np.where(r < 1, 1.0, np.where(r < 2, 1/r, np.where(r < 3, (9-r**2)/(5*r), 0)))
fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.plot(r, E, lw=2.2, color="C3")
for v in (1, 2, 3): ax.axvline(v, ls=":", color="gray")
ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "$a$", "$b$", "$c$"]); ax.set_yticks([0, 0.5, 1]); ax.set_yticklabels(["0", r"$\frac{Ca}{\varepsilon_0 b}$", r"$\frac{C}{\varepsilon_0}$"])
ax.set_xlabel("$r$"); ax.set_ylabel("$E$"); ax.set_ylim(0, 1.2)
ax.text(0.5, 1.04, "constant", ha="center"); ax.text(1.5, 0.75, r"$\propto 1/r$", ha="center"); ax.text(3.5, 0.05, "0", ha="center")
save(fig, "u08-wp-07_E-vs-r")

# --- 08 blank axes and solution (units rho0 d / eps0)
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); axes_through_zero(ax)
    ax.set_xlim(-2, 2); ax.set_ylim(-0.5, 0.5)
    ax.set_xticks([-2, -1, 1, 2]); ax.set_xticklabels(["$-2d$", "$-d$", "$d$", "$2d$"]); ax.set_yticks([])
    ax.text(0.05, 0.47, "$E_x$", fontsize=12); ax.text(2.0, 0.03, "$x$", fontsize=12)
    for v in (-1, 1): ax.axvline(v, ls=":", color="gray", lw=0.8)
    if sol:
        x = np.linspace(-2, 2, 1000); E = np.where(abs(x) < 1, x**3/3, np.sign(x)/3)
        ax.plot(x, E, lw=2.2, color="C3"); ax.set_yticks([-1/3, 1/3]); ax.set_yticklabels([r"$-\frac{\rho_0 d}{3\varepsilon_0}$", r"$\frac{\rho_0 d}{3\varepsilon_0}$"])
    save(fig, "u08-wp-08_" + ("E-vs-x_solution" if sol else "axes"))

# --- 09 blank axes and solution, R = 1, units kQ/R^2
ring = lambda u: u/(u**2+1)**1.5
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); axes_through_zero(ax)
    ax.set_xlim(0, 3.05); ax.set_ylim(-0.25, 0.6)
    ax.set_xticks([0.5, 1, 1.5, 2, 2.5, 3]); ax.set_xticklabels(["$R/2$", "$R$", "$3R/2$", "$2R$", "$5R/2$", "$3R$"]); ax.set_yticks([])
    ax.text(0.04, 0.57, "$E_x$", fontsize=12); ax.text(3.0, 0.02, "$x$", fontsize=12)
    if sol:
        x = np.linspace(0, 3, 1000); E = ring(x+1)+ring(x-1); ax.plot(x, E, lw=2.2, color="C3")
        ax.plot([0.7735], [0], "ko"); ax.annotate(r"$E_x=0$ near $x\approx0.77R$", (0.7735, 0), (0.95, 0.12), arrowprops=dict(arrowstyle="->"))
        ax.plot([1.644], [0.4998], "ko"); ax.annotate(r"max $\approx0.50\,kQ/R^2$ near $1.6R$", (1.644, 0.4998), (2.0, 0.56), arrowprops=dict(arrowstyle="->"))
        ax.annotate(r"$E_x\approx-0.10\,kQ/R^2$ at $P$", (0.5, -0.1018), (1.25, -0.17), arrowprops=dict(arrowstyle="->"))
    save(fig, "u08-wp-09_" + ("E-vs-x_solution" if sol else "axes"))

# --- 10 blank grid and solution plot
inv = np.array([400.0, 277.8, 204.1, 156.25, 100.0]); dm = np.array([0.290, 0.208, 0.147, 0.112, 0.075])
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    ax.set_xlim(0, 450); ax.set_ylim(0, 0.35); ax.grid(True, which="both", color="0.85"); ax.minorticks_on()
    if sol:
        ax.set_xticks(range(0, 451, 50)); ax.set_yticks(np.arange(0, 0.351, 0.05))
        ax.plot(inv, dm, "ko"); xx = np.array([0, 450]); ax.plot(xx, 7.27e-4*xx + 0.0008, "C3", lw=1.8, label="best fit")
        ax.plot([100, 400], [0.074, 0.292], "C0s", ms=7, mfc="none", label="points read off the line")
        ax.set_xlabel(r"$1/r^2$ (m$^{-2}$)"); ax.set_ylabel(r"$\Delta m$ (g)"); ax.legend(frameon=False, loc="upper left")
    else:
        ax.set_xticklabels([]); ax.set_yticklabels([])
    save(fig, "u08-wp-10_" + ("graph_solution" if sol else "grid"))
