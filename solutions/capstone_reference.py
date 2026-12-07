"""Run from the root: python -m solutions.capstone_reference.
Writes reference results only, never learner work. Read after your own attempt.
"""
from pathlib import Path
import json
import numpy as np
from scripts.quantum_tools import grover_density, wilson_interval

def main():
    rng=np.random.default_rng(365)
    results=[]
    for p in (0,.01,.03,.10):
        for r in range(4):
            rho=grover_density(r,p)
            assert np.allclose(rho,rho.conj().T)
            assert np.isclose(np.trace(rho),1)
            assert np.linalg.eigvalsh(rho).min()>-1e-12
            prob=float(rho[5,5].real)
            if p==0:
                assert np.isclose(prob,np.sin((2*r+1)*np.arcsin(1/np.sqrt(8)))**2)
            successes=int(rng.binomial(4096,prob))
            results.append(dict(p=p,iterations=r,exact_success=prob,shots=4096,
                successes=successes,frequency=successes/4096,
                wilson_95=wilson_interval(successes,4096)))
    target=Path(__file__).resolve().parent/'capstone_results.json'
    target.write_text(json.dumps(results,indent=2)+'\n')
    print('PASS: all 16 capstone configurations are physical; ideal results match the closed form.')
    print(json.dumps(results[:4],indent=2))

if __name__=='__main__': main()
