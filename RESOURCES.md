# Readings, videos, and further study

The teaching notes define the inputs needed for the exercises. Use the assigned free reading for depth and the relevant video segment for another explanation. You do not need to watch an entire long lecture every time its code recurs. Pause, predict a result, and reproduce the calculation before continuing.

Resources were located or checked on2026-12-07. Links can change; playback, regional availability, and caption quality are not guaranteed. Videos are linked rather than copied. Books and papers retain their authors' rights.

## Optional paid books

- **Nielsen and Chuang, Quantum Computation and Quantum Information (10th anniversary edition).** [Publisher](https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE). A substantial companion: linear algebra and quantum mechanics for modules1–9, circuits and algorithms for10–18, noise/error correction/information for19–25. Use topic headings rather than edition-dependent page numbers.
- **Rieffel and Polak, Quantum Computing: A Gentle Introduction.** [MIT Press](https://mitpress.mit.edu/9780262526678/quantum-computing/). An alternative explanation of the mathematics, quantum information, and algorithms, especially useful alongside modules1–18.
- **Watrous, The Theory of Quantum Information.** [Publisher](https://www.cambridge.org/core/books/theory-of-quantum-information/AE4AA5638F808D2CFEB070C55431D897). Advanced follow-on work on mathematical quantum information, especially modules19–21 and25. The author also provides a [free manuscript and course materials](https://jhwatrous.github.io/books-and-courses.html). It is not a comprehensive algorithms or fault-tolerance text.

These books are optional; prices and editions should be checked with the publisher or library. No purchase is needed to complete the required exercises.

## Preparation map

| Module | Topic and reading | Video guide |
| --- | --- | --- |

| 01 | Complex numbers and probability. Read [IBM Single Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), the complex-number and probability preliminaries. Revisit the lesson notes here for the worked arithmetic. | [`V1`](#v1) |
| 02 | Vectors, inner products, and projections. Read [IBM Single Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), state vectors and normalization; use the notes here for inner products and projections. Optional deeper linear algebra: [MIT Quantum Information Science I](https://www.ocw.mit.edu/courses/8-370x-quantum-information-science-i-spring-2018/). | [`V1`](#v1) |
| 03 | Matrices, eigenvectors, and unitary maps. Read [IBM Single Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), unitary operations and their matrix representation. Optional additional lectures: [MIT Quantum Information Science I](https://www.ocw.mit.edu/courses/8-370x-quantum-information-science-i-spring-2018/). | [`V1`](#v1) |
| 04 | Classical information and reversible computation. Read [IBM Single Systems: classical information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/classical-information). For reversible computing lectures, use [MIT Quantum Information Science I, Part 1](https://www.ocw.mit.edu/courses/8-370x-quantum-information-science-i-spring-2018/). | [`V7`](#v7) |
| 05 | Qubit states and the Bloch sphere. Read [IBM Single Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), quantum state vectors and global phase; consult the Bloch-coordinate definitions in this module before doing the geometry exercises. | [`V1`](#v1) |
| 06 | Measurement, basis choice, and the Born rule. Read [IBM Single Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), quantum measurement, and [IBM Multiple Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/introduction) only for its reminder that measurement outcomes are classical data. | [`V1`](#v1) |
| 07 | Single-qubit gates and interference. Read [IBM Single Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), unitary operations; use the explicit gate and rotation conventions in these teaching notes. | [`V1`](#v1) |
| 08 | Tensor products and multi-qubit ordering. Read [IBM Multiple Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/introduction), tensor products, joint measurements, and independent operations. Its tensor-product conventions should be compared explicitly with the q₀-most-significant convention used here. | [`V6`](#v6) |
| 09 | Entanglement and Bell states. Read [IBM Multiple Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/introduction), non-product states and measurement of subsystems. For subsequent applications see [IBM Basics of Quantum Information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information). | [`V6`](#v6) |
| 10 | Circuits, universal gates, and compilation. [Preskill quantum-computation notes](https://preskill.caltech.edu/ph229/): Chapter 6, quantum circuits and universal gates; optionally Nielsen and Chuang, Chapter 4 (paid book). | [`V20`](#v20) |
| 11 | Teleportation and superdense coding. [IBM: entanglement in action](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/introduction): teleportation and superdense coding; optionally Nielsen and Chuang, Sections 1.3.7 and 2.3. | [`V21`](#v21) |
| 12 | Query models, phase kickback, and hidden linear functions. [IBM Fundamentals of Quantum Algorithms](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms): quantum query algorithms, Deutsch–Jozsa, and Bernstein–Vazirani. Use the mathematical discussion; SDK execution is optional. | [`V2`](#v2) |
| 13 | Simon’s algorithm and hidden-subgroup reasoning. [IBM Fundamentals of Quantum Algorithms](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms): Simon’s algorithm; [Preskill algorithm notes](https://www.preskill.caltech.edu/ph219/chap6_20_6A_2022.pdf): hidden-subgroup discussion. | [`V2`](#v2) |
| 14 | Grover search and amplitude amplification. [IBM: Grover’s algorithm](https://quantum.cloud.ibm.com/learning/en/modules/computer-science/grovers): mathematical introduction and oracle construction; [Preskill algorithm notes](https://www.preskill.caltech.edu/ph219/chap6_20_6A_2022.pdf): quantum searching. | [`V22`](#v22) |
| 15 | The quantum Fourier transform. [IBM: quantum Fourier transform](https://eu-de.quantum.cloud.ibm.com/learning/en/modules/computer-science/qft): definitions and bit order; [IBM phase-estimation procedure](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/phase-estimation-procedure): Fourier use in estimation. | [`V3`](#v3) |
| 16 | Quantum phase estimation and spectral information. [IBM: the phase-estimation procedure](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/phase-estimation-procedure); optionally Nielsen and Chuang, Section5.2. | [`V3`](#v3) |
| 17 | Order finding, Shor’s algorithm, and arithmetic resources. [IBM: Shor’s algorithm](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/shor-algorithm): order-finding reduction and modular arithmetic; optionally Nielsen and Chuang, Section5.3. | [`V3`](#v3) |
| 18 | Hamiltonian simulation and product formulas. [Preskill quantum-simulation lecture slides](https://www.preskill.caltech.edu/ph219/Ph-CS-219A-Slides-2020/Ph-CS-219A-Lecture-17-Quantum-Simulation.pdf) and [algorithm notes](https://www.preskill.caltech.edu/ph219/chap6_20_6A_2022.pdf), Section6.8; optional Nielsen and Chuang, quantum simulation discussion in Chapter4. | [`V23`](#v23) |
| 19 | Density operators and subsystems. [IBM: General formulation of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information), density matrices; [Preskill notes](https://www.preskill.caltech.edu/ph229/), chapter 2. | [`V4`](#v4) |
| 20 | Quantum channels and noise models. [IBM: quantum channel basics](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/quantum-channels/quantum-channel-basics); [Preskill notes](https://www.preskill.caltech.edu/ph229/), chapter 3. | [`V4`](#v4) |
| 21 | Characterization, tomography, and benchmarking. [IBM: General formulation of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information), measurements and density matrices; [Magesan, Gambetta and Emerson: randomized benchmarking](https://arxiv.org/abs/1009.3639). | [`V4`](#v4) |
| 22 | Quantum error correction and stabilizers. [IBM: Correcting quantum errors](https://quantum.cloud.ibm.com/learning/en/courses/foundations-of-quantum-error-correction/correcting-quantum-errors/introduction); [Preskill notes](https://www.preskill.caltech.edu/ph229/), chapter7. | [`V5`](#v5) |
| 23 | Fault tolerance, surface codes, and resource estimates. [Preskill: fault-tolerant quantum computation](https://arxiv.org/abs/quant-ph/9712048); [Preskill course notes](https://www.preskill.caltech.edu/ph229/), chapter7 and topological computation. | [`V5`](#v5) |
| 24 | Variational algorithms: VQE and QAOA. [IBM: Variational Quantum Eigensolver](https://quantum.cloud.ibm.com/learning/en/courses/quantum-diagonalization-algorithms/vqe); [Tilly et al., VQE methods and best practices](https://arxiv.org/abs/2111.05176). Optional video: [Qiskit VQE demonstration](https://www.youtube.com/watch?v=uOvITnNq9nk). | [`V4`](#v4) |
| 25 | Quantum information, cryptography, and complexity limits. [IBM: Quantum Key Distribution](https://quantum.cloud.ibm.com/learning/en/modules/computer-science/quantum-key-distribution); [Preskill notes](https://www.preskill.caltech.edu/ph229/), information theory; [de Wolf, quantum computing lecture notes](https://arxiv.org/abs/1907.09415). | [`V4`](#v4) |
| 26 | Modern algorithmic ideas and critical synthesis. [Gilyén et al.: Quantum singular value transformation](https://arxiv.org/abs/1806.01838), definitions and polynomial constraints; [Lin: Quantum Algorithms for Scientific Computation](https://arxiv.org/abs/2201.08309), block encoding and linear systems; [Simons Institute QSVT lecture](https://simons.berkeley.edu/talks/quantum-singular-value-transformation-its-algorithmic-applications), also [on YouTube](https://www.youtube.com/watch?v=4DGNgayZPj8). | [`V5`](#v5) |

## Linked teaching resources

<a id="v1"></a>
### V1: IBM/Qiskit: Single Systems — Understanding Quantum Information & Computation, Lesson 01

[IBM/Qiskit: Single Systems — Understanding Quantum Information & Computation, Lesson 01](https://www.youtube.com/watch?v=3-c4xJa7Flk)

View the complex-number, probability, state-vector, measurement, and unitary-operation sections as the corresponding modules introduce them. Pause to reproduce each calculation. The linked text is the free core reading; video playback was not manually tested.

<a id="v6"></a>
### V6: IBM/Qiskit: Multiple Systems — Understanding Quantum Information & Computation, Lesson 02

[IBM/Qiskit: Multiple Systems — Understanding Quantum Information & Computation, Lesson 02](https://www.youtube.com/watch?v=DfZZS8Spe7U)

For module 8 use tensor products (16:44 and 36:08), quantum states (41:28), and measurement (48:38); then revisit non-product states for module 9. These chapter markers are supplied by the official video description.

<a id="v7"></a>
### V7: MIT OpenCourseWare: Quantum Information Science I (8.370x), Spring 2018

[MIT OpenCourseWare: Quantum Information Science I (8.370x), Spring 2018](https://www.ocw.mit.edu/courses/8-370x-quantum-information-science-i-spring-2018/)

Follow the Part 1 link for foundations, reversible computation, and measurement. This is a free Open Learning Library archive, not a YouTube playlist. Graduate course pacing is faster than this exercise sequence.

<a id="ibm-single"></a>
### IBM-SINGLE: IBM Quantum Learning: Single Systems — Quantum Information

[IBM Quantum Learning: Single Systems — Quantum Information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information)

Read the topic assigned by the module.

<a id="ibm-classical"></a>
### IBM-CLASSICAL: IBM Quantum Learning: Single Systems — Classical Information

[IBM Quantum Learning: Single Systems — Classical Information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/classical-information)

Read the topic assigned by the module.

<a id="ibm-multiple"></a>
### IBM-MULTIPLE: IBM Quantum Learning: Multiple Systems

[IBM Quantum Learning: Multiple Systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/introduction)

Read the topic assigned by the module.

<a id="v2"></a>
### V2: John Watrous / Qiskit — Quantum Query Algorithms, Lesson05

[John Watrous / Qiskit — Quantum Query Algorithms, Lesson05](https://www.youtube.com/watch?v=2wticzHE1vs)

Module12: 5:19–51:53 (query model, kickback, Deutsch–Jozsa, Bernstein–Vazirani). Module13: 51:53–1:18:14 (Simon and classical postprocessing). Pause before each analysis to predict the output distribution.

<a id="v3"></a>
### V3: John Watrous / Qiskit — Phase Estimation and Factoring, Lesson07

[John Watrous / Qiskit — Phase Estimation and Factoring, Lesson07](https://www.youtube.com/watch?v=4nT0BTUxhJY)

Across modules15–17, watch the Fourier-transform, phase-estimation, and factoring explanations in that order. Before resuming each derivation, write the sign convention and what the measured integer means. No hardware run is required.

<a id="v20"></a>
### V20: John Preskill — Quantum Computation, lectures11–12: circuits and universal gates

[John Preskill — Quantum Computation, lectures11–12: circuits and universal gates](https://www.youtube.com/playlist?list=PL0ojjrEqIyPy-1RRD8cTD_lF1hflo89Iu)

Select lectures11 and12 in the officially linked2020 course playlist. Focus on circuit conventions, universal families, and exact versus approximate synthesis; the full universality proof is optional extension.

<a id="v21"></a>
### V21: John Watrous / Qiskit — Entanglement in Action, Lesson04

[John Watrous / Qiskit — Entanglement in Action, Lesson04](https://www.youtube.com/watch?v=GSsElSQgMbU)

Watch7:27–30:54 for teleportation and30:54–40:26 for superdense coding. Reproduce the four measurement branches before looking at the explanation. The later CHSH section is optional review/extension.

<a id="v22"></a>
### V22: John Watrous / Qiskit — Grover’s Algorithm, Lesson08

[John Watrous / Qiskit — Grover’s Algorithm, Lesson08](https://www.youtube.com/watch?v=hnpjC8WQVrQ)

Watch the oracle, diffusion, and rotation analyses. Pause to work N=4,M=1 and predict what a second iteration will do. Compare query counts with full gate costs.

<a id="v23"></a>
### V23: John Preskill — Quantum Computation, lecture17: quantum simulation

[John Preskill — Quantum Computation, lecture17: quantum simulation](https://www.youtube.com/playlist?list=PL0ojjrEqIyPy-1RRD8cTD_lF1hflo89Iu)

Select lecture17 in the official2020 course playlist and use the linked lecture17 slides. Concentrate on product formulas, accumulated error, and the state-preparation qualification.

<a id="algorithms-r7"></a>
### ALGORITHMS-R7: Preskill lecture-note index

[Preskill lecture-note index](https://preskill.caltech.edu/ph229/)

Read the topic assigned by the module.

<a id="algorithms-r8"></a>
### ALGORITHMS-R8: IBM — Entanglement in action

[IBM — Entanglement in action](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/introduction)

Read the topic assigned by the module.

<a id="algorithms-r9"></a>
### ALGORITHMS-R9: IBM — Fundamentals of Quantum Algorithms

[IBM — Fundamentals of Quantum Algorithms](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms)

Read the topic assigned by the module.

<a id="algorithms-r10"></a>
### ALGORITHMS-R10: IBM — Grover’s algorithm

[IBM — Grover’s algorithm](https://quantum.cloud.ibm.com/learning/en/modules/computer-science/grovers)

Read the topic assigned by the module.

<a id="algorithms-r11"></a>
### ALGORITHMS-R11: IBM — Quantum Fourier transform

[IBM — Quantum Fourier transform](https://eu-de.quantum.cloud.ibm.com/learning/en/modules/computer-science/qft)

Read the topic assigned by the module.

<a id="algorithms-r12"></a>
### ALGORITHMS-R12: IBM — Phase-estimation procedure

[IBM — Phase-estimation procedure](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/phase-estimation-procedure)

Read the topic assigned by the module.

<a id="algorithms-r13"></a>
### ALGORITHMS-R13: IBM — Shor’s algorithm

[IBM — Shor’s algorithm](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/shor-algorithm)

Read the topic assigned by the module.

<a id="algorithms-r14"></a>
### ALGORITHMS-R14: Preskill — Quantum algorithms notes

[Preskill — Quantum algorithms notes](https://www.preskill.caltech.edu/ph219/chap6_20_6A_2022.pdf)

Read the topic assigned by the module.

<a id="algorithms-r15"></a>
### ALGORITHMS-R15: Preskill — Lecture17 quantum-simulation slides

[Preskill — Lecture17 quantum-simulation slides](https://www.preskill.caltech.edu/ph219/Ph-CS-219A-Slides-2020/Ph-CS-219A-Lecture-17-Quantum-Simulation.pdf)

Read the topic assigned by the module.

<a id="v4"></a>
### V4: Density Matrices | Understanding Quantum Information & Computation | Lesson 09

[Density Matrices | Understanding Quantum Information & Computation | Lesson 09](https://www.youtube.com/watch?v=CeK9ry8G8HQ)

For module19 watch the density-matrix lesson and pause to derive the qubit mixture and partial trace. For20–21 revisit the density-operator and measurement portions as prerequisites, then use the module-specific channel/benchmarking readings. For24–25 this is a prerequisite review, not a lesson covering VQE, cryptography, or complexity; use those modules' dedicated readings and the VQE video below.

<a id="v5"></a>
### V5: Correcting Quantum Errors | Understanding Quantum Information & Computation | Lesson 13

[Correcting Quantum Errors | Understanding Quantum Information & Computation | Lesson 13](https://www.youtube.com/watch?v=OoQSdcKAIZc)

For22 derive a syndrome table before watching the explanation; for23 connect ideal correction to the extra demands of fault tolerance. In26 this is a resource-cost prerequisite review, not QSVT instruction; use the Simons QSVT recording below for the specialist topic.

<a id="vqe-extra"></a>
### VQE-extra: VQE: Finding Ground State Energy on a Real Quantum Computer

[VQE: Finding Ground State Energy on a Real Quantum Computer](https://www.youtube.com/watch?v=uOvITnNq9nk)

Watch after deriving the one-qubit energy landscape. Focus on the objective, ansatz, and measurements. SDK/hardware demonstrations are optional and APIs may differ from the recording; every required exercise uses NumPy locally.

<a id="qsvt-extra"></a>
### QSVT-extra: Quantum Singular Value Transformation and Its Algorithmic Applications

[Quantum Singular Value Transformation and Its Algorithmic Applications](https://www.youtube.com/watch?v=4DGNgayZPj8)

Advanced extension: watch the block-encoding/polynomial-transform overview after solving the scalar and diagonal examples. Full phase synthesis is outside this course's introductory module; do not treat necessary boundedness/parity checks as a complete realizability proof.

<a id="advanced-r5"></a>
### ADVANCED-R5: General formulation of quantum information

[General formulation of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information)

Read the topic assigned by the module.

<a id="advanced-r6"></a>
### ADVANCED-R6: Quantum channel basics

[Quantum channel basics](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/quantum-channels/quantum-channel-basics)

Read the topic assigned by the module.

<a id="advanced-r7"></a>
### ADVANCED-R7: John Preskill's quantum computation lecture notes

[John Preskill's quantum computation lecture notes](https://www.preskill.caltech.edu/ph229/)

Density operators, channels, error correction, fault tolerance, and information theory; follow topic/chapter links rather than assuming course-year syllabus equivalence.

<a id="advanced-r8"></a>
### ADVANCED-R8: Robust randomized benchmarking of quantum processes

[Robust randomized benchmarking of quantum processes](https://arxiv.org/abs/1009.3639)

Read the topic assigned by the module.

<a id="advanced-r9"></a>
### ADVANCED-R9: Correcting quantum errors

[Correcting quantum errors](https://quantum.cloud.ibm.com/learning/en/courses/foundations-of-quantum-error-correction/correcting-quantum-errors/introduction)

Read the topic assigned by the module.

<a id="advanced-r10"></a>
### ADVANCED-R10: Fault-tolerant quantum computation

[Fault-tolerant quantum computation](https://arxiv.org/abs/quant-ph/9712048)

Foundational concepts, not current hardware forecasts.

<a id="advanced-r11"></a>
### ADVANCED-R11: Variational Quantum Eigensolver

[Variational Quantum Eigensolver](https://quantum.cloud.ibm.com/learning/en/courses/quantum-diagonalization-algorithms/vqe)

Read the topic assigned by the module.

<a id="advanced-r12"></a>
### ADVANCED-R12: The Variational Quantum Eigensolver: a review of methods and best practices

[The Variational Quantum Eigensolver: a review of methods and best practices](https://arxiv.org/abs/2111.05176)

Read the topic assigned by the module.

<a id="advanced-r13"></a>
### ADVANCED-R13: Quantum Key Distribution

[Quantum Key Distribution](https://quantum.cloud.ibm.com/learning/en/modules/computer-science/quantum-key-distribution)

Ideal BB84 concepts; hardware execution optional. No claim that an intercept-resend exercise is a complete security proof.

<a id="advanced-r14"></a>
### ADVANCED-R14: Quantum Computing: Lecture Notes

[Quantum Computing: Lecture Notes](https://arxiv.org/abs/1907.09415)

Read the topic assigned by the module.

<a id="advanced-r15"></a>
### ADVANCED-R15: Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics

[Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics](https://arxiv.org/abs/1806.01838)

Definition and precise theorem conditions; advanced extension beyond the introductory exercises.

<a id="advanced-r16"></a>
### ADVANCED-R16: Lecture Notes on Quantum Algorithms for Scientific Computation

[Lecture Notes on Quantum Algorithms for Scientific Computation](https://arxiv.org/abs/2201.08309)

Block encoding, QSVT, linear systems, access/output assumptions.

