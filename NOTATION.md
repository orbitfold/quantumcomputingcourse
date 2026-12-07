# Notation and conventions

These conventions apply unless an exercise explicitly states a different one. Writing them down is part of avoiding otherwise plausible wrong answers.

## Vectors, matrices, and basis order

States are column vectors over the complex numbers. In plain text, `i` means sqrt(−1); in Python use `1j`. A superscript dagger means conjugate transpose: `A.conj().T`. The inner product is ⟨u|v⟩ = u†v, conjugate-linear in the first argument. In NumPy use `np.vdot(u,v)`. Probabilities use squared magnitudes, never squared complex amplitudes.

For n qubits use |q0 q1 … q(n−1)⟩, with **q0 the most significant bit**. Basis index is sum_j qj 2^(n−1−j). For two qubits the ordered basis is |00⟩, |01⟩, |10⟩, |11⟩. `np.kron(a,b)` places a on the left subsystem. Some SDKs display qubits in a different order; convert explicitly before comparing their outputs.

Matrices act on the rightmost state first: UV|ψ⟩ means apply V and then U. Circuit time proceeds from left to right, so a sequence H then Z gives ZH|ψ⟩. Controlled operations specify control and target; neither is implied by which bit is printed first.

Two normalized pure state vectors differing by exp(iγ) represent the same physical state. Compare |u†v|² with 1 when global phase is irrelevant. Relative phase between components can affect subsequent measurement.

## Standard gates

Use I=[[1,0],[0,1]], X=[[0,1],[1,0]], Y=[[0,−i],[i,0]], Z=diag(1,−1), H=[[1,1],[1,−1]]/√2, S=diag(1,i), and T=diag(1,exp(iπ/4)). R_a(θ)=exp(−iθσ_a/2) for axis a∈{x,y,z}. Angles are radians unless degrees are explicitly stated. CNOT |a,b⟩=|a,b xor a⟩ when the first qubit controls the second.

For a pure qubit cos(θ/2)|0⟩+exp(iφ)sin(θ/2)|1⟩, the Bloch vector is (sinθ cosφ, sinθ sinφ, cosθ). It lies on the unit sphere; mixed states can lie inside it. The widget in module5 displays this convention.

## Measurement and mixed states

A normalized state gives basis probability p(x)=|⟨x|ψ⟩|². A projective outcome with projector P has probability ⟨ψ|P|ψ⟩ and normalized postmeasurement state P|ψ⟩/sqrt(p), when p>0. A zero-probability outcome has no defined conditional state.

Density matrices are Hermitian, positive semidefinite, and have trace1. For a pure vector, ρ=|ψ⟩⟨ψ|. A measurement effect E has probability Tr(Eρ). A Kraus channel acts as sum_k K_kρK_k†, with sum_k K_k†K_k=I. Partial trace discards a subsystem; it is not deleting rows of a matrix.

The capstone's local Pauli noise is E_p(ρ)=(1−p)ρ+(p/3)(XρX+YρY+ZρZ), for p∈[0,1]. Its Bloch shrinkage is 1−4p/3. It is not the differently parameterized channel (1−p)ρ+pI/2. For multiple qubits, lift each Pauli with tensor identities and apply the one-qubit channel independently to each site. Noise after an iteration means after the complete diffuser-times-oracle operation.

## Algorithms and resource claims

An oracle is an explicitly promised operation; its cost convention must be stated. A query count does not automatically include implementing the oracle, data loading, state preparation, controlled powers, error correction, or measurement repetitions. A polynomial improvement over one known classical method is not a proof of advantage over every classical algorithm.

The QFT uses the positive exponent F_N|x⟩=N^(−1/2)sum_y exp(2πixy/N)|y⟩ when that convention is invoked; its inverse uses the negative exponent. Phase estimation states whether U|u⟩=exp(2πiφ)|u⟩ and which bits encode φ. Use the task's explicit register order and output convention.

Set ℏ=1, so time evolution under a Hamiltonian H is exp(−iHt). Distinguish the Hamiltonian H from the Hadamard gate H by context and the stated matrix. Logarithms in information entropies are base2; 0 log2(0) is interpreted as0. Fidelity conventions differ in literature: each task must state whether it uses squared or unsquared fidelity; pure-state squared fidelity is |⟨u|v⟩|².
