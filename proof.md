# 5/8 is optimal for every two-sector analyzer

**Problem 80** (Physics Commons / OpenPhysics-Bench `frontier-boosted-bsm-opt`): unambiguous discrimination
of the four standard dual-rail Bell states with two independent single-photon ancillas, one static passive
interferometer with any number of vacuum modes, and photon-number-resolving detection.

This note proves the 5/8 bound for the whole *two-sector* class of analyzers introduced in accepted issue
[#365](https://github.com/OpenRSI-Foundation/physics-commons/issues/365) (D. Titov,
[split.md](https://github.com/DTitovAI/physics-commons-research/blob/8f8e671f7086a3a48b9f7b5964f7ed6070e2ebdf/problem-80/split.md)),
**without** either of the extra hypotheses (support hypothesis 1, intensity hypothesis 2) that #365 needed.
The bound is quantitative:

$$
P \;\le\; \frac12 + \frac{q\,t_+t_-}{4} \;\le\; \frac58 ,
$$

where $q\le 1/2$ is the weight of the "bunched" ancilla branches and $t_\pm\le1$ are single-photon
"ratio-class masses" of the two sectors (defined in §3). The unrestricted problem remains open.

**Provenance (see Remark 4).** The 5/8 bound for this class is not new as a statement. The unpublished,
unaudited previous frontier run in the OpenPhysics-Bench package (`axf-bsm-astra-1`) claims it, on paper,
for a larger class. That class is signal rails separated by one detector bipartition in some local bases of
the two qubits, with arbitrary ancilla columns. The run checked the logical-basis case of it in Lean. Lemma 2
below, statement and proof route, is taken from that run. What this note adds is a public, self-contained
written proof for the two-sector class, the quantitative form above, and its equality conditions.

## 1. Model and notation

We use the model of the task statement. An analyzer is an $m\times 6$ matrix $U$ with $U^\dagger U=I_6$;
columns $0,1$ are the rails of qubit A, columns $2,3$ those of qubit B, columns $4,5$ carry one photon each.
For a two-qubit input $\psi=\sum_{ab}\psi_{ab}|ab\rangle$ the output state is
$\Psi_\psi=\sum_{ab}\psi_{ab}\,\alpha_a^\dagger\beta_b^\dagger\gamma^\dagger\delta^\dagger|0\rangle$, where
$\alpha_a^\dagger,\beta_b^\dagger,\gamma^\dagger,\delta^\dagger$ create a photon in the output modes given by
columns $a$, $2+b$, $4$, $5$ of $U$. For a detection record $r$ (an occupation of the $m$ outputs with four
photons) the map $\psi\mapsto L_r(\psi)=\langle r|\Psi_\psi\rangle$ is a linear functional, and
$E_r=L_r^\dagger L_r$ is the record's effect on the two qubits; $\sum_r E_r=I_4$. This is the same as the
task's permanent formula: $L_r(|ab\rangle)=\mathrm{perm}(\cdot)/\sqrt{\prod_j n_j!}$.
The record is *conclusive* for the Bell state $|\beta_\sigma\rangle=(I\otimes\sigma)|\Phi^+\rangle$,
$\sigma\in\{I,X,Y,Z\}$, iff $L_r$ is a multiple of $\langle\beta_\sigma|$ (all other Bell amplitudes vanish);
then $\Pr(r\mid\beta_\sigma)=\operatorname{tr}E_r$ and
$$P=\tfrac14\sum_{r\ \text{conclusive}}\operatorname{tr}E_r .$$

For vectors $x,y$ we write $\langle x,y\rangle=\sum_i\bar x_iy_i$.

## 2. The two-sector class (from #365)

The detector modes are split into two sectors $S_+,S_-$. There are orthonormal bases $(u_+,u_-)$ of qubit
A's state space, $(v_+,v_-)$ of qubit B's, and an orthonormal basis $(C_+,C_-)$ of the span of the two
ancilla columns, such that the output columns
$$A_x=\textstyle\sum_a(u_x)_aU_{\cdot,a},\qquad B_y=\sum_b(v_y)_bU_{\cdot,2+b},\qquad C_x$$
are supported in $S_x$ ($x,y\in\{+,-\}$). Nothing else is assumed: any number of modes per sector, complex
entries, arbitrary sector bases, arbitrary preprocessing of the two ancilla modes. (This is exactly the
hypothesis paragraph of #365 split.md; #365 additionally required hypothesis 1 or hypothesis 2.)

In sector $s$ write $a_s(i),b_s(i),c_s(i)$ for the entries of $A_s,B_s,C_s$; each is a unit vector on $S_s$,
and the three are orthonormal. Define the sector amplitude functions (records $\rho$ inside one sector)
$$
X_s(\rho)=\tfrac1{\sqrt2}\langle\rho|A_s^\dagger C_s^{\dagger2}|0\rangle,\quad
Y_s(\rho)=\tfrac1{\sqrt2}\langle\rho|B_s^\dagger C_s^{\dagger2}|0\rangle,\quad
Z_s(\rho)=\langle\rho|A_s^\dagger B_s^\dagger|0\rangle,\quad
W_s(\rho)=\tfrac1{\sqrt2}\langle\rho|C_s^{\dagger2}|0\rangle .
$$
Each of $X_s,Y_s,Z_s,W_s$ is the amplitude function of a normalized state, so e.g.
$\sum_\rho|X_s(\rho)|^2=1$.

**Ancilla.** Write $\gamma=\mu C_++\nu C_-$, $\delta=\mu'C_++\nu'C_-$ with
$\left(\begin{smallmatrix}\mu&\mu'\\\nu&\nu'\end{smallmatrix}\right)$ unitary. Then
$$\gamma^\dagger\delta^\dagger=\tfrac{g_+}{\sqrt2}C_+^{\dagger2}+hC_+^\dagger C_-^\dagger+\tfrac{g_-}{\sqrt2}C_-^{\dagger2},
\qquad g_+=\sqrt2\mu\mu',\ g_-=\sqrt2\nu\nu',\ h=\mu\nu'+\mu'\nu .$$
Unitarity gives $|\mu|=|\nu'|$, $|\mu'|=|\nu|$, hence $|g_+|=|g_-|$. Put $q=|g_\pm|^2$ and $\tau=|h|^2$;
normalization gives $2q+\tau=1$, and $q=2|\mu\mu'|^2\le(|\mu|^2+|\mu'|^2)^2/2=1/2$.

## 3. Statement

For a sector $s$, call two detectors $i,j\in S_s$ with $a_s(i)b_s(i)a_s(j)b_s(j)\neq0$ *equivalent* if
$(b_s(i)/a_s(i))^2=(b_s(j)/a_s(j))^2$, i.e. $b_s=\pm z\,a_s$ on the class for one complex $z$. Let
$$t_s=\max_{\text{classes }K}\ \sum_{i\in K}|a_s(i)\,b_s(i)|\ \in[0,1]\qquad(t_s=0\text{ if there is no class}).$$

**Theorem.** Every two-sector analyzer satisfies $P\le \frac12+\frac{q\,t_+t_-}{4}\le\frac58$.

The reference six-mode circuit (Olivo–Grosshans Fig. 1; the matrix in #365 split.md) has $q=1/2$,
$t_+=t_-=1$ and $P=5/8$, so the bound is attained.

## 4. Proof

### 4.1 Expansion by the sector count

Expand the input in the sector bases: $\psi=\sum_{xy}\tilde\psi_{xy}\,u_x\otimes v_y$, so
$L_r(\psi)=\sum_{xy}\tilde\psi_{xy}\,\omega_{xy}(r)$ with
$\omega_{xy}(r)=\langle r|A_x^\dagger B_y^\dagger\gamma^\dagger\delta^\dagger|0\rangle$, and
$\operatorname{tr}E_r=\sum_{xy}|\omega_{xy}(r)|^2$. Write $r=(r_+,r_-)$ for its parts in the two sectors and
$N=|r_+|$ for the number of photons detected in $S_+$. Since every column is supported in one sector,
amplitudes factorize over the sectors, and the product input $u_x\otimes v_y$ with the ancilla branch that has
$k$ photons in $C_+$ only produces $N=[x{=}+]+[y{=}+]+k$. Hence:

| $N$ | nonzero $\omega_{xy}(r)$ |
|---|---|
| 4, 0 | only $\omega_{++}$ (resp. only $\omega_{--}$) |
| 3 | $\omega_{++}=h\cdots$, $\ \omega_{+-}=g_+X_+(r_+)\,b_-(r_-)$, $\ \omega_{-+}=g_+Y_+(r_+)\,a_-(r_-)$, $\ \omega_{--}=0$ |
| 2 | $\omega_{++}=g_-Z_+(r_+)W_-(r_-)$, $\ \omega_{--}=g_+W_+(r_+)Z_-(r_-)$, $\ \omega_{+-},\omega_{-+}\propto h$ |
| 1 | $\omega_{+-}=g_-a_+(r_+)\,Y_-(r_-)$, $\ \omega_{-+}=g_-b_+(r_+)\,X_-(r_-)$, $\ \omega_{++}=0$ |

(For $N=1,3$ the single detected photon in the minority sector is a detector index, written $r_\mp$.)
At $N=2$ the two $h$-components are amplitudes of the normalized state
$h\,A_+^\dagger C_+^\dagger B_-^\dagger C_-^\dagger|0\rangle$ and its $A\leftrightarrow B$ partner, so
$\sum_{N=2}|\omega_{+-}|^2\le\tau$.

### 4.2 What a fixed Bell label allows

If $r$ is conclusive for $\beta_\sigma$, then
$\omega_{xy}(r)=c\,\overline{\langle u_x\otimes v_y|\beta_\sigma\rangle}=\frac{c}{\sqrt2}\,
\overline{\langle v_y|\sigma|\bar u_x\rangle}$, i.e. the $2\times2$ matrix $\omega(r)$ is a multiple of
$\Omega_\sigma:=\overline{(V^\dagger\sigma\bar U)^{\mathsf T}}$, where $\bar U=[\bar u_+,\bar u_-]$ and
$V=[v_+,v_-]$. Each $\Omega_\sigma$ is unitary. Consequences:

(a) A matrix proportional to a unitary has $|\omega_{++}|=|\omega_{--}|$ and $|\omega_{+-}|=|\omega_{-+}|$.
Hence $N\in\{0,4\}$ records are never conclusive (three zero entries force $\omega=0$), and conclusive
records at $N\in\{1,3\}$ have $\omega_{++}=\omega_{--}=0$: $\Omega_\sigma$ is antidiagonal.

(b) **Lemma 1.** If $\Omega_\sigma$ and $\Omega_{\sigma'}$ are both antidiagonal, then
$\Omega_{\sigma'}[-,+]/\Omega_{\sigma'}[+,-]=\pm\,\Omega_\sigma[-,+]/\Omega_\sigma[+,-]$.

*Proof.* $\Omega_{\sigma'}^{\mathsf T}\,(\Omega_\sigma^{\mathsf T})^{-1}$ is the complex conjugate of
$V^\dagger\sigma'\sigma^{-1}V$, and $\sigma'\sigma^{-1}=\lambda\pi$ with $|\lambda|=1$ and $\pi$ a Pauli
matrix. The left side is a product of two antidiagonal matrices, hence diagonal, so $v_+$ is an eigenvector of
$\pi$. If $\pi=I$ the two matrices are proportional. Otherwise $V^\dagger\pi V=\mathrm{diag}(\epsilon,-\epsilon)$
with $\epsilon=\pm1$ (traceless Hermitian unitary), so the two rows of $\Omega^{\mathsf T}_{\sigma}$ are
rescaled by $\bar\lambda\epsilon$ and $-\bar\lambda\epsilon$, which flips the sign of the ratio. $\square$

So there is a fixed unit complex number $\rho_0$ such that every conclusive record with $N\in\{1,3\}$ satisfies
$\omega_{-+}=\pm\rho_0\,\omega_{+-}$, with all four displayed factors nonzero. This is the only place where the
fixed Bell basis is used. (For arbitrary maximally entangled effects the ratio could be any phase; see §5.)

### 4.3 Accounting

Using (a), $\operatorname{tr}E_r=2|\omega_{+-}|^2$ at $N=3$ and $N=1$, and
$\operatorname{tr}E_r=2|\omega_{++}|^2+2|\omega_{+-}|^2$ at $N=2$. Therefore
$$4P\le 2q\,(o_3+o_1+M)+2\tau,\tag{1}$$
$$o_3=\!\!\sum_{\substack{N=3\\ \text{concl.}}}\!\!|X_+(r_+)|^2|b_-(r_-)|^2,\quad
o_1=\!\!\sum_{\substack{N=1\\ \text{concl.}}}\!\!|a_+(r_+)|^2|Y_-(r_-)|^2,\quad
M=\!\!\sum_{\substack{N=2\\ \text{concl.}}}\!\!|Z_+(r_+)|^2|W_-(r_-)|^2 .$$

### 4.4 Bounding the three terms

*$o_3\le t_-$.* On a conclusive $N=3$ record, $Y_+(r_+)a_-(j)=\pm\rho_0X_+(r_+)b_-(j)$ ($j=r_-$). Taking moduli,
$|X_+||b_-|=|Y_+||a_-|$, so $|X_+(r_+)|^2|b_-(j)|^2=|X_+Y_+|(r_+)\cdot|a_-b_-|(j)$. Squaring the relation,
$(b_-(j)/a_-(j))^2=\rho_0^{-2}(Y_+(r_+)/X_+(r_+))^2$: for a fixed $r_+$ all admissible $j$ lie in one
equivalence class of sector $-$. Hence
$$o_3\le\sum_{r_+}|X_+Y_+|(r_+)\cdot t_-\le t_-\,\|X_+\|\,\|Y_+\|=t_- .$$

*$o_1\le t_+$*, by the same argument with the roles of the sectors exchanged
($b_+(i)X_-(r_-)=\pm\rho_0a_+(i)Y_-(r_-)$, grouping by $r_-$).

*$M\le\hat B_+\hat B_-$* with $\hat B_s=\sum_\rho|Z_s(\rho)W_s(\rho)|$. By (a),
$|g_-Z_+W_-|=|g_+W_+Z_-|$, i.e. $|Z_+W_-|=|W_+Z_-|$ on conclusive records, so
$|Z_+(r_+)|^2|W_-(r_-)|^2=|Z_+W_+|(r_+)\,|Z_-W_-|(r_-)$; summing over all pairs gives the claim. (No phase
information is needed here.)

### 4.5 The two-photon overlap: $\hat B_s\le(2-t_s)/\sqrt2$

Fix a sector and drop its index. For a two-photon record $\{i,j\}$, $|Z|=|a_ib_j+a_jb_i|$ and
$|W|=\sqrt2|c_ic_j|$ if $i\ne j$, while $|Z|=\sqrt2|a_ib_i|$ and $|W|=|c_i|^2$ if $i=j$. Hence
$$\hat B=\tfrac1{\sqrt2}\,\gamma^{\mathsf T}T\gamma,\qquad T_{ij}=|a_ib_j+a_jb_i|,\quad \gamma_i=|c_i|,\ \|\gamma\|=1,$$
and it suffices to prove:

**Lemma 2 (T-lemma).** Let $a,b\in\mathbb C^n$ be orthonormal and let $K$ be an equivalence class as in §3
(so $b_i=\epsilon_i z a_i$ on $K$ with $\epsilon_i=\pm1$, $a_i\neq0$) with mass $m=\sum_K|a_ib_i|$. Then
$\gamma^{\mathsf T}T\gamma\le 2-m$ for every unit $\gamma\ge0$.

Applying it to a class of mass $t$ gives $\hat B\le(2-t)/\sqrt2$. (If there is no class, $t=0$ and
$\gamma^{\mathsf T}T\gamma\le2(\sum|a_i|\gamma_i)(\sum|b_i|\gamma_i)\le2$.)

*Proof of Lemma 2.* Multiplying $b$ by a phase changes neither $T$ nor orthogonality, so take $z=\theta>0$.
Let $K_\pm=\{i\in K:\epsilon_i=\pm1\}$, $R$ the remaining coordinates, $A_\pm=\|a_{K_\pm}\|^2$,
$A=A_++A_-$, $\alpha=\theta A_+$, $\beta=\theta A_-$ (so $m=\alpha+\beta$), $A_R=1-A$,
$B_R=\|b_R\|^2=1-\theta^2A$, $k=\sqrt{A_RB_R}$, $s=(\theta+\theta^{-1})/2\ge1$.

*Constraints.* $\langle a_R,b_R\rangle=-\langle a_K,b_K\rangle=-\theta(A_+-A_-)$, so by Cauchy–Schwarz
$|\alpha-\beta|\le k$. Also $m\le\|a_K\|\|b_K\|\le1$ and
$k^2=(1-m/\theta)(1-m\theta)=1+m^2-2ms\le(1-m)^2$, so $k\le1-m$ and therefore
$\max(\alpha,\beta)\le\frac12(m+|\alpha-\beta|)\le\frac12$.

*Block form.* For $i,j\in K_\pm$: $a_ib_j+a_jb_i=\pm2\theta a_ia_j$; for $i\in K_+,j\in K_-$ it is $0$; for
$i\in K_\pm$, $j\in R$ it is $a_i(b_j\pm\theta a_j)$. Write $p,p',r$ for the norms of $\gamma$ on
$K_+,K_-,R$. By Cauchy–Schwarz,
$$\tfrac12\gamma^{\mathsf T}T\gamma\le \alpha p^2+\beta p'^2+\sqrt{A_+}\,\eta_+\,pr+\sqrt{A_-}\,\eta_-\,p'r+k\,r^2,$$
where $\eta_\pm=\|b_R\pm\theta a_R\|$ and the last term uses
$\gamma_R^{\mathsf T}T_{RR}\gamma_R\le\|T_{RR}\|_F\,r^2$ with
$\|T_{RR}\|_F^2=2A_RB_R+2|\langle a_R,b_R\rangle|^2\le4A_RB_R$.
Expanding, $\eta_\pm^2=1+\theta^2-4\theta^2A_\pm$, so $A_+\eta_+^2=2\alpha(s-2\alpha)$ and
$A_-\eta_-^2=2\beta(s-2\beta)$.

*Scalar inequality.* Let $L=1-m/2$. If $\alpha=\beta=\frac12$ then $m=1$, $k=0$, $\theta=1$, $s=1$ and the
cross terms vanish, so the form is $\le\frac12(p^2+p'^2)\le L$. Otherwise $P_1=2-3\alpha-\beta>0$ and
$P_2=2-\alpha-3\beta>0$, and $L-\alpha=P_1/2$, $L-\beta=P_2/2$. By AM–GM,
$\sqrt{2\alpha(s-2\alpha)}\,pr\le (L-\alpha)p^2+\frac{\alpha(s-2\alpha)}{P_1}r^2$, and likewise for $\beta$.
So it suffices that
$$\Phi:=\frac{\alpha(s-2\alpha)}{P_1}+\frac{\beta(s-2\beta)}{P_2}+k\ \le\ 1-\frac m2 .$$
(Here $m=\theta A>0$.) Put $c_1=\frac\alpha{P_1}+\frac\beta{P_2}$ and
$c_2=\frac{2\alpha^2}{P_1}+\frac{2\beta^2}{P_2}$. Using $s=(1+m^2-k^2)/(2m)$,
$\Phi(k)=c_1\frac{1+m^2-k^2}{2m}-c_2+k$ is a concave function of $k\in[0,1-m]$ with
$\Phi'(k)\ge\Phi'(1-m)=1-c_1(1-m)/m\ge0$, because $1-m\le P_1$ and $1-m\le P_2$ (each equivalent to
$\alpha\le\frac12$, resp. $\beta\le\frac12$). Hence $\Phi(k)\le\Phi(1-m)=c_1-c_2+1-m$, and
$$c_1-c_2-\frac m2=\frac{\beta-\alpha}2\Big(\frac\alpha{P_1}-\frac\beta{P_2}\Big)
=-\frac{(\alpha-\beta)^2(2-\alpha-\beta)}{2P_1P_2}\le0 ,$$
using $\alpha P_2-\beta P_1=(\alpha-\beta)(2-\alpha-\beta)$. So $\Phi\le1-m/2$. $\square$

### 4.6 Conclusion

By (1) and §4.4–4.5,
$$4P\le2q\Big(t_++t_-+\frac{(2-t_+)(2-t_-)}2\Big)+2\tau=2q\Big(2+\frac{t_+t_-}2\Big)+2(1-2q)=2+q\,t_+t_- ,$$
so $P\le\frac12+\frac{q\,t_+t_-}4\le\frac12+\frac18=\frac58$. $\blacksquare$

## 5. Remarks

1. **Relation to #365.** #365 split.md proves $P\le5/8$ in this class under hypothesis 1
   ($m_J\le1/2$ in a sector) or hypothesis 2 (proportional intensities in both sectors). The theorem above
   needs neither, allows arbitrary sector bases and ancilla preprocessing, and gives the quantitative form
   $\frac12+\frac{qt_+t_-}4$. Its accounting (1) is the same tie structure as #365's
   $P\le(2+2qM)/4$, refined by keeping the $N=1,3$ terms and bounding them through Lemma 1.
   The proof does not use any statement of #365 beyond the definition of the class.
   Numerical cross-check (`numerics/twosector_check.py`): gradient search plus exact polishing restricted to
   two-sector analyzers (sector sizes (3,3), (3,4), (4,4), (4,5), (5,5), (2,4)) never violates
   $\frac12+\frac{qt_+t_-}4$ beyond $10^{-9}$ and reaches it with $P=5/8$.
2. **Equality.** Equality needs $q=1/2$ (the ancilla columns enter the two sectors as a balanced
   Hong–Ou–Mandel pair), $t_+=t_-=1$ (in each sector $b=\pm z\,a$ on all detectors) and equality in
   Lemma 2; the reference circuit is such a case.
3. **The fixed Bell basis is necessary.** If every record inducing *any* maximally entangled effect were
   counted (generalized fusion), two single-photon ancillas reach $2/3>5/8$: our numerical search
   (`numerics/me_search.py`) finds six-mode analyzers whose maximally-entangled conclusive mass is $2/3$ to
   $10^{-16}$ after exact-constraint polishing, while the same devices have essentially zero standard-Bell
   success. Hence no argument that only uses "conclusive effects have scalar partial traces" can prove
   anything below $2/3$; in the proof above the fixed basis enters through Lemma 1.
4. **Relation to the previous frontier run `axf-bsm-astra-1`** (OpenPhysics-Bench package
   `frontier-boosted-bsm-opt`; unpublished, unaudited, not redistributable, so it is only summarised here).
   *Its classes.* According to its record, it proves in Lean 5/8 for signal rails separated in the logical basis: one common detector
   bipartition, with rail 0 of both qubits on one side and rail 1 on the other (up to relabelling), arbitrary
   ancilla columns. On paper it extends this to arbitrary local bases of the two qubits with one common
   bipartition. That class contains every two-sector analyzer. Later in the run, on paper with rational
   certificates, it also covers different bipartitions for the two qubits. So the run already claims the bound
   of this note: on paper for the whole two-sector class, and in Lean for the two-sector analyzers whose sector
   bases are the logical bases. An earlier version of this remark said the run covered only the logical basis.
   That was wrong.
   *Lemma 2.* The run states the inequality $\|T\|_{op}\le2-M$ and proves it as follows: Frobenius base case,
   phase rotation to a positive ratio, the two sign sets and the rest, the block form, a Frobenius bound on
   the remaining block, a Schur complement, and a scalar inequality. The agent read that statement and proof
   (one excerpt of the run's record; trace/trajectory.md names the call) before deriving §4.5. Our proof
   follows the same route. Our AM–GM step is the Schur-complement step written for the reduced $3	imes3$
   form. Only the last scalar inequality is argued differently: concavity in $k$ and the closed-form identity
   for $\Phi(1-m)$, where the run uses monotonicity in $D^2$ and then in $\sqrt{A_RB_R}$. The run also has a
   Lean lemma for its block step. We did not see it before writing `lean/TwoSector.lean` and found it only when
   re-checking the record for this revision.
   *Lemma 1 and the accounting (§4.1–4.4).* The run's separated-rail proof also bounds the
   one/three-photon-sector records by a ratio-class mass and the two-photon overlap by applying the
   $T$-inequality in both sectors, as our §4.3–4.5 do. The agent had not read that part of the run's record
   when writing §4. It had read the run's progress note saying that its proof links a one-photon amplitude
   ratio to the two-photon interference needed for a conclusive record. We therefore do not claim the
   architecture as independent.
   *What is new here.* (i) A public, self-contained written proof for the two-sector class with arbitrary
   sector bases. The run's version is unpublished, and its general-basis step is only on paper. (ii) The
   quantitative bound $P\lerac12+rac{q\,t_+t_-}4$ and the equality conditions of Remark 2. (iii) The
   numerical checks in this repository. Relative to the accepted Physics Commons issues, the class bound
   without hypotheses 1 and 2 of #365 is also new.
5. **What remains.** The unrestricted optimum is still only known to lie in $[5/8,\,0.74999]$
   (#365). General interferometers need not split into sectors; our numerical searches over unrestricted
   analyzers with 6–10 modes (README) never exceed $5/8$.
6. **Scope versus #365.** #365's hypothesis-1/2 theorem also covers counting arbitrary maximally entangled
   effects; the theorem here is for the standard Bell basis, which is the task's success criterion.
   We have not checked whether the maximally-entangled version holds in the whole two-sector class.
