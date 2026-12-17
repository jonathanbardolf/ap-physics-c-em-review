"""Worked graph for u09-deriv-E-from-V: piecewise-linear V(x) and the E_x(x) it implies."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

blue, red = "#1f5fbf", "#c0392b"
fig, (aV, aE) = plt.subplots(2, 1, figsize=(6.2, 4.6), sharex=True)
aV.plot([0, 2, 4, 5, 6], [0, 40, 40, 0, 0], color=red, lw=2)
aV.set_ylabel("$V$ (V)"); aV.set_ylim(-5, 50)
aV.text(0.1, 42, "slope +2000 V/m", fontsize=9)
aV.text(2.3, 43, "flat: slope 0", fontsize=9)
aV.text(4.55, 30, "slope\n−4000 V/m", fontsize=9)
aE.step([0, 2, 4, 5, 6], [-2000, 0, 4000, 0, 0], where="post", color=blue, lw=2)
aE.axhline(0, color="black", lw=0.6)
aE.set_ylabel("$E_x$ (V/m)"); aE.set_ylim(-3000, 5000)
aE.text(0.3, -1600, r"$E_x=-2.0\times10^3$ (points $-x$)", fontsize=9)
aE.text(1.9, 600, r"$E_x=0$ although $V=40$ V", fontsize=9)
aE.text(4.05, 4300, r"$+4.0\times10^3$", fontsize=9)
aE.set_xlabel("$x$ (cm)"); aE.set_xlim(0, 6)
for ax in (aV, aE):
    ax.spines[["top", "right"]].set_visible(False)
    for xv in (2, 4, 5): ax.axvline(xv, color="gray", lw=0.5, ls="--")
fig.suptitle(r"$E_x=-\,dV/dx$: field = minus the slope (convert cm to m first)", fontsize=10)
fig.tight_layout()
for ext in ("svg", "png"):
    fig.savefig(f"u09-deriv-E-from-V_graph.{ext}", dpi=130)
