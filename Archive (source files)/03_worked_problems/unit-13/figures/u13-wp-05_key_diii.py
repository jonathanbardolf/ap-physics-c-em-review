import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
tau1=0.225; tau2=0.075; T=1.0
t=np.linspace(0,T,400); i1=4*(1-np.exp(-t/tau1))
t2=np.linspace(T,T+0.4,300); i2=i1[-1]*np.exp(-(t2-T)/tau2)
fig,ax=plt.subplots(figsize=(6.5,3.6))
ax.plot(t,i1,'C0',lw=2); ax.plot(t2,i2,'C0',lw=2)
ax.axhline(4,ls=':',c='gray'); ax.axvline(T,ls='--',c='gray')
ax.text(0.02,4.1,'asymptote 4.0 A',fontsize=8); ax.text(T+0.01,3.2,'switch opens\n(I_L continuous)',fontsize=8)
ax.annotate('slope = 17.8 A/s\n(tau = 0.225 s)',xy=(0.05,0.9),xytext=(0.3,0.6),fontsize=8,arrowprops=dict(arrowstyle='->'))
ax.text(T+0.12,1.3,'tau = 0.075 s',fontsize=8)
ax.set_xlabel('t (s)'); ax.set_ylabel('I_L (A)'); ax.set_ylim(0,4.6); ax.set_title('Inductor current: closing at t = 0, reopening at t = 1.0 s (schematic timing)')
ax.title.set_fontsize(9)
fig.tight_layout(); fig.savefig('figures/u13-wp-05_key_diii.svg'); fig.savefig('figures/u13-wp-05_key_diii.png',dpi=90)
