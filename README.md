# Thermalization Deadline Limits

**How much extra time does accurate thermalization require when every run must finish by the same deadline?** For one qubit with an unknown energy splitting, this project establishes a sharp distinction between a deterministic deadline and a random stopping time.

The temperature is known. The guarantees depend on which features of the
Hamiltonian are supplied to the controller.

| Hamiltonian promise | Thermalization result |
|---|---|
| Known field strength, arbitrary unknown direction | One Bell probe attains the exact optimal common time with ideal instantaneous controls. |
| Unknown direction and strength throughout the unit ball in thermal units | A deterministic deadline has logarithmic accuracy cost. Exact random stopping has finite optimal worst-case mean. |
| Known axis, unknown coefficient on a thermal interval | The same deadline and stopping orders hold, with an explicit error lower bound. |

## Unknown direction

For a qubit with dimensionless field radius $`r>0`$, the optimal common
time when that radius is known is

```math
T_*(r)=\frac{\beta\hbar}{2r}\arcsin(\tanh r).
```

A Bell probe and one known phase gate turn one forward exposure into
polarization along the unknown Gibbs direction. An antipodal-field
comparison gives the matching time lower bound. In the single
uninterrupted exposure model, separable probes reach at most two-thirds of
the Bell polarization at a given duration.

When both the radius and direction are unknown and $`r\le1`$, a separate
Bell experiment provides a radial coin. An analytic Bernoulli factory
uses it to retain the polarized state with exactly the probability needed
for Gibbs preparation. Truncating the factory gives a fixed deadline that
includes every finite-duration control pulse. See the
[unknown-direction proof](science/unknown_axis.md).

## Known axis and unknown coefficient

The original axial family is

```math
H_y=\frac{y}{\beta}Z,\qquad -1\le y\le1,
\qquad
\gamma_y=\frac{I-\tanh(y)Z}{2}.
```

The same parameter-independent machine must work throughout this interval. It can use coherent controls, auxiliary systems, measurements and feedback. Accuracy is the trace distance of the unconditional output marginal from the Gibbs state.

| Finishing requirement | Optimal time dependence | Control model |
|---|---|---|
| Common deadline, uniform error at most $`\varepsilon`$ | $`\Theta(\beta\hbar\log(1/\varepsilon))`$ as $`\varepsilon\downarrow0`$ | Finite controls at each accuracy; all pulse durations count |
| Exact output after almost-sure termination | Worst-case mean $`\Theta(\beta\hbar)`$ | Ideal instantaneous instruments and potentially unbounded histories |
| Exact stopping with deadline exceeded with probability at most $`\eta`$, uniformly in $`y`$ | $`\Theta(\beta\hbar\log(1/\eta))`$ as $`\eta\downarrow0`$ | The same ideal stopping model |

In particular, every deterministic machine with deadline $`T`$ obeys

```math
\sup_{y\in[-1,1]}D(\rho_T(y),\gamma_y)
\ge\frac{3}{400}\exp\!\left[-\frac{12T}{\beta\hbar}\right].
```

Arbitrary control strength and apparatus size do not remove this error floor. Conversely, a Ramsey experiment combined with the [Nacu–Peres analytic coin-simulation theorem](references/RELATED_WORK.md#nacu-peres-analytic-coin-simulation) gives the matching order. The finite-deadline construction replaces any input state, including one entangled with an untouched reference.

## Read the science

Start with the [operational model and exact claims](science/model.md), then follow the [scientific reading route](science/README.md).

| To understand | Read |
|---|---|
| Why a finite exposure budget restricts every controlled response | [Analytic responses and adaptive instruments](science/analytic_response.md) |
| How the Gibbs poles force a quantitative error floor | [The deadline bound](science/deadline_bound.md) |
| How unknown dynamics produce exactly the needed thermal statistics | [Ramsey coins and Gibbs preparation](science/thermal_coin.md) |
| Why finite control pulses preserve the upper bound | [Finite controls and elapsed time](science/finite_controls.md) |
| How exactness coexists with finite mean time and unavoidable late runs | [Stopping times and deadline quantiles](science/stopping_time.md) |
| How one circuit handles unknown eigenvectors and field strength | [Unknown-direction preparation](science/unknown_axis.md) |
| What the result says about thermalization and what it leaves open | [Physical interpretation](science/interpretation.md) |
| Which ingredients are inherited and which operational conclusion is established here | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [LLM reading guide](llms.txt) maps questions to their authoritative files.

## Learn the project

The single educational anchor is **Nielsen and Chuang, *Quantum Computation and
Quantum Information*, 10th Anniversary Edition (2010)**. The
[Nielsen–Chuang bridge](learning/NIELSEN_CHUANG_BRIDGE.md) connects its quantum
foundations to the unknown-Hamiltonian model, the approximation argument and
the stopping-time distinction.

The [30-milestone map](learning/MILESTONES.md) develops the background and then
the research story, with understanding targets, dependencies and links to the
authoritative proofs. Start at the [learning route](learning/README.md), or use
the direct scientific route above.

## Reproduce the checks

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check_identities.py
python3 verification/constants_certificate.py
python3 verification/check_unknown_axis.py
```

The [verification account](verification/README.md) explains the distinction between the exact rational certificate, high-precision identity checks and the general written proofs. The finite checks do not implement or benchmark a complete Bernoulli factory.

## Scope

The energy interval is fixed in thermal units. The conclusions do not supply a joint low-temperature theorem for a fixed laboratory gap interval. Machine size, control amplitude, gate complexity, memory and thermodynamic work are unrestricted. The exact random-time construction uses ideal operations; the finite-control result establishes finite-accuracy preparation with every physical pulse duration included. A local autonomous bath or a fixed-strength controller would impose further constraints.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
