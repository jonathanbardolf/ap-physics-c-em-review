"""E(r) and V(r) by region: uniform insulating sphere vs conducting sphere (thin shell), same Q and R.
Units: E in kQ/R^2, V in kQ/R."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

r = np.linspace(0, 3, 600)
ri, ro = r[r <= 1], r[r >= 1]
blue, red = "#1f5fbf", "#c0392b"
fig, axes = plt.subplots(2, 2, figsize=(8.4, 5.2), sharex=True)
cases = [
    ("Uniform insulating sphere", ri, ri * 0 + ri, 1.5 - ri**2 / 2, r"$\propto r$", r"$\frac{kQ}{2R^3}(3R^2-r^2)$"),
    ("Conducting sphere / thin shell", ri, 0 * ri, 1 + 0 * ri, r"$E=0$", r"flat: $V=kQ/R$ (not 0)"),
]
for col, (title, x_in, E_in, V_in, lab_E, lab_V) in enumerate(cases):
    axE, axV = axes[0, col], axes[1, col]
    axE.plot(x_in, E_in, color=blue, lw=2)
    axE.plot(ro, 1 / ro**2, color=blue, lw=2)
    axV.plot(x_in, V_in, color=red, lw=2)
    axV.plot(ro, 1 / ro, color=red, lw=2)
    if col == 1:
        axE.plot([1, 1], [0, 1], ls=":", color="gray")
        axE.plot(1, 0, "o", mfc="white", mec=blue); axE.plot(1, 1, "o", color=blue)
    axE.text(0.5, 1.15 if col == 0 else 0.12, lab_E, ha="center", fontsize=10, color=blue)
    axE.text(2.0, 0.45, r"$\propto 1/r^2$", ha="center", fontsize=10, color=blue)
    axV.text(0.5 if col == 0 else 0.6, 1.72 if col == 0 else 1.12, lab_V, ha="center", fontsize=9, color=red)
    axV.text(2.1, 0.62, r"$kQ/r$", ha="center", fontsize=10, color=red)
    if col == 0:
        axV.plot(0, 1.5, "o", color=red); axV.annotate(r"$V(0)=\frac{3}{2}\frac{kQ}{R}$", (0, 1.5), (0.25, 0.75), fontsize=9,
                                                        arrowprops=dict(arrowstyle="->", lw=0.8))
    axE.set_title(title, fontsize=11)
    for ax in (axE, axV):
        ax.axvline(1, color="gray", lw=0.6, ls="--")
        ax.set_xlim(0, 3); ax.spines[["top", "right"]].set_visible(False)
    axE.set_ylim(0, 1.35); axV.set_ylim(0, 2.0)
    axV.set_xticks([0, 1, 2, 3]); axV.set_xticklabels(["0", "R", "2R", "3R"])
    axV.set_xlabel("distance from centre, $r$")
axes[0, 0].set_ylabel(r"$E\ /\ (kQ/R^2)$"); axes[1, 0].set_ylabel(r"$V\ /\ (kQ/R)$")
fig.text(0.5, 0.005, "V is continuous everywhere (no jumps); E may jump at a surface charge. Where E = 0, V is constant.",
         ha="center", fontsize=9, style="italic")
fig.tight_layout(rect=(0, 0.03, 1, 1))
for ext in ("svg", "png"):
    fig.savefig(f"u09-notes_V-and-E-vs-r.{ext}", dpi=130)
