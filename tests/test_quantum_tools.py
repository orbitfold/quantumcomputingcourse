import unittest
import numpy as np
from scripts.quantum_tools import I,X,Y,Z,H,ket,tensor,on_qubit,density,partial_trace,local_pauli_noise,grover_density,wilson_interval

class SimulatorTests(unittest.TestCase):
    def test_big_endian_index_and_lift(self):
        np.testing.assert_allclose(on_qubit(X,0,3)@ket('000'),ket('100'))
        np.testing.assert_allclose(on_qubit(X,2,3)@ket('000'),ket('001'))
        self.assertEqual(np.argmax(ket('101')),5)

    def test_bell_reductions_and_trace(self):
        rho=density((ket('00')+ket('11'))/np.sqrt(2))
        np.testing.assert_allclose(partial_trace(rho,[0],2),I/2)
        np.testing.assert_allclose(partial_trace(rho,[1],2),I/2)
        np.testing.assert_allclose(partial_trace(rho,[],2),[[1]])
        # Asymmetric three-qubit state detects index-order mistakes.
        product=density(tensor(ket('1'),(ket('0')+1j*ket('1'))/np.sqrt(2),ket('0')))
        np.testing.assert_allclose(partial_trace(product,[0,2],3),density(ket('10')))

    def test_noise_convention(self):
        rho=density(ket('0'))
        p=.3
        np.testing.assert_allclose(local_pauli_noise(rho,p,1),np.diag([.8,.2]))
        np.testing.assert_allclose(local_pauli_noise(rho,.75,1),I/2)
        np.testing.assert_allclose(local_pauli_noise(I/2,.27,1),I/2)
        with self.assertRaises(ValueError): local_pauli_noise(rho,-.1,1)

    def test_grover_against_independent_analytic_values(self):
        for r,target in enumerate([1/8,25/32,121/128,169/512]):
            rho=grover_density(r)
            self.assertAlmostEqual(rho[5,5].real,target)
            self.assertAlmostEqual(np.trace(rho@rho).real,1)
        # Full one-qubit depolarization on all qubits gives maximally mixed.
        np.testing.assert_allclose(grover_density(1,.75),np.eye(8)/8,atol=1e-12)
        for p in (0,.01,.03,.1):
            for r in range(4):
                rho=grover_density(r,p)
                self.assertAlmostEqual(np.trace(rho).real,1)
                self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(),-1e-12)

    def test_local_noise_matches_independent_tensor_kraus_sum(self):
        # Compare sequential local channels with all 4^3 joint Pauli branches.
        from itertools import product
        p=.03
        state=np.array([1,1j,2,-1,0,1,-1j,2j],dtype=complex)
        state/=np.linalg.norm(state)
        rho=np.outer(state,state.conj())
        weights=[1-p,p/3,p/3,p/3]
        paulis=[I,X,Y,Z]
        expected=np.zeros((8,8),dtype=complex)
        for a,b,c in product(range(4),repeat=3):
            operator=np.kron(np.kron(paulis[a],paulis[b]),paulis[c])
            expected+=weights[a]*weights[b]*weights[c]*(operator@rho@operator.conj().T)
        np.testing.assert_allclose(local_pauli_noise(rho,p,3),expected,atol=1e-12)

    def test_wilson_endpoints(self):
        lo,hi=wilson_interval(0,100)
        self.assertAlmostEqual(lo,0)
        self.assertAlmostEqual(hi,1.96**2/(100+1.96**2))
        lo,hi=wilson_interval(100,100)
        self.assertAlmostEqual(hi,1)
        self.assertGreater(lo,.96)

if __name__=='__main__': unittest.main()
