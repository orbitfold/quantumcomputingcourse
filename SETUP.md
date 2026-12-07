# Python setup and reproducible experiments

Use Python 3.13 or newer with NumPy. The course's dense matrices are deliberately small: no GPU, SDK, quantum account, cloud credits, or external dataset is necessary. Python3.14 and NumPy2.5.5 were used for local validation; GitHub Actions uses Python3.13 with the same pinned NumPy version.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows activate with `.venv\Scripts\activate`. Put your own scripts in `work/` and run them from the course root. The optional helper functions are in `scripts/quantum_tools.py`; inspect their source after attempting the corresponding task yourself.

## Minimal NumPy vocabulary

```python
import numpy as np
psi = np.array([1, 1j], dtype=complex) / np.sqrt(2)
Z = np.diag([1, -1]).astype(complex)
assert np.isclose(np.vdot(psi, psi), 1)
probabilities = np.abs(psi)**2
expectation = np.vdot(psi, Z @ psi).real
rho = np.outer(psi, psi.conj())
assert np.allclose(rho, rho.conj().T)
assert np.linalg.eigvalsh(rho).min() >= -1e-10
rng = np.random.default_rng(365)
counts = rng.multinomial(1000, probabilities)
print(probabilities, expectation, counts)
```

Use `@` for matrix multiplication; `*` multiplies elementwise. `np.vdot` conjugates the first vector. `np.linalg.eigh` is for Hermitian matrices, with eigenvectors stored as columns. `np.kron` forms tensor products. To exponentiate a Hermitian matrix without SciPy, compute `(vectors * np.exp(-1j*time*eigenvalues)) @ vectors.conj().T` after `eigenvalues,vectors=np.linalg.eigh(matrix)`.

Keep exact probabilities separate from sampled frequencies. Use the exercise's declared seed, shot count, loop order, and random generator. A seed alone is insufficient if you change the number or order of draws. The pinned NumPy version supports replication of the reference results; a mathematically valid independent implementation may sample differently if its draw protocol differs.

## Numerical practice

Use complex arrays even when an initial state is real. Assert normalization, Hermiticity, trace, or unitarity where appropriate. Tiny negative eigenvalues near −1e-15 can be rounding error; large negative values are a bug. Do not silently normalize a wrong result to hide a nonunitary implementation. Compare analytic small cases before scaling up. State vectors need 2^n entries and dense density matrices need 4^n entries, so these teaching implementations are not scalable quantum simulators.

## Wilson interval used in exercise365

For k successes in N independent Bernoulli shots, set f=k/N and z=1.96. Define d=1+z²/N, c=(f+z²/(2N))/d, and h=z sqrt(f(1−f)/N+z²/(4N²))/d. Report [c−h,c+h]. It is a nominal95% interval with approximate finite-sample coverage. It quantifies shot noise under the fixed model, not uncertainty about real hardware or the truth of that model. Exact probabilities are known in the simulator.

## Rebuild or publish the website

Install Pandoc from [its official installation guide](https://pandoc.org/installing.html). Then use the commands in [README.md](README.md). Python and NumPy run the course checks; Pandoc converts Markdown to local HTML. The website needs no CDN, external font, or JavaScript framework. Open `website/dist/index.html` directly for reading, or serve a stable local address for consistent saved progress.

## Reference results

Run `python -m solutions.capstone_reference` only after your own capstone attempt. It regenerates `solutions/capstone_results.json`. The numerical audits in `content/foundations_checks.py`, `content/algorithms_checks.py`, and `content/advanced_checks.py` verify specified answer targets; they are validation aids, not a replacement for writing your own code and proofs.
