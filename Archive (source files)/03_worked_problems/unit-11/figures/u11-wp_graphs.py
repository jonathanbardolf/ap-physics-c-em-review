"""All matplotlib graphs for unit-11 worked problems (blank answer axes + solution graphs)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name):
    fig.tight_layout(); fig.savefig(H / f"{name}.svg"); fig.savefig(H / f"{name}.png", dpi=110); plt.close(fig)

# --- 08 terminal voltage vs t (R = 3r so VT(0) = 0.75 eps), time in units of (R+r)C
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.set_xlim(0, 5); ax.set_ylim(0, 1.25)
    ax.set_yticks([1.0]); ax.set_yticklabels([r"$\mathcal{E}$"]); ax.set_xticks([]); ax.axhline(1.0, ls=":", color="gray", lw=0.9)
    ax.set_xlabel("$t$"); ax.set_ylabel(r"$\Delta V_T$ (voltmeter reading)"); ax.text(4.9, -0.07, "", ha="right")
    if sol:
        t = np.linspace(0, 5, 500); ax.plot(t, 1 - 0.25*np.exp(-t), lw=2.2, color="C3")
        ax.set_yticks([0.75, 1.0]); ax.set_yticklabels([r"$\frac{R}{R+r}\mathcal{E}$", r"$\mathcal{E}$"])
        ax.set_xticks([1]); ax.set_xticklabels([r"$(R+r)C$"]); ax.axvline(1, ls=":", color="gray", lw=0.8)
        ax.annotate(r"approaches $\mathcal{E}$ asymptotically", (3.5, 0.99), (2.2, 0.55), arrowprops=dict(arrowstyle="->"))
    save(fig, "u11-wp-08_" + ("VT-vs-t_solution" if sol else "axes"))

# --- 09 bar chart of P at four instants
labels = ["$t=0$", "$t=t_1$", "$t=2t_1$", r"$t\to\infty$"]
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.0, 3.8))
    vals = [8, 2, 0.5, 0] if sol else [8, 0, 0, 0]
    ax.bar(range(4), vals, width=0.6, color=["C0", "C3", "C3", "C3"] if sol else ["C0"]*4, edgecolor="k")
    if sol: ax.text(3, 0.2, "0", ha="center", fontsize=13)
    ax.set_xticks(range(4)); ax.set_xticklabels(labels); ax.set_ylim(0, 9); ax.set_yticks(range(0, 10)); ax.set_yticklabels([])
    ax.grid(axis="y", color="gray", lw=0.5); ax.set_axisbelow(True); ax.set_ylabel("Power $P$ dissipated by resistor")
    save(fig, "u11-wp-09_bars" + ("_solution" if sol else ""))

# --- 09 P vs t axes (P0 tick), solution with R and 2R
for sol in (False, True):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.set_xlim(0, 4.2); ax.set_ylim(0, 1.15)
    ax.set_yticks([0.5, 1]); ax.set_yticklabels([r"$\frac{P_0}{2}$", "$P_0$"]); ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels(["$RC$", "$2RC$", "$3RC$", "$4RC$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$P$")
    if sol:
        t = np.linspace(0, 4.2, 600); ax.plot(t, np.exp(-2*t), lw=2.2, color="C3", label="resistance $R$ (part C)")
        ax.plot(t, 0.5*np.exp(-t), lw=2.0, ls="--", color="C0", label="resistance $2R$ (part D)")
        ax.fill_between(t, np.exp(-2*t), alpha=0.12, color="C3"); ax.legend(frameon=False)
        ax.text(1.9, 0.33, r"equal areas $=\frac{Q_0^2}{2C}$", fontsize=10)
    save(fig, "u11-wp-09_P-vs-t" + ("_solution" if sol else "_axes"))

# --- 10 blank grid and ln(V) vs t solution
fig, ax = plt.subplots(figsize=(6.0, 5.0)); ax.set_xticks(np.arange(0, 11, 1)); ax.set_yticks(np.arange(0, 2.01, 0.1))
ax.set_xticklabels([]); ax.set_yticklabels([]); ax.grid(color="gray", lw=0.5); ax.set_xlim(0, 10); ax.set_ylim(0, 2.0)
ax.tick_params(length=0); save(fig, "u11-wp-10_grid")
t = np.array([2, 4, 6, 8, 10.]); V = np.array([5.85, 3.88, 2.49, 1.66, 1.06]); y = np.log(V)
m, c = np.polyfit(t, y, 1)
fig, ax = plt.subplots(figsize=(6.4, 4.6)); ax.plot(t, y, "ko", ms=6, label="data")
tl = np.linspace(0, 11, 50); ax.plot(tl, m*tl + c, color="C3", lw=1.8, label="best-fit line")
for tp in (1.0, 9.0): ax.plot(tp, m*tp+c, "s", mfc="none", mec="C0", ms=9)
ax.annotate(f"(1.0 s, {m*1+c:.2f})", (1.0, m+c), (1.6, 2.05), arrowprops=dict(arrowstyle="->"))
ax.annotate(f"(9.0 s, {m*9+c:.2f})", (9.0, m*9+c), (6.2, 0.7), arrowprops=dict(arrowstyle="->"))
ax.set_xlim(0, 11); ax.set_ylim(0, 2.4); ax.set_xticks(range(0, 12)); ax.set_yticks(np.arange(0, 2.41, 0.2)); ax.grid(color="gray", lw=0.4)
ax.set_xlabel("$t$ (s)"); ax.set_ylabel(r"$\ln(\Delta V_C\,/\,1\ \mathrm{V})$"); ax.legend(frameon=False, loc="upper right")
save(fig, "u11-wp-10_graph_solution"); print("10 fit", m, c, m*1+c, m*9+c)
