"""All matplotlib figures for unit-09 worked problems (maps, blank axes, solution graphs)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name):
    fig.tight_layout(); fig.savefig(H / f"{name}.svg"); fig.savefig(H / f"{name}.png", dpi=110); plt.close(fig)

# --- 04 three shells R,2R,3R charges +Q,-2Q,+Q (units kQ/R, kQ/R^2)
r = np.linspace(0, 4, 2001)
V = np.where(r < 1, 1/3, np.where(r < 2, 1/r - 2/3, np.where(r < 3, 1/3 - 1/r, 0)))
E = np.where(r < 1, 0, np.where(r < 2, 1/np.maximum(r, 1)**2, np.where(r < 3, -1/np.maximum(r, 1)**2, 0)))
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 6.0), sharex=True)
a1.plot(r, V, lw=2.2, color="C0"); a1.axhline(0, color="k", lw=0.8)
a1.set_yticks([-1/6, 0, 1/3]); a1.set_yticklabels([r"$-\frac{kQ}{6R}$", "0", r"$\frac{kQ}{3R}$"]); a1.set_ylabel("$V$")
a1.plot(1.5, 0, "ko"); a1.annotate(r"$V=0$ at $r=\frac{3R}{2}$ (but $E\neq0$)", (1.5, 0), (1.9, 0.2), arrowprops=dict(arrowstyle="->"))
a2.plot(r, E, lw=2.2, color="C3"); a2.axhline(0, color="k", lw=0.8)
a2.set_yticks([-0.25, -1/9, 0, 0.25, 1]); a2.set_yticklabels([r"$-\frac{kQ}{4R^2}$", r"$-\frac{kQ}{9R^2}$", "0", r"$\frac{kQ}{4R^2}$", r"$\frac{kQ}{R^2}$"]); a2.set_ylabel("$E_r$ (radial component)")
for ax in (a1, a2):
    for v in (1, 2, 3): ax.axvline(v, ls=":", color="gray")
a2.set_xticks([0, 1, 1.5, 2, 3, 4]); a2.set_xticklabels(["0", "$R$", r"$\frac{3R}{2}$", "$2R$", "$3R$", "$4R$"]); a2.set_xlabel("$r$")
save(fig, "u09-wp-04_V-and-E-vs-r")

# --- 05 equipotential map: +6 nC at (-4,0) cm, -2 nC at (+4,0) cm (charges' values not shown to students)
k = 8.99e9
X, Y = np.meshgrid(np.linspace(-10, 10, 801), np.linspace(-5, 9, 561))
Vm = k*(6e-9/np.hypot(X+4, Y) - 2e-9/np.hypot(X-4, Y))*100   # cm -> m
pts = {"A": (-4, 7.01), "B": (0, 0), "C": (-8.6, 0), "D": (5, 3), "S": (-4, 3.85)}
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(7.6, 5.6))
    ax.set_xticks(range(-10, 11)); ax.set_yticks(range(-5, 10)); ax.grid(color="0.88", lw=0.6)
    ax.tick_params(labelsize=8)
    lev = [-900, -600, -300, 0, 300, 600, 900, 1200, 1500]
    cs = ax.contour(X, Y, Vm, levels=lev, colors="k", linewidths=1.1)
    Vf = lambda x, y: k*(6e-9/np.hypot(x+4, y) - 2e-9/np.hypot(x-4, y))*100
    def on_ray(L, x0, y0, th, r1, r2):
        f = lambda t: Vf(x0+t*np.cos(th), y0+t*np.sin(th)) - L
        for _ in range(80):
            t = (r1+r2)/2
            if f(r1)*f(t) <= 0: r2 = t
            else: r1 = t
        return (x0+t*np.cos(th), y0+t*np.sin(th))
    spots = [on_ray(1500, -4, 0, np.radians(200), 0.5, 9), on_ray(1200, -4, 0, np.radians(235), 0.5, 9),
             on_ray(900, -4, 0, np.radians(-20.5), 0.5, 9), on_ray(600, -4, 0, np.radians(17.7), 0.5, 12),
             on_ray(300, 4, 0, np.radians(160), 0.5, 4), on_ray(0, 4, 0, np.radians(-40), 0.5, 3.9)]
    lev_lab = [0, 300, 600, 900, 1200, 1500]
    cl = ax.clabel(cs, levels=[1500, 1200, 900, 600, 300, 0], fmt=lambda v: f"{v:.0f} V", fontsize=8, inline_spacing=2, manual=spots)
    ax.annotate("inner rings around −:\n−300, −600, −900 V", (4.35, 1.35), (6.0, 4.6), fontsize=8, ha="center", arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.plot(-4, 0, "o", color="red", ms=11); ax.text(-4, 0, "+", color="w", ha="center", va="center", fontsize=10, weight="bold")
    ax.plot(4, 0, "o", color="blue", ms=11); ax.text(4, 0, "−", color="w", ha="center", va="center", fontsize=11, weight="bold")
    for n, (x, y) in pts.items():
        ax.plot(x, y, "o", color="darkorange", ms=6, zorder=5); ax.text(x+0.25, y+0.25, n, fontsize=12, weight="bold", color="darkorange")
    if sol:
        h = 1e-4
        for n in ("A", "B", "D"):
            x, y = pts[n]
            vx = -(k*(6e-9/np.hypot(x+h+4, y) - 2e-9/np.hypot(x+h-4, y)) - k*(6e-9/np.hypot(x-h+4, y) - 2e-9/np.hypot(x-h-4, y)))
            vy = -(k*(6e-9/np.hypot(x+4, y+h) - 2e-9/np.hypot(x-4, y+h)) - k*(6e-9/np.hypot(x+4, y-h) - 2e-9/np.hypot(x-4, y-h)))
            n_ = np.hypot(vx, vy); ax.annotate("", (x+1.6*vx/n_, y+1.6*vy/n_), (x, y), arrowprops=dict(arrowstyle="-|>", color="C3", lw=2))
        ax.annotate("", (-9.21, -0.6), (-8.0, -0.6), arrowprops=dict(arrowstyle="<->", color="C2")); ax.text(-9.4, -1.3, r"$\approx1.2$ cm", color="C2", fontsize=9)
    ax.set_xlim(-10, 10); ax.set_ylim(-5, 9); ax.set_aspect("equal")
    ax.set_xlabel("$x$ (cm)"); ax.set_ylabel("$y$ (cm)")
    save(fig, "u09-wp-05_map" + ("_solution" if sol else ""))

# --- 06 rho = rho0 r/R sphere + shell -Q at 2R (units rho0 R^2/eps0)
r = np.linspace(0, 3, 1501)
V = np.where(r < 1, 1/8 + (1 - r**3)/12, np.where(r < 2, (1/r - 0.5)/4, 0))
Vu = np.where(r < 1, (3 - r**2)/8 - 1/8, np.where(r < 2, (1/r - 0.5)/4, 0))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(r, V, lw=2.2, color="C3", label=r"$\rho=\rho_0 r/R$"); ax.plot(r, Vu, "--", color="C0", label="uniform sphere, same $Q$")
for v in (1, 2): ax.axvline(v, ls=":", color="gray")
ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["0", "$R$", "$2R$", "$3R$"])
ax.set_yticks([0, 1/8, 5/24, 1/4]); ax.set_yticklabels(["0", r"$\frac{\rho_0R^2}{8\varepsilon_0}$", r"$\frac{5\rho_0R^2}{24\varepsilon_0}$", r"$\frac{\rho_0R^2}{4\varepsilon_0}$"])
ax.set_xlabel("$r$"); ax.set_ylabel("$V$"); ax.legend(frameon=False); save(fig, "u09-wp-06_V-vs-r")

# --- 09 V(x) graph, dots figure, blank E axes, solution
x = np.linspace(0, 8, 801)
Vx = np.where(x < 2, 30*x, np.where(x < 4, 60, 60 - 7.5*(x - 4)**2))
fig, ax = plt.subplots(figsize=(6.4, 4.0)); ax.grid(color="0.85")
ax.plot(x, Vx, lw=2.2, color="C0"); ax.axhline(0, color="k", lw=0.8)
ax.set_xlim(0, 8.2); ax.set_ylim(-70, 80); ax.set_xticks(range(0, 9)); ax.set_yticks(range(-60, 81, 20))
ax.set_xlabel("$x$ (cm)"); ax.set_ylabel("$V$ (V)"); save(fig, "u09-wp-09_V-vs-x")
fig, ax = plt.subplots(figsize=(6.4, 1.3)); ax.axhline(0, color="k", lw=1)
for n, xx in (("P", 1), ("Q", 3), ("S", 6)): ax.plot(xx, 0, "ko", ms=6); ax.text(xx, 0.25, n, ha="center", fontsize=12)
ax.set_xlim(0, 8.2); ax.set_ylim(-1, 1); ax.set_yticks([]); ax.set_xticks(range(0, 9)); ax.set_xlabel("$x$ (cm)")
ax.spines["left"].set_visible(False); ax.spines["bottom"].set_position("zero"); save(fig, "u09-wp-09_points")
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 4.0)); ax.grid(color="0.85"); ax.axhline(0, color="k", lw=1)
    ax.set_xlim(0, 8.2); ax.set_ylim(-4, 7); ax.set_xticks(range(0, 9)); ax.set_yticks(range(-4, 8))
    ax.set_xlabel("$x$ (cm)"); ax.set_ylabel(r"$E_x$ ($10^3$ V/m)")
    if sol:
        Ex = np.where(x < 2, -3, np.where(x < 4, 0, 1.5*(x - 4)))
        for a_, b_ in ((0, 2), (2, 4), (4, 8)):
            m = (x >= a_) & (x < b_) if b_ < 8 else (x >= a_); ax.plot(x[m], Ex[m], lw=2.4, color="C3")
    save(fig, "u09-wp-09_E-axes" + ("_solution" if sol else ""))

# --- 10 coax data, blank grid and solution graph
rd = np.array([1.0, 1.5, 2.0, 3.0, 4.0, 6.0]); Vd = np.array([7.46, 6.08, 4.97, 3.57, 2.48, 1.06])
lr = np.log(rd); m, c = np.polyfit(lr, Vd, 1)
fig, ax = plt.subplots(figsize=(6.4, 4.6)); ax.set_xticks(np.arange(0, 2.01, 0.1)); ax.set_yticks(np.arange(0, 8.01, 0.5))
ax.grid(color="0.8", lw=0.6); ax.set_xticklabels([]); ax.set_yticklabels([]); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(True)
ax.set_xlim(0, 2.0); ax.set_ylim(0, 8.0); save(fig, "u09-wp-10_grid")
fig, ax = plt.subplots(figsize=(6.4, 4.6)); ax.grid(color="0.85")
ax.plot(lr, Vd, "ko", ms=6, label="data"); xx = np.linspace(0, 1.95, 10); ax.plot(xx, m*xx + c, color="C3", lw=1.8, label="best-fit line")
ax.plot([0.2, 1.7], [m*0.2 + c, m*1.7 + c], "s", mfc="none", mec="C0", ms=9, label="points read from line")
ax.annotate(f"({0.2}, {m*0.2+c:.2f})", (0.2, m*0.2 + c), (0.3, 7.6), fontsize=9)
ax.annotate(f"({1.7}, {m*1.7+c:.2f})", (1.7, m*1.7 + c), (1.35, 2.2), fontsize=9)
ax.set_xlim(0, 2.0); ax.set_ylim(0, 8.0); ax.set_xticks(np.arange(0, 2.01, 0.2)); ax.set_yticks(range(0, 9))
ax.set_xlabel(r"$\ln(r/1\ \mathrm{cm})$ (no units)"); ax.set_ylabel("$V$ (V)"); ax.legend(frameon=False, loc="upper right")
save(fig, "u09-wp-10_graph_solution")
print("10 fit slope, intercept:", m, c)
