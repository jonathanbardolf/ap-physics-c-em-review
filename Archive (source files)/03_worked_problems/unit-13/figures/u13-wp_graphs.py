"""All matplotlib graphs for unit-13 worked problems (blank answer axes + solution graphs)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name):
    fig.tight_layout(); fig.savefig(H / f"{name}.svg"); fig.savefig(H / f"{name}.png", dpi=110); plt.close(fig)

# --- 05 inductor current: growth (tau = 0.225 s), switch opened at t = 1.50 s, decay (tau' = 0.075 s)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
t1 = np.linspace(0, 1.5, 400); t2 = np.linspace(1.5, 2.0, 200)
ax.plot(t1, 4*(1 - np.exp(-t1/0.225)), lw=2.2, color="C3"); ax.plot(t2, 4*np.exp(-(t2-1.5)/0.075), lw=2.2, color="C3")
ax.axhline(4, ls=":", color="gray", lw=0.8); ax.plot([0, 0.225], [0, 4], "k--", lw=0.8); ax.plot([1.5, 1.575], [4, 0], "k--", lw=0.8)
ax.plot(0.225, 4*(1-np.exp(-1)), "ko", ms=4); ax.annotate(r"$\tau=0.225$ s: 2.53 A", (0.225, 2.53), (0.4, 1.5), arrowprops=dict(arrowstyle="->"))
ax.annotate(r"S opened; $\tau'=0.075$ s", (1.5, 4), (0.9, 4.4), arrowprops=dict(arrowstyle="->"))
ax.set_xlim(0, 2); ax.set_ylim(0, 4.8); ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$I_L$ (A)")
save(fig, "u13-wp-05_IL_solution")

# --- 07 E(r) for solenoid radius R, units of R dB/dt
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.set_xlim(0, 3.2); ax.set_ylim(0, 0.6)
    ax.set_xticks([0.5, 1, 2, 3]); ax.set_xticklabels(["$R/2$", "$R$", "$2R$", "$3R$"])
    ax.set_yticks([0.25, 0.5]); ax.set_yticklabels([r"$\frac{R}{4}\frac{dB}{dt}$", r"$\frac{R}{2}\frac{dB}{dt}$"])
    for yv in (0.25, 0.5): ax.axhline(yv, ls=":", color="gray", lw=0.7)
    ax.set_xlabel("distance $r$ from the axis"); ax.set_ylabel("$E$ (magnitude)")
    if sol:
        r = np.linspace(0, 1, 100); ax.plot(r, r/2, lw=2.2, color="C3")
        r2 = np.linspace(1, 3.2, 200); ax.plot(r2, 1/(2*r2), lw=2.2, color="C3")
        ax.plot([0.5, 1, 2], [0.25, 0.5, 0.25], "ko", ms=4)
        ax.annotate(r"$\propto r$ inside", (0.6, 0.3), (0.05, 0.45), arrowprops=dict(arrowstyle="->"))
        ax.annotate(r"$\propto 1/r$ outside", (1.6, 0.3125), (2.0, 0.45), arrowprops=dict(arrowstyle="->"))
    save(fig, "u13-wp-07_E-vs-r_" + ("solution" if sol else "axes"))

# --- 08 inductor current after switch to position 2, units E/R, time in units of T = 2 pi sqrt(LC)
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.set_xlim(0, 1.05); ax.set_ylim(-1.3, 1.3)
    ax.spines["bottom"].set_position("zero")
    ax.set_xticks([0.25, 0.5, 0.75, 1]); ax.set_xticklabels([r"$\frac{T}{4}$", r"$\frac{T}{2}$", r"$\frac{3T}{4}$", "$T$"])
    ax.set_yticks([-1, 1]); ax.set_yticklabels([r"$-\frac{\mathcal{E}}{R}$", r"$+\frac{\mathcal{E}}{R}$"])
    for yv in (-1, 1): ax.axhline(yv, ls=":", color="gray", lw=0.7)
    ax.set_xlabel("$t$", loc="right"); ax.set_ylabel("$I_L$", rotation=0, loc="top")
    if sol:
        tt = np.linspace(0, 1, 400); ax.plot(tt, np.cos(2*np.pi*tt), lw=2.2, color="C3")
        ax.plot([0.25, 0.75], [0, 0], "ko", ms=4)
        ax.annotate("capacitor fully charged\n($I_L=0$)", (0.25, 0), (0.3, 0.75), fontsize=9, arrowprops=dict(arrowstyle="->"))
    save(fig, "u13-wp-08_IL-vs-t_" + ("solution" if sol else "axes"))

# --- 09 flux (into page positive, units B s^2) and applied force (units B^2 s^2 v / R) vs front-edge position
def Phi9(xv):
    lo, hi = xv - 1, xv
    ov = lambda a, b: max(0.0, min(hi, b) - max(lo, a))
    return ov(0, 2) - ov(2, 3)
xs = np.linspace(-0.5, 4.5, 2001); P = np.array([Phi9(z) for z in xs])
Fx = np.where((xs > 0) & (xs < 1), 1, 0) + np.where((xs > 2) & (xs < 3), 4, 0) + np.where((xs > 3) & (xs < 4), 1, 0)
for kind in ("Phi", "F"):
    for sol in (False, True):
        fig, ax = plt.subplots(figsize=(6.4, 3.4)); ax.set_xlim(-0.5, 4.5)
        ax.set_xticks([0, 1, 2, 3, 4]); ax.set_xticklabels(["0", "$s$", "$2s$", "$3s$", "$4s$"])
        ax.spines["bottom"].set_position("zero"); ax.grid(color="gray", lw=0.4, alpha=0.5)
        ax.set_xlabel("$x_f$", loc="right")
        if kind == "Phi":
            ax.set_ylim(-1.3, 1.3); ax.set_yticks([-1, -0.5, 0.5, 1]); ax.set_yticklabels(["$-Bs^2$", "", "", "$+Bs^2$"])
            ax.set_ylabel(r"$\Phi_B$ (into page $+$)")
            if sol: ax.plot(xs, P, lw=2.2, color="C3")
        else:
            ax.set_ylim(-0.3, 4.6); ax.set_yticks([1, 2, 3, 4]); ax.set_yticklabels([r"$\frac{B^2s^2v}{R}$", "", "", r"$\frac{4B^2s^2v}{R}$"])
            ax.set_ylabel(r"$F_{\mathrm{applied}}$")
            if sol: ax.plot(xs, Fx, lw=2.2, color="C3")
        save(fig, f"u13-wp-09_{kind}-vs-x_" + ("solution" if sol else "axes"))

# --- 10 blank grid and solution graph (emf vs dI/dt)
fig, ax = plt.subplots(figsize=(5.6, 5.6))
ax.set_xticks(np.arange(0, 21)); ax.set_yticks(np.arange(0, 21)); ax.set_xticklabels([]); ax.set_yticklabels([])
ax.grid(color="gray", lw=0.6); ax.set_xlim(0, 20); ax.set_ylim(0, 20); ax.tick_params(length=0)
for sp_ in ax.spines.values(): sp_.set_visible(True)
save(fig, "u13-wp-10_grid")
rates = np.array([25, 50, 75, 100, 125, 150.0]); emf = np.array([2.66, 5.08, 7.85, 10.19, 13.02, 15.31])
sl, ic = np.polyfit(rates, emf, 1)
fig, ax = plt.subplots(figsize=(6.0, 4.6)); ax.grid(color="gray", lw=0.4, alpha=0.6)
ax.plot(rates, emf, "ko", ms=5, label="data"); xx = np.array([0, 170]); ax.plot(xx, sl*xx + ic, color="C3", lw=1.8, label="best-fit line")
ax.plot([20, 160], [2.12, 16.43], "s", mfc="none", mec="C0", ms=9, label="points read from line")
ax.annotate("(20, 2.12)", (20, 2.12), (26, 3.2), fontsize=9); ax.annotate("(160, 16.43)", (160, 16.43), (132, 17.0), fontsize=9)
ax.set_xlim(0, 170); ax.set_ylim(0, 18); ax.set_xlabel(r"$dI/dt$ (A/s)"); ax.set_ylabel(r"$|\mathcal{E}|$ (mV)"); ax.legend(loc="upper left")
save(fig, "u13-wp-10_graph_solution")
