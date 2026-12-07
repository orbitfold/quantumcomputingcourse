"""Small dense reference simulator. q0 is the most significant qubit."""
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)

def ket(bits):
    if not bits or any(b not in '01' for b in bits):
        raise ValueError('bits must be a nonempty binary string')
    v = np.zeros(2**len(bits), dtype=complex)
    v[int(bits, 2)] = 1
    return v

def tensor(*operators):
    out = np.array([1], dtype=complex)
    for operator in operators:
        out = np.kron(out, operator)
    return out

def on_qubit(operator, q, n):
    if n < 1 or not 0 <= q < n or np.shape(operator) != (2, 2):
        raise ValueError('require a 2x2 operator and 0 <= q < n')
    return tensor(*(operator if j == q else I for j in range(n)))

def density(state):
    state = np.asarray(state, dtype=complex)
    if state.ndim != 1 or not np.isclose(np.vdot(state, state), 1):
        raise ValueError('state must be a normalized vector')
    return np.outer(state, state.conj())

def partial_trace(rho, keep, n):
    """Keep the named qubits in increasing index order; supports empty keep."""
    keep = list(keep)
    if keep != sorted(set(keep)) or any(q < 0 or q >= n for q in keep):
        raise ValueError('keep must be sorted unique qubit indices')
    if np.shape(rho) != (2**n, 2**n):
        raise ValueError('density matrix dimension does not match n')
    arr = np.asarray(rho).reshape([2] * (2*n))
    remaining = n
    for q in sorted(set(range(n)) - set(keep), reverse=True):
        arr = np.trace(arr, axis1=q, axis2=q+remaining)
        remaining -= 1
    return arr.reshape(2**len(keep), 2**len(keep))

def local_pauli_noise(rho, p, n):
    """Apply E_p=(1-p)rho+p/3 sum(P rho P), independently to every qubit."""
    if not 0 <= p <= 1:
        raise ValueError('p must lie in [0,1]')
    out = np.asarray(rho, dtype=complex).copy()
    for q in range(n):
        out = (1-p)*out + p/3 * sum(
            on_qubit(pauli,q,n) @ out @ on_qubit(pauli,q,n).conj().T
            for pauli in (X,Y,Z)
        )
    return out

def grover_operators(n, marked):
    if not 1 <= n <= 10 or not 0 <= marked < 2**n:
        raise ValueError('require 1 <= n <= 10 and a valid marked index')
    s = np.ones(2**n, dtype=complex)/np.sqrt(2**n)
    oracle = np.eye(2**n, dtype=complex)
    oracle[marked, marked] = -1
    diffuser = 2*np.outer(s,s.conj()) - np.eye(2**n)
    return s, oracle, diffuser

def grover_density(iterations, p=0, n=3, marked=5):
    if not isinstance(iterations, (int, np.integer)) or iterations < 0:
        raise ValueError('iterations must be a nonnegative integer')
    state, oracle, diffuser = grover_operators(n,marked)
    rho = density(state)
    unitary = diffuser @ oracle
    for _ in range(iterations):
        rho = unitary @ rho @ unitary.conj().T
        rho = local_pauli_noise(rho,p,n)
    return rho

def wilson_interval(successes, shots, z=1.96):
    if not 0 <= successes <= shots or shots <= 0:
        raise ValueError('require 0 <= successes <= positive shots')
    phat=successes/shots
    denom=1+z*z/shots
    center=(phat+z*z/(2*shots))/denom
    half=z*np.sqrt(phat*(1-phat)/shots+z*z/(4*shots*shots))/denom
    return float(center-half),float(center+half)
