"""Independent numerical checks for modules 10–18.

Run from the course root: python content/algorithms_checks.py
Checks all 19 Python exercise specifications and selected nontrivial math targets.
This does not certify every prose argument or hardware implementation.
"""
import json
from pathlib import Path
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
zero=np.array([1,0],complex)
one=np.array([0,1],complex)
plus=(zero+one)/np.sqrt(2)
minus=(zero-one)/np.sqrt(2)
P0=np.diag([1,0]);P1=np.diag([0,1])
checked=[]
def check(label): checked.append(label)
def close(a,b): np.testing.assert_allclose(a,b,atol=1e-12,rtol=1e-12)
def kron_all(*operators):
    out=np.array([1],complex)
    for op in operators: out=np.kron(out,op)
    return out

def basis(n,index):
    out=np.zeros(n,complex);out[index]=1;return out

def fourier(n):
    return np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)

def cx(n,control,target):
    result=np.zeros((2**n,2**n),complex)
    for x in range(2**n):
        y=x^(1<<(n-1-target)) if x&(1<<(n-1-control)) else x
        result[y,x]=1
    return result

def evolve_pauli(P,t): return np.cos(t)*I-1j*np.sin(t)*P

# Module10, P tasks3 and8; additional exact identities.
for U in (X,Z,-I):
    controlled=np.kron(P0,I)+np.kron(P1,U)
    close(controlled.conj().T@controlled,np.eye(4))
close((np.kron(P0,I)-np.kron(P1,I))@np.kron(plus,zero),np.kron(minus,zero))
check('10.03 controlled gates')
CX=cx(2,0,1);CZ=np.diag([1,1,1,-1]);IH=np.kron(I,H)
close(IH@CZ@IH,CX)
psi=(basis(4,0)+1j*basis(4,2))/np.sqrt(2)
close(CX@psi,(basis(4,0)+1j*basis(4,3))/np.sqrt(2))
check('10.08 CZ compilation')
close(H@Z@H,X)
SWAP=CX@cx(2,1,0)@CX
close(SWAP,np.eye(4)[:,[0,2,1,3]])
T=np.diag([1,np.exp(1j*np.pi/4)])
Rz=lambda a: np.diag([np.exp(-1j*a/2),np.exp(1j*a/2)])
Ry=lambda a: np.array([[np.cos(a/2),-np.sin(a/2)],[np.sin(a/2),np.cos(a/2)]])
close(T,np.exp(1j*np.pi/8)*Rz(np.pi/4))
close(Rz(np.pi/2)@Ry(np.pi/3)@zero,np.exp(-1j*np.pi/4)*np.array([np.sqrt(3),1j])/2)

