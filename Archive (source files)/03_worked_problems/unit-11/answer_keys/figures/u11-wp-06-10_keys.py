import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os; o=os.path.dirname(os.path.abspath(__file__))+'/'
def save(f,n): f.tight_layout(); f.savefig(o+n+'.svg'); f.savefig(o+n+'.png',dpi=110); plt.close(f)
# wp-06 d
f,ax=plt.subplots(figsize=(5.5,3.4)); a,b=1.0,3.0; r=np.linspace(a,b,50); V=600*(b-r)/100*1  # 12 V case (E=600 V/m, r in cm)
ax.plot(r,V,'C3',lw=2.5); ax.set_xlabel('r (cm)'); ax.set_ylabel('V(r) (V)'); ax.set_xlim(0,3.5); ax.set_ylim(0,14)
ax.set_xticks([1,3]); ax.set_xticklabels(['a','b']); ax.set_yticks([0,12]); ax.set_yticklabels(['0','$\\Delta V$ (12 V in part e)'])
ax.annotate('straight line, slope = $-E$ (constant)',(1.9,9)); ax.set_title('u11-wp-06 (d): V(r), outer surface at V = 0',fontsize=10); save(f,'u11-wp-06_key_d')
# wp-08 C
f,ax=plt.subplots(figsize=(5.5,3.4)); r_,R_=1,3; tau=1; t=np.linspace(0,5,200); E=1
V=E*(1-r_/(R_+r_)*np.exp(-t/tau)); ax.plot(t,V,'C3',lw=2.5); ax.axhline(1,ls=':',c='gray')
ax.set_yticks([R_/(R_+r_),1]); ax.set_yticklabels(['$\\mathcal{E}R/(R+r)$','$\\mathcal{E}$']); ax.set_xticks([1]); ax.set_xticklabels(['$(R+r)C$'])
ax.set_xlabel('t'); ax.set_ylabel('$\\Delta V_T$'); ax.set_ylim(0,1.15); ax.set_title('u11-wp-08 (C): drawn for R = 3r',fontsize=10); save(f,'u11-wp-08_key_C')
# wp-09 bars
f,ax=plt.subplots(figsize=(5.5,3.4)); ax.bar(['t = 0','t = $t_1$','t = $2t_1$','t → ∞'],[8,2,.5,0],color=['C0','C3','C3','C3'],edgecolor='k')
ax.text(3,.2,'0',ha='center',fontsize=13); ax.set_yticks(range(9)); ax.set_yticklabels([]); ax.grid(axis='y'); ax.set_ylabel('P (grid units)'); save(f,'u11-wp-09_key_A')
# wp-09 P
f,ax=plt.subplots(figsize=(5.5,3.4)); t=np.linspace(0,4.2,300)
ax.plot(t,np.exp(-2*t),'C3',lw=2.5,label='R'); ax.plot(t,.5*np.exp(-t),'C0--',lw=2.5,label='2R (dashed)')
ax.set_yticks([.5,1]); ax.set_yticklabels(['$P_0/2$','$P_0$']); ax.set_xticks([1,2,3,4]); ax.set_xticklabels(['RC','2RC','3RC','4RC'])
ax.set_xlabel('t'); ax.set_ylabel('P'); ax.legend(); ax.set_title('areas equal ($Q_0^2/2C$); curves cross at t = RC ln 2',fontsize=9); save(f,'u11-wp-09_key_CD')
# wp-10
t=np.array([2,4,6,8,10.]);V=np.array([5.85,3.88,2.49,1.66,1.06]);y=np.log(V);m,c=np.polyfit(t,y,1)
f,ax=plt.subplots(figsize=(6,4)); ax.plot(t,y,'ko'); tt=np.linspace(0,10.4,2); ax.plot(tt,m*tt+c,'C3')
ax.set_xlabel('t (s)'); ax.set_ylabel('ln($\\Delta V_C$ / 1 V)'); ax.set_xlim(0,11); ax.set_ylim(0,2.4); ax.grid(alpha=.4)
ax.annotate('slope = −0.213 s$^{-1}$\nC$_2$ = 1/(R|slope|) ≈ 100 μF',(4.8,1.7)); save(f,'u11-wp-10_key_C')
