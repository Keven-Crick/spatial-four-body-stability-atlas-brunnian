# A Certified Stability Phase Diagram, Lyapunov-Unstable Resonance Curve, and Non-Borromean Brunnian Periodic Orbit in the Spatial Four-Body Problem

- **Author:** Keven Crick (`kevencrick@icloud.com`, ORCID [`0009-0005-1705-5205`](https://orcid.org/0009-0005-1705-5205)), Independent Researcher
- **Version:** `1.0.0` (December 25, 2026)
- **DOI:** [`10.5281/zenodo.25632104`](https://doi.org/10.5281/zenodo.25632104) (Concept DOI [`10.5281/zenodo.25632103`](https://doi.org/10.5281/zenodo.25632103))
- **License:** Apache-2.0

## Overview

This manuscript presents a computer-assisted stability phase diagram for spatial relative periodic orbits of a Newtonian four-body planet--two-moons--star system (planet mass $1$, star mass $M \in \{1000, 10^4\}$, moons $m_{1,2} = 10^{-4}(1\pm\delta)$, together with three unequal-total-mass $M = 10^4$ singular-twist orbits having $m_2 = 10^{-4}$ and $m_1 \in [2.13, 2.59]\times 10^{-4}$), parameterized by orbital frequency $n$ and moon mass asymmetry $\delta = (m_1 - m_2)/(m_1 + m_2)$.

Three distinct levels of stability are strictly separated throughout:

1. **Level (a) — Linear (spectral) stability:** six simple elliptic Floquet multiplier pairs strictly on the unit circle with certified Krein signatures.
2. **Level (b) — Positive-measure invariant KAM tori and finite-time bounds:** isoenergetic real-analytic invariant $6$-tori on the orbit's own energy-momentum level (`green-I`, $\det B \neq 0$), invariant $7$-tori in the $14$-dimensional reduced phase space at fixed angular momentum with energy free (`green-K`, Kolmogorov condition $\det\operatorname{Hess} H \neq 0$ via Pöschel's Theorem A, `arXiv:0908.2234`), and polynomial finite-time Birkhoff confinement ($\ge c r^{-3}$ returns, `cyan-f`).
3. **Level (c) — Infinite-time Lyapunov stability:** refuted on the certified resonance curve $\Gamma$ and open everywhere else.

## Contribution Classification and Compounding Leverage

| Component | Contribution Badge | Summary |
|---|---|---|
| Resonance curve $\Gamma$ (`s0`--`s5`) | **Original Discovery** | Real-analytic curve of linearly stable yet Lyapunov-unstable unequal-moon $L6a4$ orbits ($2\theta_5 = \theta_6 \pmod{2\pi}$, $\delta$ up to $\delta_{\max} \approx 0.22272105$ and back to $0.190913$, $|c| \in [0.005972, 0.006635]$). |
| Second verifier at two orbits of $\Gamma$ | **Independent Verification** | Separate 384-bit integer-ball Taylor/Gronwall/Newton--Kantorovich/Gershgorin verifier built from equations alone, confirming $\delta = 0$ and $\delta = 125345022783717/562949953421312$. |
| Kolmogorov $7$-tori at $8$ twist zeros (`M1`, `M2`) | **Rediscovery + Extension** | Classical Kolmogorov/Pöschel criterion adapted via exact Keplerian-clock subtraction $u - \alpha B e_6$ across $3$ ($M=1000$) and $5$ ($M=10^4$) singular-twist orbits. |
| Coherent order-$5$ twistless resonance (`M5`) | **Original Discovery** | Certified witness of $\theta_1 + 2\theta_3 + \theta_4 = \theta_6 \pmod{2\pi}$ with $k^\top B k = 0$ near $(\delta, n) \approx (0.722191, 0.782323)$; order-$5$ coefficient and stability open. |
| Period-$9,17,19$ curves (`N1`) & $9$-turn intervals (`N2`) | **Rediscovery + Extension** | Symplectic branching without reversing symmetry plus flow-free basis certifying linearly stable $18\pi$ orbits ($|\delta| \le 0.001$ at $n=0.7795$, contraction $\le 2.5\times 10^{-3}$; $|\delta| \le 0.00015$ at $n=0.7796$ with $L6a4$-linked tubes). |
| $133$-record atlas & positive-area KAM box beside $\Gamma$ | **Original Discovery** | Five connected slices ($25$ two-program junctions, downward-rounded `green-I` coverage $\ge 98.98\%$) and positive-area KAM box (`area` $\approx 2.00\times 10^{-8}$) proved within $[10^{-6}-e, 3\times 10^{-6}+e]$ in $n$ of $\Gamma$ ($e=10^{-14}$ main, $e=10^{-10}$ second). |
| Non-Borromean Brunnian $w^3$ orbit | **Original Discovery** | Linearly stable one-turn orbit at $n = 0.7800884837802147$, $|\delta| \le 10^{-14}$ realizing the closed $3$-braid $w^3$ (Brunnian, determinant $1296$ vs. $16$ for $L6a4$), coexisting with $L6a4$ at $\delta = 0$. Level (a) linear stability only. |

## Scope, Limitations, and Related Publications

- **Hardware scope:** All C++ interval verifiers executed on `x86_64` (single instruction set). Pure exact-rational checks (including the independent-verifier comparison and the box-to-$\Gamma$ distance proof) were verified bit-identically on `x86_64` and `aarch64`.
- **Undecided and numerical items:** Rüssmann's second-order twist on the energy level (`M3`) remains undecided after two failed 8192-return windowed frequency measurements. The double-degeneracy point (`M4`), the fold termination of $\Gamma$, the link termination near $n \approx 0.783$, the 10-branch period-multiplying family tree, and the 19-point continuation of the $w^3$ family are floating-point numerical context without error bounds.
- **Standalone $w^3$ scope:** Certified at one frequency $n$ ($|\delta| \le 10^{-14}$), linear stability (level a) only, single interval verifier, `x86_64` single-ISA; no KAM tori or Lyapunov stability claimed.
- **Companion Zenodo publications:** Keven Crick (2026), *The Mathematics of Linked Gravitational Orbits*, v1.0.0 DOI `10.5281/zenodo.25540154` (Concept DOI `10.5281/zenodo.25540153`); *Interval-Certified 3D Spatial Gravitational Links and Borromean Rings under Pure Newtonian Gravity*, v1.0.0 DOI `10.5281/zenodo.25496914` (Concept DOI `10.5281/zenodo.25496913`); *Unlinked Confocal Kepler Ellipses and the Instability of Borromean Gravitational Orbits*, v1.0.0 DOI `10.5281/zenodo.25552278` (Concept DOI `10.5281/zenodo.25552277`).

## Files

- `main.tex`, `references.bib`, `main.pdf`: 19-page publication-grade LaTeX manuscript and compiled vector PDF (0 warnings, 0 overfulls, 0 underfulls, 0 Type-3 fonts).
- `.zenodo.json`, `CITATION.cff`: archival and citation metadata.
- `SHA256SUMS`: strict SHA-256 manifest of all files in this directory.
