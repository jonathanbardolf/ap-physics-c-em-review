import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=np.array([1,1.5,2,3,4,6.]);V=np.array([7.46,6.08,4.97,3.57,2.48,1.06]);x=np.log(r)
p=np.polyfit(x,V,1);xx=np.linspace(-0.1,2,10)
fig,ax=plt.subplots(figsize=(5.5,3.8))
ax.plot(x,V,'ko');ax.plot(xx,np.polyval(p,xx),'C0');ax.set_xlim(0,2);ax.set_ylim(0,9)
ax.set_xlabel('ln(r / 1 cm)');ax.set_ylabel('V (V)');ax.grid(alpha=.4)
ax.annotate(f'best fit: slope = {p[0]:.2f} V',(1,5.0),fontsize=9)
plt.tight_layout();plt.savefig('u09-wp-10_key_c.svg');plt.savefig('u09-wp-10_key_c.png',dpi=90)
