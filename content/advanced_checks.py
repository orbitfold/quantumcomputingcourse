"""Independent small-instance reference calculations for all 16 advanced Python tasks.
Run from any directory: python content/advanced_checks.py
Uses NumPy only. Assertions cover stated algebraic targets, not all written proofs.
"""
import itertools
import json
from pathlib import Path
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
zero=np.array([1,0],complex)
one=np.array([0,1],complex)
plus=(zero+one)/np.sqrt(2)
phi=np.array([1,0,0,1],complex)/np.sqrt(2)
def proj(v):return np.outer(v,v.conj())
def near(a,b,tol=1e-10):np.testing.assert_allclose(a,b,atol=tol,rtol=0)
def kron(*items):
    out=np.array([1],complex)
    for item in items:out=np.kron(out,item)
    return out

def valid_density(rho,tol=1e-10):
    rho=np.asarray(rho)
    if rho.ndim!=2 or rho.shape[0]!=rho.shape[1]:return False
    if not np.all(np.isfinite(rho)):return False
    return bool(np.allclose(rho,rho.conj().T,atol=tol,rtol=0) and abs(np.trace(rho)-1)<=tol and np.min(np.linalg.eigvalsh(rho))>=-tol)

def traces(rho):
    a=np.array([[sum(rho[2*i+b,2*j+b] for b in range(2)) for j in range(2)] for i in range(2)])
    b=np.array([[sum(rho[2*a+i,2*a+j] for a in range(2)) for j in range(2)] for i in range(2)])
    return a,b

def apply_channel(rho,ks):
    complete=sum((k.conj().T@k for k in ks),np.zeros_like(rho,dtype=complex))
    if not np.allclose(complete,np.eye(len(rho)),atol=1e-10,rtol=0):raise ValueError('incomplete Kraus set')
    return sum((k@rho@k.conj().T for k in ks),np.zeros_like(rho,dtype=complex))

def damping(g):return [np.diag([1,np.sqrt(1-g)]),np.array([[0,np.sqrt(g)],[0,0]])]
def entropy(rho):
    if not valid_density(rho):raise ValueError('invalid density operator')
    eig=np.maximum(np.linalg.eigvalsh(rho),0)
    positive=eig[eig>0]
    return float(-sum(positive*np.log2(positive)))

def exp_hermitian(h,t):
    w,v=np.linalg.eigh(h)
    return (v*np.exp(-1j*t*w))@v.conj().T

results={}
def record(module,pos,value):results[str((module-1)*14+pos)]=value

# Module19 P4/P8: validator and both partial traces.
checks=[valid_density(np.diag([.75,.25])),valid_density(np.array([[.5,.6],[.6,.5]])),valid_density(np.array([[1,1j],[0,0]]))]
assert checks==[True,False,False]
assert not valid_density(np.ones((2,3)))
record(19,4,checks)
for v,ea,eb in [(kron(zero,one),proj(zero),proj(one)),(phi,I/2,I/2)]:
    rho=proj(v);a,b=traces(rho);near(a,ea);near(b,eb)
    near(np.trace(rho@kron(Z,I)),np.trace(a@Z));near(np.trace(rho@kron(I,Z)),np.trace(b@Z))
record(19,8,{'product_Z':[1,-1],'Bell_Z':[0,0]})
near(np.linalg.eigvalsh(np.array([[.7,.1-.2j],[.1+.2j,.3]])),[.2,.8])
rho=np.array([[.7,.1-.2j],[.1+.2j,.3]])
near(np.trace(rho@rho),.68)
near(np.trace(proj(phi)@kron(X,X)),1)
near(np.trace(np.diag([.5,0,0,.5])@kron(X,X)),0)

# Module20 P4/P8: channels and correlated versus independent noise.
out=apply_channel(proj(plus),damping(.36));near(out,[[.68,.4],[.4,.32]])
for v in [zero,plus]:near(apply_channel(proj(v),[np.sqrt(.25)*p for p in (I,X,Y,Z)]),I/2)
try:apply_channel(proj(plus),damping(.36)[:1]);raise AssertionError('must reject incomplete channel')
except ValueError:pass
record(20,4,{'damping_output':out.real.tolist(),'complete_depolarization':'I/2'})
ks=[kron(a,b)/2 for a in [I,Z] for b in [I,Z]]
ind=apply_channel(proj(phi),ks)
corr=apply_channel(proj(phi),[kron(I,I)/np.sqrt(2),kron(Z,Z)/np.sqrt(2)])
near(ind,np.diag([.5,0,0,.5]));near(corr,proj(phi))
near(np.vdot(phi,ind@phi),.5);near(np.vdot(phi,corr@phi),1)
record(20,8,{'independent_fidelity':.5,'correlated_fidelity':1})
pt=proj(phi).reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
near(np.linalg.eigvalsh(pt),[-.5,.5,.5,.5])
near(apply_channel(apply_channel(proj(plus),damping(.2)),damping(.3)),apply_channel(proj(plus),damping(.44)))

