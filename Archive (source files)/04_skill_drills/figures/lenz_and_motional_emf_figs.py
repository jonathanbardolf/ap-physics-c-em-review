"""Given flux graph (Problem 5) and answer emf graph for the lenz_and_motional_emf drill."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10})
out = __file__.rsplit("/", 1)[0] + "/"
t = [0, 2, 4, 6, 8]; phi = [0, 6, 6, -2, 0]

def base(ax, yl):
    ax.axhline(0, color="k", lw=0.8); ax.grid(alpha=0.3)
    ax.set_xticks(range(0, 9)); ax.set_xlim(0, 8.3); ax.set_xlabel("time $t$ (s)"); ax.set_ylabel(yl)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

fig, ax = plt.subplots(figsize=(5.5, 3))
ax.plot(t, phi, "b", lw=2); base(ax, r"flux $\Phi$ (mWb)")
ax.set_yticks(range(-2, 7)); ax.set_ylim(-2.6, 6.8)
ax.set_title(r"$\Phi > 0$ means $\vec B$ out of the page", fontsize=9)
fig.tight_layout(); fig.savefig(out + "lenz_and_motional_emf_p5_flux.svg"); fig.savefig(out + "lenz_and_motional_emf_p5_flux.png", dpi=150)

fig, ax = plt.subplots(figsize=(5.5, 3))
emf = [-3, 0, 4, -1]
for i in range(4):
    ax.plot([t[i], t[i + 1]], [emf[i], emf[i]], "b", lw=2.5)
    if i < 3: ax.plot([t[i + 1]] * 2, [emf[i], emf[i + 1]], "b:", lw=1)
for i, lab in enumerate(["CW", "none", "CCW", "CW"]):
    ax.text((t[i] + t[i + 1]) / 2, emf[i] + (0.4 if emf[i] >= 0 else -0.8), lab, ha="center", fontsize=9)
base(ax, r"emf $\mathcal{E}$ (mV), CCW +"); ax.set_yticks(range(-4, 6)); ax.set_ylim(-4.2, 5.2)
fig.tight_layout(); fig.savefig(out + "lenz_and_motional_emf_ans_p5.svg"); fig.savefig(out + "lenz_and_motional_emf_ans_p5.png", dpi=150)