# Module11, P tasks4 and9; branch recovery and dense-coding signs.
bell=(basis(4,0)+basis(4,3))/np.sqrt(2)
inputs=[zero,one,plus,(zero+1j*one)/np.sqrt(2),np.array([np.sqrt(3),1j])/2]
for psi in inputs:
    after=(np.kron(H,np.eye(4))@cx(3,0,1)@np.kron(psi,bell)).reshape(4,2)
    for k,row in enumerate(after):
        close(np.vdot(row,row).real,0.25)
        corrected=np.linalg.matrix_power(Z,k//2)@np.linalg.matrix_power(X,k%2)@row*2
        close(abs(np.vdot(psi,corrected))**2,1)
check('11.04 all teleportation branches')
table=[]
for u in range(2):
    for v in range(2):
        encoded=np.kron(np.linalg.matrix_power(X,v)@np.linalg.matrix_power(Z,u),I)@bell
        decoded=np.kron(H,I)@CX@encoded
        probs=abs(decoded)**2
        close(probs,basis(4,2*u+v).real);table.append(probs)
close(table,np.eye(4));check('11.09 dense coding')
for psi in inputs:
    rho=np.outer(psi,psi.conj())
    close((rho+X@rho@X+Z@rho@Z+X@Z@rho@Z@X)/4,I/2)

# Module12, P tasks5 and11; exact exhaustive query cases.
H3=kron_all(H,H,H);counts={'constant':0,'balanced':0,'outside':0}
for mask in range(256):
    f=np.array([(mask>>x)&1 for x in range(8)])
    out=H3@((-1.)**f)/np.sqrt(8)
    weight=int(f.sum())
    close(abs(out[0])**2,(1-2*weight/8)**2)
    if weight in (0,8):counts['constant']+=1;close(abs(out[0])**2,1)
    elif weight==4:counts['balanced']+=1;close(abs(out[0])**2,0)
    else:counts['outside']+=1
assert counts=={'constant':2,'balanced':70,'outside':184}
check('12.05 all Deutsch–Jozsa tables')
H4=kron_all(H,H,H,H)
for secret in range(16):
    for b in (0,1):
        f=np.array([((secret&x).bit_count()%2)^b for x in range(16)])
        close(H4@((-1.)**f)/4,(-1)**b*basis(16,secret))
check('12.11 all affine oracles')

# Module13, P tasks5 and9; GF2 and sampling-rank calculations.
s=0b101
joint=np.zeros((8,8),complex)
for x in range(8):joint[x,min(x,x^s)]=1/np.sqrt(8)
output=H3@joint
close(np.sum(abs(output)**2,axis=1),[.25,0,.25,0,0,.25,0,.25])
check('13.05 Simon marginal')
def candidates(rows,n):
    return [s for s in range(1,2**n) if all((row&s).bit_count()%2==0 for row in rows)]
assert candidates([0b101,0b010],3)==[0b101]
assert candidates([0b101],3)==[0b010,0b101,0b111]
check('13.09 binary nullspace')
assert candidates([0b1001,0b0110,0b0011],4)==[15]
assert len(candidates([0b1100,0b0011,0b1111,0b1100],4))==3
legal=[0,2,5,7]
assert sum(a!=0 and b not in (0,a) for a in legal for b in legal)/16==3/8

# Module14, P tasks5 and8; known exact Grover targets.
N=8;uniform=np.ones(N)/np.sqrt(N);D=2*np.ones((N,N))/N-np.eye(N)
O=np.eye(N);O[5,5]=-1
state=uniform.astype(complex);observed=[]
for k in range(4):
    observed.append(abs(state[5])**2)
    close(observed[-1],np.sin((2*k+1)*np.arcsin(1/np.sqrt(8)))**2)
    state=D@O@state
close(observed,[1/8,25/32,121/128,169/512]);check('14.05 eight-item search')
f=np.array([int((x&4)!=0 and (x&2)==0) for x in range(8)])
state=D@np.diag((-1.)**f)@uniform
close(abs(state)**2,[0,0,0,0,.5,.5,0,0]);check('14.08 predicate search')
psi=np.array([.5,np.sqrt(3)/2]);reflection=2*np.outer(psi,psi)-I
close(reflection@np.diag([-1,1])@psi,zero)

# Module15, P tasks4 and8; factorization and approximation examples.
for N in (2,4,8):
    F=fourier(N)
    v=np.arange(1,N+1)+1j*np.arange(N,0,-1);v=v/np.linalg.norm(v)
    close(F.conj().T@F,np.eye(N))
    close(F@v,np.sqrt(N)*np.fft.ifft(v))
    close(F.conj().T@v,np.fft.fft(v)/np.sqrt(N))
check('15.04 FFT conventions')
F=fourier(8)
for a in (3,-3):
    ramp=np.exp(2j*np.pi*a*np.arange(8)/8)/np.sqrt(8)
    close(F.conj().T@ramp,basis(8,a%8))
check('15.08 phase-ramp recovery')
factors=[np.array([1,np.exp(2j*np.pi*5/d)])/np.sqrt(2) for d in (2,4,8)]
close(kron_all(*factors),F@basis(8,5))
close(F@(basis(8,0)+basis(8,4))/np.sqrt(2),np.array([.5,0,.5,0,.5,0,.5,0]))
close(fourier(4)@(basis(4,0)+basis(4,2))/np.sqrt(2),(basis(4,0)+basis(4,2))/np.sqrt(2))

# Module16, P tasks4 and6; exact and off-grid probabilities.
for m in range(1,5):
    M=2**m;F=fourier(M)
    for a in range(M):
        ramp=np.exp(2j*np.pi*a*np.arange(M)/M)/np.sqrt(M)
        close(F.conj().T@ramp,basis(M,a))
check('16.04 exact-grid phase estimation')
def phase_probabilities(phi,M):
    amplitude=np.array([np.mean(np.exp(2j*np.pi*np.arange(M)*(phi-y/M))) for y in range(M)])
    return abs(amplitude)**2
p=phase_probabilities(.3,16);close(p.sum(),1);assert np.argmax(p)==5
samples=np.random.default_rng(216).choice(16,size=10000,p=p)
freq=np.bincount(samples,minlength=16)/10000
tv=np.sum(abs(freq-p))/2
assert np.argmax(freq)==5
check('16.06 seeded off-grid shots')
close(phase_probabilities(1/3,4),np.array([1,3*(2+np.sqrt(3)),3,3*(2-np.sqrt(3))])/16)
assert 1-(15/16)**10<.5<=1-(15/16)**11

# Module17, P tasks5 and10; arithmetic reduction targets.
U=np.zeros((16,16),complex)
for y in range(15):U[(2*y)%15,y]=1
U[15,15]=1
close(U.conj().T@U,np.eye(16));close(np.linalg.matrix_power(U,4),np.eye(16))
assert [int(np.argmax(abs(np.linalg.matrix_power(U,k)@basis(16,1)))) for k in range(5)]==[1,2,4,8,1]
check('17.05 modular multiplication')
joint=np.stack([np.linalg.matrix_power(U,x)@basis(16,1)/np.sqrt(8) for x in range(8)])
close(np.sum(abs(fourier(8).conj().T@joint)**2,axis=1),[.25,0,.25,0,.25,0,.25,0])
check('17.10 order-finding QPE')
for j in range(4):
    u=sum(np.exp(-2j*np.pi*j*k/4)*basis(16,pow(2,k,15)) for k in range(4))/2
    close(U@u,np.exp(2j*np.pi*j/4)*u)
assert [pow(2,2**j,21) for j in range(5)]==[2,4,16,4,16]

# Module18, P tasks6,8,9; independent eigendecomposition reference.
Ham=X+Z
exact=lambda t:np.cos(np.sqrt(2)*t)*I-1j*np.sin(np.sqrt(2)*t)*Ham/np.sqrt(2)
E,V=np.linalg.eigh(Ham)
for t in (0,.2,.7,1):
    diagonalized=V@np.diag(np.exp(-1j*t*E))@V.conj().T
    close(exact(t),diagonalized);close(diagonalized.conj().T@diagonalized,I)
    close(abs((diagonalized@zero)[1])**2,np.sin(np.sqrt(2)*t)**2/2)
check('18.06 exact propagator')
first=[];second=[]
for r in (4,8,16,32):
    a=evolve_pauli(X,1/r);b=evolve_pauli(Z,1/r);ah=evolve_pauli(X,1/(2*r))
    u=np.linalg.matrix_power(a@b,r);s=np.linalg.matrix_power(ah@b@ah,r)
    close(u.conj().T@u,I);close(s.conj().T@s,I)
    first.append(float(np.linalg.norm(u-exact(1),2)))
    second.append(float(np.linalg.norm(s-exact(1),2)))
assert all(first[j]>first[j+1] for j in range(3))
assert all(second[j]>second[j+1] for j in range(3))
assert 1.99<first[-2]/first[-1]<2.01
assert 3.99<second[-2]/second[-1]<4.01
check('18.08 first-order convergence');check('18.09 second-order convergence')
close(X@Z-Z@X,-2j*Y)
close(exact(np.pi/(2*np.sqrt(2)))@zero,-1j*plus)

# Match test coverage to the authored P exercises.
modules=json.loads(Path(__file__).with_name('algorithms.json').read_text())
expected=[f'{m+10:02d}.{j+1:02d}' for m,module in enumerate(modules) for j,e in enumerate(module['exercises']) if e['mode']=='P']
assert [item.split()[0] for item in checked]==expected
report={'python_exercises_checked':len(checked),'checks':checked,
        'phase_sample_counts':np.bincount(samples,minlength=16).tolist(),
        'phase_total_variation':float(tv),'first_order_errors':first,'second_order_errors':second,
        'scope':'All 19 P tasks in modules10–18 plus selected nontrivial math targets. Prose and hardware claims are not fully certified.'}
print(json.dumps(report,indent=2))