# Module21 P4/P8: seeded tomography and readout inversion statistics.
r=np.array([.3,-.4,.5]);true=(I+sum(a*p for a,p in zip(r,[X,Y,Z])))/2
rng=np.random.default_rng(219);counts=rng.binomial(1000,(1+r)/2)
rhat=2*counts/1000-1;est=(I+sum(a*p for a,p in zip(rhat,[X,Y,Z])))/2
near(np.trace(est),1);near(est,est.conj().T)
near(np.linalg.eigvalsh(true),[(1-np.sqrt(.5))/2,(1+np.sqrt(.5))/2])
record(21,4,{'counts':counts.tolist(),'eigenvalues':np.linalg.eigvalsh(est).tolist(),'frobenius_error':float(np.linalg.norm(est-true))})
rng=np.random.default_rng(220);q0=rng.binomial(1000,.62,size=2000)/1000
raw=2*q0-1;corrected=2*(q0-.2)/.7-1
near(corrected,(raw-.1)/.7)
record(21,8,{'raw_mean':float(raw.mean()),'corrected_mean':float(corrected.mean()),'raw_sd':float(raw.std(ddof=1)),'corrected_sd':float(corrected.std(ddof=1)),'theoretical_raw_sd':float(2*np.sqrt(.62*.38/1000)),'theoretical_corrected_sd':float(2*np.sqrt(.62*.38/1000)/.7)})
near(np.linalg.eigvalsh(np.array([[.8,.1],[.1,.2]])),[(1-np.sqrt(.4))/2,(1+np.sqrt(.4))/2])
near((2*.62-1-.1)/.7,.2)

# Module22 P4/P8: correction and exhaustive error classification.
psi=np.zeros(8,complex);psi[0]=np.sqrt(3)/2;psi[7]=1j/2
s1=kron(Z,Z,I);s2=kron(I,Z,Z)
errors=[kron(I,I,I),kron(X,I,I),kron(I,X,I),kron(I,I,X)]
table={(1,1):errors[0],(-1,1):errors[1],(-1,-1):errors[2],(1,-1):errors[3]}
def syndrome(v):return tuple(int(round(np.vdot(v,s@v).real)) for s in [s1,s2])
fids=[]
for e in errors:
    noisy=e@psi;recovered=table[syndrome(noisy)]@noisy
    fid=abs(np.vdot(psi,recovered))**2;near(fid,1);fids.append(float(fid))
record(22,4,fids)
failure=0;p=.1
for bits in itertools.product([0,1],repeat=3):
    e=kron(*(X if b else I for b in bits));residual=table[syndrome(e@psi)]@e
    if sum(bits)<=1:near(residual,np.eye(8))
    else:near(residual,kron(X,X,X));failure+=p**sum(bits)*(1-p)**(3-sum(bits))
near(failure,.028);record(22,8,{'logical_X_failure':failure})
P=np.diag([1,0,0,0,0,0,0,1]);near(P@errors[1]@P,np.zeros((8,8)));near(P@errors[1].conj().T@errors[1]@P,P)
near(kron(X,X,X,X)@kron(Z,Z,Z,Z),kron(Z,Z,Z,Z)@kron(X,X,X,X))

# Module23 P5/P11: resource budget and finite-trial failure simulation.
rows=[]
for p in [.0005,.001,.002]:
    choices=[(d,.1*(p/.01)**((d+1)/2)) for d in range(3,32,2)]
    d,pl=next((d,pl) for d,pl in choices if 1e6*pl<=.01*(1+1e-12))
    rows.append({'physical_error':p,'distance':d,'patch_qubits':2*d*d-1,'logical_error':pl})
