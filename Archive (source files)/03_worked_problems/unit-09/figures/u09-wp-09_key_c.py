import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(5.5,3.6))
ax.plot([0,2],[-3,-3],'C3',lw=2.5);ax.plot([2,4],[0,0],'C3',lw=2.5);ax.plot([4,8],[0,6],'C3',lw=2.5)
for x,y in [(1,-3),(3,0),(6,3)]: ax.plot(x,y,'ko'); ax.annotate(f'({x} cm, {y}x10$^3$)',(x,y),textcoords='offset points',xytext=(5,6),fontsize=8)
ax.set_xlim(0,8);ax.set_ylim(-4,7);ax.set_xlabel('x (cm)');ax.set_ylabel(r'$E_x$ ($10^3$ V/m)');ax.grid(alpha=.4);ax.axhline(0,c='k',lw=.8)
plt.tight_layout();plt.savefig('u09-wp-09_key_c.svg');plt.savefig('u09-wp-09_key_c.png',dpi=90)
