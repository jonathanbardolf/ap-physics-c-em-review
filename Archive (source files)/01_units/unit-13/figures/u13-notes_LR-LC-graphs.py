import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

t = np.linspace(0, 5, 400)  # in units of tau
fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))

a = ax[0]
a.plot(t, 1 - np.exp(-t), lw=2, label=r"$I/(\mathcal{E}/R)$")
a.plot(t, np.exp(-t), lw=2, ls="--", color="tab:red", label=r"$\Delta V_L/\mathcal{E}$")
a.axhline(1, color="gray", ls=":"); a.plot([0, 1], [0, 1], color="gray", lw=1)
a.plot([1, 1], [0, 0.632], color="k", lw=0.8, ls=":"); a.plot(1, 0.632, "ko", ms=4)
a.text(1.08, 0.55, "63%", fontsize=9); a.text(0.05, 1.03, "slope at 0 reaches max at t = τ", fontsize=8)
a.set_title("LR growth (switch closed at t = 0)"); a.set_xlabel(r"$t/\tau$,  $\tau=L/R$")
a.set_ylabel("fraction of max"); a.legend(loc="center right", fontsize=8); a.set_ylim(0, 1.15)

a = ax[1]
a.plot(t, np.exp(-t), lw=2, label=r"$I_L(t)=I_0e^{-t/\tau}$")
a.plot([0, 1], [1, 0], color="gray", lw=1)
a.plot([1, 1], [0, 0.368], color="k", lw=0.8, ls=":"); a.plot(1, 0.368, "ko", ms=4)
a.text(1.08, 0.40, "37%", fontsize=9)
a.set_title("LR decay (battery removed)"); a.set_xlabel(r"$t/\tau$"); a.set_ylabel(r"$I/I_0$")
a.legend(fontsize=8); a.set_ylim(0, 1.15)

a = ax[2]
th = np.linspace(0, 2, 400)  # in units of T
q = np.cos(2*np.pi*th); I = -np.sin(2*np.pi*th)
a.plot(th, q, lw=2, label=r"$q/Q_0$")
a.plot(th, I, lw=2, ls="--", color="tab:red", label=r"$I/I_{max}$")
a.plot(th, q**2, lw=1.2, color="tab:green", label=r"$U_C/U_{tot}$")
a.plot(th, I**2, lw=1.2, color="tab:purple", label=r"$U_L/U_{tot}$")
a.axhline(0, color="gray", lw=0.6)
a.set_title(r"LC oscillation, $T=2\pi\sqrt{LC}$"); a.set_xlabel(r"$t/T$")
a.legend(fontsize=7, ncol=2, loc="lower center"); a.set_ylim(-2.0, 1.2)
fig.tight_layout()
fig.savefig("u13-notes_LR-LC-graphs.svg"); fig.savefig("u13-notes_LR-LC-graphs.png", dpi=110)