assert [r['distance'] for r in rows]==[11,13,21]
assert [r['patch_qubits'] for r in rows]==[241,337,881]
record(23,5,rows)
rng=np.random.default_rng(323);failure_counts=rng.binomial(1000,1e-4,size=10000)
observed=float(np.mean(failure_counts>=1));exact=1-(1-1e-4)**1000
record(23,11,{'fraction':observed,'MC_SE':float(np.sqrt(observed*(1-observed)/10000)),'exact':exact,'union_bound':.1})
near(35*(35*.01**3)**3,1.500625e-12)
cn=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
near(cn@kron(X,I)@cn,kron(X,X));near(cn@kron(I,Z)@cn,kron(Z,Z))

# Module24 P3/P8: VQE grid and QAOA convention.
h=Z+.5*X;theta=np.linspace(0,2*np.pi,10001,endpoint=False)
energies=np.cos(theta)+.5*np.sin(theta);best=int(np.argmin(energies));ground=np.linalg.eigvalsh(h)[0]
near(ground,-np.sqrt(1.25));assert energies[best]>=ground-1e-10
assert energies[best]-ground<6e-8
record(24,3,{'angle':float(theta[best]),'energy':float(energies[best]),'ground':float(ground),'error':float(energies[best]-ground)})
c=(np.eye(4)-kron(Z,Z))/2;b=kron(X,I)+kron(I,X);outcomes=[]
for beta,gamma in itertools.product([0,np.pi/8],[0,np.pi/2]):
    v=exp_hermitian(b,beta)@exp_hermitian(c,gamma)@kron(plus,plus)
    probability=abs(v)**2;cost=np.vdot(v,c@v).real;near(np.vdot(v,v),1)
    near(cost,1 if beta and gamma else .5)
    if beta and gamma:near(probability,[0,.5,.5,0])
    outcomes.append({'beta':float(beta),'gamma':float(gamma),'probabilities':probability.tolist(),'cost':float(cost)})
record(24,8,outcomes)
near((1-.6**2)/1000+.25*(1-.8**2)/1000,.00073)

# Module25 P5/P8: BB84 sample model and entropy boundaries.
rng=np.random.default_rng(351);n=100000
ab,aa,bb,ee,ef,bf=[rng.integers(0,2,size=n) for _ in range(6)]
ebit=np.where(aa==ee,ab,ef);bbit=np.where(bb==ee,ebit,bf);sift=aa==bb
q=float(np.mean(ab[sift]!=bbit[sift]));ns=int(sift.sum())
record(25,5,{'sifted':ns,'sift_fraction':ns/n,'sift_error':q,'SE':float(np.sqrt(q*(1-q)/ns))})
vals=[entropy(proj(phi)),entropy(traces(proj(phi))[0]),entropy(np.diag([.75,.25]))]
near(vals,[0,1,.8112781244591328])
try:entropy(np.diag([1.1,-.1]));raise AssertionError('must reject invalid state')
except ValueError:pass
record(25,8,vals)

# Module26 P3/P11: block encoding, postselection, and ideal Grover.
a=np.diag([.3,-.8]);b=np.diag(np.sqrt(1-np.array([.3,-.8])**2));u=np.block([[a,b],[b,-a]])
near(u.conj().T@u,np.eye(4));v=u@kron(zero,plus);kept=v[:2]
prob=float(np.vdot(kept,kept).real);near(prob,.365)
near(kept,a@plus);near(kept/np.sqrt(prob),np.array([.3,-.8])/np.sqrt(.73))
record(26,3,{'postselection_probability':prob,'conditional_state':(kept/np.sqrt(prob)).real.tolist()})
s=np.ones(8)/np.sqrt(8);o=np.eye(8);o[5,5]=-1;d=2*proj(s)-np.eye(8)
v=s.copy();probs=[]
for r in range(4):
    near(np.linalg.norm(v),1);p=float(abs(v[5])**2);probs.append(p)
    near(p,np.sin((2*r+1)*np.arcsin(1/np.sqrt(8)))**2)
    v=d@o@v
near(probs,[1/8,25/32,121/128,169/512]);record(26,11,probs)
near(np.sqrt((121/128)*(7/128)/4096),.003552644582728332)

bank=json.loads((Path(__file__).parent/'advanced.json').read_text())
expected={str((m-1)*14+j) for m,module in enumerate(bank,19) for j,e in enumerate(module['exercises'],1) if e['mode']=='P'}
assert set(results)==expected,(set(results)^expected)
print(json.dumps({'checked_P_exercises':len(results),'results':results},indent=2))
print('PASS: all16 advanced Python reference computations and additional analytic matrix checks. Written proofs and real hardware behavior are not certified by these tests.')
