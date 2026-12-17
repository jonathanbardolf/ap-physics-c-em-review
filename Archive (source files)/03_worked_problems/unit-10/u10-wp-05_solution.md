# u10-wp-05 — Solution

**Decide what is fixed in each step first.** S closed ⇒ $\Delta V=20.0$ V fixed. S open ⇒ the plates are isolated ⇒ $Q$ fixed. Use $C=\kappa C_0$ when the slab fills the gap, $E=\Delta V/d$, and the form of $U$ that uses the fixed quantity ($U=\tfrac12C\Delta V^2$ at fixed $\Delta V$; $U=Q^2/2C$ at fixed $Q$).

## (a)

| End of step | What is fixed | $C$ (pF) | $Q$ (nC) | $\Delta V$ (V) | $E$ (V/m) | $U$ (J) |
|---|---|---|---|---|---|---|
| 1 (air, S closed) | $\Delta V$ | 50.0 | 1.00 | 20.0 | $1.00\times10^4$ | $1.00\times10^{-8}$ |
| 2 (slab in, S closed) | $\Delta V$ | 150 | 3.00 | 20.0 | $1.00\times10^4$ | $3.00\times10^{-8}$ |
| 3 (slab out, S open) | $Q$ | 50.0 | 3.00 | 60.0 | $3.00\times10^4$ | $9.00\times10^{-8}$ |

Working: Step 2, $Q=\kappa C_0\Delta V_0$; $E=\Delta V/d$ unchanged because $\Delta V$ and $d$ are unchanged. Step 3, $\Delta V=Q/C_0=3.00\ \text{nC}/50.0\ \text{pF}=60.0$ V and $U=Q^2/2C_0=(3.00\times10^{-9})^2/(2\cdot50.0\times10^{-12})$.

## (b)
The battery moves $\Delta Q=+2.00$ nC through $20.0$ V:
$$W_{\text{bat}}=\Delta Q\,\Delta V_0=(2.00\times10^{-9})(20.0)=\boxed{4.00\times10^{-8}\ \text{J}}$$
Energy bookkeeping, $W_{\text{bat}}+W_{\text{person}}=\Delta U=3.00\times10^{-8}-1.00\times10^{-8}=2.00\times10^{-8}$ J:
$$W_{\text{person}}=\boxed{-2.00\times10^{-8}\ \text{J}}$$
The person does negative work: they hold the slab back as it moves in. So the field **pulls the slab into the gap** (the pull comes from the fringing field near the plate edges: there the field has a component along the slab's motion, and it attracts the slab's induced surface charges into the stronger-field region between the plates. An ideal uniform field between the plates would exert no force along the slab, which is why this effect is not captured by $E=\Delta V/d$ alone). Half the battery's work is stored; the other half goes into pulling the slab in.

## (c)
Isolated, so $W_{\text{person}}=\Delta U=9.00\times10^{-8}-3.00\times10^{-8}=\boxed{6.00\times10^{-8}\ \text{J}}$ (positive: the field resists removal).
**Why $E$ grows:** with the slab in, its polarization put bound charge next to each plate opposite in sign to the plate's charge, cancelling part of the plate's field ($E=E_{\text{free}}/\kappa$). Pulling the slab out removes that partial cancellation, so the field returns to the full $E=Q/(\varepsilon_0A)$ of $3.00$ nC, three times the field of Step 2.

## (d)
Reconnecting forces $\Delta V$ back to 20.0 V, so $Q\to C_0\Delta V_0=1.00$ nC: $\boxed{2.00\ \text{nC}}$ flows **back into the battery** (from the positive plate into its $+$ terminal).
Work done on the battery: $\boxed{(2.00\times10^{-9})(20.0)=4.00\times10^{-8}\ \text{J}}$ (it is recharged by this amount).
Stored energy falls by $9.00\times10^{-8}-1.00\times10^{-8}=8.00\times10^{-8}$ J, so
$$E_{\text{dissipated}}=8.00\times10^{-8}-4.00\times10^{-8}=\boxed{4.00\times10^{-8}\ \text{J}}$$

**Cycle check.** Over Steps 1→4 the capacitor returns to its Step 1 state. Net battery work: $+4.00-4.00=0$ for Steps 2 and 4 combined. Person: $-2.00+6.00=+4.00\times10^{-8}$ J in, and $4.00\times10^{-8}$ J dissipated. ✓
**Units check.** C·V = J; C²/F = C²/(C/V) = C·V = J ✓.
**Limiting case.** $\kappa=1$ (no slab): every $\Delta U$, $W_{\text{bat}}$, $W_{\text{person}}$ above becomes zero. ✓

> **Points a reader would look for**
> - Stating what is constant in each step (S closed ⇒ $\Delta V$; S open ⇒ $Q$).
> - $E$ unchanged when the slab enters with the battery connected; $E$ triples when it leaves the isolated capacitor.
> - $U$ formula matched to the fixed quantity; $U\to3U$ (connected) vs $U\to3U$ again on removal (isolated, $Q^2/2C$).
> - Battery work $=\Delta Q\,\Delta V$, and $W_{\text{bat}}+W_{\text{ext}}=\Delta U$ (energy accounting, not "energy is conserved in the capacitor").
