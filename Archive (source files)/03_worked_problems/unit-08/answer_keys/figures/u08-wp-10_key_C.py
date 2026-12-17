import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=np.array([.05,.06,.07,.08,.10]); m=np.array([.290,.208,.147,.112,.075]); X=1/r**2
sl,ic=np.polyfit(X,m,1)
f,a=plt.subplots(figsize=(6,4.2)); a.spines[['top','right']].set_visible(False)
a.plot(X,m,'ko'); xx=np.array([0,450]); a.plot(xx,sl*xx+ic,'C3',lw=2); a.set_xlim(0,450); a.set_ylim(0,.35)
a.set_xlabel('$1/r^2$ (m$^{-2}$)'); a.set_ylabel('$\\Delta m$ (g)'); a.grid(alpha=.3); a.text(200,.04,'slope = 7.27e-4 g m$^2$',color='C3')
d='u08-wp-10_key_C'; f.savefig(d+'.svg',bbox_inches='tight'); f.savefig(d+'.png',dpi=90,bbox_inches='tight')
