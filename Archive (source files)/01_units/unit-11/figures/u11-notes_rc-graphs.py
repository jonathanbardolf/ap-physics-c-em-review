"""RC circuit graphs: charging q (or dV_C), branch current, and linearized discharge."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

t = np.linspace(0, 5, 500)
blue, red = "#1f5fbf", "#c0392b"
fig, axes = plt.subplots(1, 3, figsize=(12, 3.2))

ax = axes[0]
ax.plot(t, 1 - np.exp(-t), color=blue, lw=2)
ax.axhline(1, ls="--", color="gray", lw=0.8)
ax.plot([1, 1, 0], [0, 1 - np.exp(-1), 1 - np.exp(-1)], ls=":", color="gray")
ax.plot([0, 1], [0, 1], color=red, lw=1, ls="--")
ax.text(1.05, 1.03, "tangent at $t=0$ reaches the asymptote at $\\tau$", fontsize=8, color=red)
ax.set_yticks([0, 1 - np.exp(-1), 1]); ax.set_yticklabels(["0", "0.63$\\,C\\mathcal{E}$", "$C\\mathcal{E}$"])
ax.set_title("Charging: $q(t)$  (same shape: $\\Delta V_C$, ends at $\\mathcal{E}$)", fontsize=10)

ax = axes[1]
ax.plot(t, np.exp(-t), color=blue, lw=2)
ax.plot([1, 1, 0], [0, np.exp(-1), np.exp(-1)], ls=":", color="gray")
ax.plot([0, 1], [1, 0], color=red, lw=1, ls="--")
ax.set_yticks([0, np.exp(-1), 1]); ax.set_yticklabels(["0", "0.37$\\,I_0$", "$I_0$"])
ax.set_title("Current, charging OR discharging: $I_0e^{-t/\\tau}$\n(discharge $q$ and $\\Delta V_C$: same shape)", fontsize=10)

ax = axes[2]
ax.plot(t, -t, color=blue, lw=2)
ax.text(2.3, -1.3, "slope $=-1/\\tau$", fontsize=10)
ax.set_yticks([0]); ax.set_yticklabels(["$\\ln\\Delta V_0$"])
ax.set_title("Discharge, linearized: $\\ln\\Delta V_C$ vs $t$", fontsize=10)

for ax in axes:
    ax.set_xticks([0, 1, 2, 3, 4, 5]); ax.set_xticklabels(["0", "$\\tau$", "$2\\tau$", "$3\\tau$", "$4\\tau$", "$5\\tau$"])
    ax.set_xlabel("time $t$")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylim(0, 1.15); axes[1].set_ylim(0, 1.1)
fig.tight_layout()
for ext in ("svg", "png"):
    fig.savefig(f"u11-notes_rc-graphs.{ext}", dpi=130)
