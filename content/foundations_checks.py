"""Independent numerical reference checks for foundation exercises 001–126.

Run after attempting the exercises. Numerical checks do not certify every proof.
The hand-derived expected values are encoded separately from the calculations.
"""
from pathlib import Path
import json
import numpy as np


def run():
    verified = set()
    sampled = {}
    def eq(a,b):
        return np.allclose(a,b,atol=1e-12,rtol=0)
    def check(eid,condition):
        assert condition, f'Foundation exercise {eid:03d}'
        verified.add(eid)
    def norm2(v): return float(np.vdot(v,v).real)
    I=np.eye(2,dtype=complex)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex)
    Z=np.diag([1,-1]).astype(complex)
    H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
    S=np.diag([1,1j])
    T=np.diag([1,np.exp(1j*np.pi/4)])
    e0=np.array([1,0],complex);e1=np.array([0,1],complex)
    plus=(e0+e1)/np.sqrt(2);minus=(e0-e1)/np.sqrt(2)
    yi=(e0+1j*e1)/np.sqrt(2);ymi=(e0-1j*e1)/np.sqrt(2)
    # Module 1: independent complex arithmetic and probability targets.
    z=3-4j
    check(1,eq([z.conjugate(),z*z,abs(z)**2],[3+4j,-7-24j,25]))
    check(2,eq((1+2j)/(2-1j),1j))
    check(3,eq(np.exp(1j*np.pi/3),.5+1j*np.sqrt(3)/2) and eq(np.exp(1j*np.pi/3)*np.exp(-1j*np.pi/3),1))
    check(4,eq([abs(.5-.5)**2,.5**2+(-.5)**2,abs(.5+.5j)**2],[0,.5,.5]))
    p=np.array([2,3,5])/10
    check(5,eq(p,[.2,.3,.5]) and eq(p[[0,2]].sum(),.7))
    check(6,eq(z*z.conjugate(),25) and eq(abs(z)**2,25) and eq(abs(np.exp(.37j)),1))
    table=np.array([[.1,.2],[.3,.4]])
    check(8,eq(table[1].sum(),.7) and eq(table[1,1]/table[1].sum(),4/7) and not eq(table[1,1],table[1].sum()*table[:,1].sum()))
    mean=.75-.25
    check(9,eq([mean,1,1-mean**2],[.5,1,.75]))
    def valid_probabilities(values):
        p=np.asarray(values,dtype=float)
        return bool(p.ndim==1 and p.size>0 and np.all(np.isfinite(p)) and np.all(p>=0) and np.isclose(p.sum(),1,atol=1e-12,rtol=0))
    check(10,[valid_probabilities(p) for p in ([.2,.8],[-.1,1.1],[.2,.7],[],[np.nan,1])]==[True,False,False,False,False])
    check(11,eq([np.sqrt(.25*.75/100),np.sqrt(.25*.75/1600)],[np.sqrt(3)/40,np.sqrt(3)/160]))
    draws=np.random.default_rng(101).binomial(1,.25,size=10000)
    sampled['012']={'fraction_one':float(draws.mean()),'predicted_standard_deviation':float(np.sqrt(.25*.75/10000))}
    check(12,draws.shape==(10000,) and set(np.unique(draws))<={0,1} and eq(sampled['012']['predicted_standard_deviation'],np.sqrt(3)/400))
    check(14,eq([abs((1+1j)/2)**2,.25-.75],[.5,-.5]) and eq(np.array([1,3])/4,[.25,.75]))
    # Module 2: vector identities compared to independently derived coordinates.
    check(15,eq(norm2([2,1j,-1]),6))
    v=np.array([1,1+1j])/np.sqrt(3)
    check(16,eq(abs(v)**2,[1/3,2/3]) and eq(norm2(v),1))
    check(17,eq(np.vdot(yi,[1j,1]/np.sqrt(2)),0))
    check(18,eq(np.column_stack([plus,minus]).conj().T@np.column_stack([plus,minus]),I) and eq((plus+minus)/np.sqrt(2),e0))
    def normalize(v):
        v=np.asarray(v,dtype=complex)
        if v.ndim!=1 or v.size==0 or not np.all(np.isfinite(v)):
            raise ValueError('Require a finite, nonempty vector')
        n=np.linalg.norm(v)
        if n==0:raise ValueError('Cannot normalize zero')
        return v/n
    rejected=False
    try:normalize([0,0])
    except ValueError:rejected=True
    check(19,eq(normalize([1,1j]),yi) and eq(normalize([3,4]),[.6,.8]) and rejected)
    v=np.array([2,0]);c=np.vdot(plus,v);pr=c*plus;r=v-pr
    check(20,eq(c,np.sqrt(2)) and eq(pr,[1,1]) and eq(r,[1,-1]) and eq(np.vdot(plus,r),0))
    v=np.array([np.sqrt(3)/2,.5]);coeff=H@v
    check(22,eq(coeff,[(np.sqrt(3)+1)/(2*np.sqrt(2)),(np.sqrt(3)-1)/(2*np.sqrt(2))]) and eq(abs(coeff)**2,[(2+np.sqrt(3))/4,(2-np.sqrt(3))/4]))
    check(24,eq(np.vdot(yi,yi),1) and eq(np.outer(yi,yi.conj()),np.array([[1,-1j],[1j,1]])/2))
    v=np.array([2,1]);c=np.vdot(yi,v);pr=c*yi;r=v-pr
    check(25,eq(c,(2-1j)/np.sqrt(2)) and eq(pr,[1-.5j,.5+1j]) and eq(r,[1+.5j,.5-1j]) and eq(np.vdot(yi,r),0) and eq([norm2(pr),norm2(r),norm2(v)],[2.5,2.5,5]))
    u=np.array([1,2j])/np.sqrt(5);v=np.exp(1j*np.pi/3)*u
    check(26,eq(np.vdot(u,v),np.exp(1j*np.pi/3)) and eq(abs(np.vdot(u,v))**2,1) and eq(norm2(u-v),1))
    B=np.column_stack([yi,ymi]);bad=np.column_stack([yi,yi])
    check(27,eq(B.conj().T@B,I) and eq(bad.conj().T@bad,np.ones((2,2))))
    coeff=H@yi
    check(28,eq(coeff,[(1+1j)/2,(1-1j)/2]) and eq(H@coeff,yi) and eq(abs(coeff)**2,[.5,.5]))
    # Module 3.
    A=np.array([[0,1],[1j,0]])
    check(29,eq(A@np.array([2,3]),[3,2j]))
    check(30,eq(Z@X@[1,2],[2,-1]) and eq(X@Z@[1,2],[-2,1]))
    A=np.array([[1,1],[0,0]])/np.sqrt(2)
    check(31,eq(A.conj().T@A,np.ones((2,2))/2))
    check(32,eq(H@H,I) and eq(H.conj().T@H,I))
    def is_unitary(U):
        U=np.asarray(U,dtype=complex)
        return bool(U.ndim==2 and U.shape[0]==U.shape[1] and np.allclose(U.conj().T@U,np.eye(U.shape[0]),atol=1e-12,rtol=0))
    check(33,[is_unitary(U) for U in (X,S,np.diag([1,2]),np.zeros((2,3)))]==[True,True,False,False])
    check(34,eq(X@plus,plus) and eq(X@minus,-minus) and eq(np.vdot(plus,minus),0))
    P=np.outer(plus,plus)
    check(36,eq(P@P,P) and eq(P@plus,plus) and eq(P@minus,[0,0]) and not is_unitary(P))
    check(38,eq(H.conj().T@Z@H,X))
    A=np.array([[2,1j],[-1j,2]]);values,V=np.linalg.eigh(A)
    check(39,eq(values,[1,3]) and eq(V@np.diag(values)@V.conj().T,A) and all(eq(A@V[:,j],values[j]*V[:,j]) for j in range(2)))
    U=np.diag([np.exp(1j*np.pi/4),np.exp(-1j*np.pi/3)])
    check(40,eq(U.conj().T@U,I) and not eq(U.T,U.conj().T))
    check(41,all(eq(H@X@H@e,Z@e) for e in (e0,e1)) and eq(H@X@H,Z))
    check(42,eq([norm2(np.diag([1,0])@plus),norm2(S@plus)],[.5,1]))
    # Module 4.
    check(43,[int(s,2) for s in ('001','101','110')]==[1,5,6] and format(3,'03b')=='011')
    cnot_map=lambda j:2*(j//2)+((j//2)^(j%2))
    check(45,[cnot_map(j) for j in range(4)]==[0,1,3,2] and all(cnot_map(cnot_map(j))==j for j in range(4)))
    def toffoli(x):
        a=(x>>2)&1;b=(x>>1)&1;c=x&1
        return 4*a+2*b+(c^(a*b))
    check(46,[(j,toffoli(j)) for j in range(8) if toffoli(j)!=j]==[(6,7),(7,6)])
    outputs=[toffoli(j) for j in range(8)]
    check(47,outputs==[0,1,2,3,4,5,7,6] and len(set(outputs))==8 and all(toffoli(toffoli(j))==j for j in range(8)))
    entropy=lambda p:float(-sum(x*np.log2(x) for x in p if x>0))
    check(48,eq(entropy([.25,.75]),2-.75*np.log2(3)) and eq(entropy([.25,.75]),entropy([.75,.25])))
    C=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
    check(51,all(np.argmax(C[:,j])==cnot_map(j) for j in range(4)))
    def perm_matrix(mapping):
        if sorted(mapping)!=list(range(len(mapping))):raise ValueError('Not a permutation')
        out=np.zeros((len(mapping),len(mapping)),complex)
        out[mapping,np.arange(len(mapping))]=1
        return out
    P=perm_matrix([0,1,3,2]);rejected=False
    try:perm_matrix([0,0,2,3])
    except ValueError:rejected=True
    check(52,eq(P,C) and is_unitary(P) and rejected)
    a,b,w,y=1,1,0,0;history=[]
    w^=a*b;history.append((a,b,w,y));y^=w;history.append((a,b,w,y));w^=a*b;history.append((a,b,w,y))
    check(53,history==[(1,1,1,0),(1,1,1,1),(1,1,0,1)])
    p=np.array([.1,.2,.3,.4]);q=np.empty(4);q[[0,1,3,2]]=p
    check(55,eq(q,[.1,.2,.4,.3]) and eq(entropy(p),entropy(q)) and abs(entropy(p)-1.846439344671)<1e-12)
    # Module 5.
    check(57,eq([norm2(v) for v in (e0,plus,[.5,.5],1j*e1)],[1,1,.5,1]))
    psi=np.array([np.sqrt(3),1j])/2
    check(58,eq(abs(psi)**2,[.75,.25]))
    def bloch(psi):
        psi=np.asarray(psi,complex)
        if psi.shape!=(2,) or not eq(norm2(psi),1):raise ValueError('Require a normalized qubit')
        a,b=psi;cross=np.conj(a)*b
        return np.array([2*cross.real,2*cross.imag,abs(a)**2-abs(b)**2])
    check(60,eq(bloch(psi),[0,np.sqrt(3)/2,.5]))
    check(61,all(eq(bloch(v),r) and eq(np.dot(bloch(v),bloch(v)),1) for v,r in ((e0,[0,0,1]),(plus,[1,0,0]),(yi,[0,1,0]))))
    check(62,all(eq(bloch(v),r) for v,r in zip((e0,e1,plus,minus,yi,ymi),([0,0,1],[0,0,-1],[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]))))
    v=np.array([np.cos(np.pi/6),np.sin(np.pi/6)])
    check(64,eq(abs(np.vdot(e0,v))**2,.75) and eq(np.arccos(np.dot(bloch(e0),bloch(v))),np.pi/3))
    check(66,eq(np.array([np.cos(np.pi/4),np.exp(1j*3*np.pi/2)*np.sin(np.pi/4)]),ymi) and eq(bloch(ymi),[0,-1,0]))
    same=lambda u,v:bool(np.isclose(abs(np.vdot(u,v))**2,1,atol=1e-12,rtol=0))
    check(67,same(yi,np.exp(.7j)*yi) and not same(yi,ymi) and not np.allclose(yi,np.exp(.7j)*yi))
    v=normalize([2,2*np.exp(1j*np.pi/4)])
    check(68,eq(bloch(v),[1/np.sqrt(2),1/np.sqrt(2),0]))
    states=[np.array([1,np.exp(1j*phi)])/np.sqrt(2) for phi in (0,np.pi/2,np.pi,3*np.pi/2)]
    check(69,all(eq(abs(v)**2,[.5,.5]) for v in states) and eq([bloch(v) for v in states],[[1,0,0],[0,1,0],[-1,0,0],[0,-1,0]]))
    check(70,eq(normalize([np.sqrt(3),1j]),psi) and eq(bloch(psi),[0,np.sqrt(3)/2,.5]) and same(psi,-1j*psi))
    # Module 6.
    check(71,eq(abs(psi)**2,[.75,.25]) and eq(normalize([0,psi[1]]),1j*e1))
    v=np.array([np.sqrt(3),1])/2
    check(72,eq(abs(H@v)**2,[(2+np.sqrt(3))/4,(2-np.sqrt(3))/4]))
    Ybasis=np.column_stack([yi,ymi])
    check(73,eq(abs(Ybasis.conj().T@yi)**2,[1,0]) and eq(abs(yi)**2,[.5,.5]))
    def probabilities(psi,B):
        if not is_unitary(B) or not eq(norm2(psi),1):raise ValueError('Invalid state or basis')
        return abs(B.conj().T@psi)**2
    check(75,eq(probabilities(e0,I),[1,0]) and eq(probabilities(e0,H),[.5,.5]))
    joint=np.diag(abs(plus)**2)
    check(76,eq(joint,[[.5,0],[0,.5]]))
    check(78,eq(np.array([[.5*abs(np.vdot(e,v))**2 for e in (e0,e1)] for v in (plus,minus)]),np.full((2,2),.25)))
    check(79,eq(H@yi,[(1+1j)/2,(1-1j)/2]) and eq(abs(H@yi)**2,[.5,.5]))
    draws=np.random.default_rng(606).choice(2,size=20000,p=[.75,.25]);scores=1-2*draws
    sampled['080']={'fraction_one':float(draws.mean()),'sign_mean':float(scores.mean()),'predicted_standard_deviation':float(np.sqrt(.75/20000))}
    check(80,set(np.unique(scores))<={-1,1} and eq(scores.mean(),1-2*draws.mean()) and eq(np.sqrt(.75/20000),np.sqrt(3/80000)))
    check(81,eq(1/np.sqrt(2500),.02))
    joint=[]
    for b in (plus,minus):
        branch=np.outer(b,b.conj())@e0;p1=norm2(branch);conditional=branch/np.sqrt(p1)
        joint.append(p1*abs(conditional)**2)
    check(83,eq(joint,np.full((2,2),.25)) and eq(np.sum(joint),1))
    check(84,eq([np.vdot(psi,Z@psi),np.vdot(psi,Y@psi)],[.5,np.sqrt(3)/2]) and eq(probabilities(psi,Ybasis),[(2+np.sqrt(3))/4,(2-np.sqrt(3))/4]) and eq(np.sqrt(.75/300),.05))
    # Module 7.
    check(85,eq(X@e0,e1) and eq(X@e1,e0) and eq(Y@e0,1j*e1) and eq(Y@e1,-1j*e0) and eq(Z@e0,e0) and eq(Z@e1,-e1))
    check(86,eq(H@plus,e0) and eq(H@minus,e1))
    check(87,eq(S@S,Z) and eq(np.linalg.matrix_power(S,4),I) and eq(T@T,S) and eq(np.linalg.matrix_power(T,8),I))
    check(88,eq(H@e0,plus) and eq(Z@H@e0,minus) and eq(H@Z@H@e0,e1))
    def apply_gates(psi,gates):
        for U in gates:
            psi=U@psi
            assert eq(norm2(psi),1)
        return psi
    check(89,eq(apply_gates(e0,[H,Z,H]),e1) and eq(apply_gates(e0,[H,S,H]),[(1+1j)/2,(1-1j)/2]))
    def Ry(theta):
        c=np.cos(theta/2);s=np.sin(theta/2)
        return np.array([[c,-s],[s,c]],complex)
    def Rz(theta):return np.diag([np.exp(-1j*theta/2),np.exp(1j*theta/2)])
    check(90,eq(Ry(np.pi/3)@e0,[np.sqrt(3)/2,.5]) and eq(abs(Ry(np.pi/3)@e0)**2,[.75,.25]))
    check(93,eq(Ry(np.pi/2)@H@e0,e1) and eq(H@Ry(np.pi/2)@e0,e0))
    for phi in np.linspace(0,2*np.pi,17):
        out=H@np.diag([1,np.exp(1j*phi)])@H@e0
        assert eq(abs(out)**2,[np.cos(phi/2)**2,np.sin(phi/2)**2])
    check(95,True)
    check(96,eq(Rz(np.pi/2)@Ry(np.pi/3)@e0,np.exp(-1j*np.pi/4)*psi))
    U=T@S@H;u=np.array([1,2j])/np.sqrt(5)
    check(97,is_unitary(U) and eq(U.conj().T@U@u,u) and all(eq(U.conj().T@U@e,e) for e in (e0,e1)))
    out=H@np.diag([1,np.exp(1j*np.pi/3)])@H@e0
    check(98,eq(abs(out)**2,[.75,.25]) and eq(np.vdot(out,Z@out),.5))
    # Module 8.
    basis=np.eye(4,dtype=complex)
    check(99,eq(np.kron(e0,e1),basis[:,1]) and eq(np.kron(e1,e0),basis[:,2]))
    check(100,eq(np.kron(plus,yi),[.5,.5j,.5,.5j]) and eq(abs(np.kron(plus,yi))**2,[.25]*4))
    check(101,eq(np.kron(X,I)@basis[:,1],basis[:,3]) and eq(np.kron(I,X)@basis[:,1],basis[:,0]))
    check(102,[int(s,2) for s in ('100','010','001')]==[4,2,1] and np.argmax(np.kron(np.kron(I,X),I)@np.eye(8)[:,0])==2)
    u=np.array([1,2j])/np.sqrt(5);v=np.array([np.sqrt(3),1])/2
    left=np.kron(H,S)@np.kron(u,v);right=np.kron(H@u,S@v)
    check(103,eq(left,right) and eq(norm2(left),1))
    state=np.array([1,np.sqrt(2),np.sqrt(3),2])/np.sqrt(10);table=(abs(state)**2).reshape(2,2)
    check(104,eq(table.ravel(),[.1,.2,.3,.4]) and eq(table.sum(axis=1),[.3,.7]) and eq(table.sum(axis=0),[.4,.6]))
    check(105,eq(np.kron(plus,e1),[0,1/np.sqrt(2),0,1/np.sqrt(2)]) and eq(np.kron(X,I)@np.kron(plus,e1),np.kron(plus,e1)))
    rows=state.reshape(2,2)
    check(106,eq([norm2(rows[0]),norm2(rows[1])],[.3,.7]) and eq(normalize(rows[0]),[1/np.sqrt(3),np.sqrt(2/3)]) and eq(normalize(rows[1]),[np.sqrt(3/7),2/np.sqrt(7)]))
    reverse_map=lambda j:2*((j//2)^(j%2))+j%2
    check(107,[cnot_map(j) for j in range(4)]==[0,1,3,2] and [reverse_map(j) for j in range(4)]==[0,3,2,1])
    built=np.zeros((4,4),complex)
    for a in range(2):
        for b in range(2):built[2*a+(a^b),2*a+b]=1
    check(108,is_unitary(built) and eq(built@built,np.eye(4)) and eq(built@(basis[:,0]+basis[:,2])/np.sqrt(2),(basis[:,0]+basis[:,3])/np.sqrt(2)))
    swap=perm_matrix([0,2,1,3]);v=np.array([1,1j,2,2j])/np.sqrt(10)
    check(109,eq(swap@v,np.array([1,2,1j,2j])/np.sqrt(10)) and eq(v,np.kron([1,2],[1,1j])/np.sqrt(10)))
    check(110,16*2**20/2**30==1/64 and 16*2**30/2**30==16)
    check(111,eq(table.sum(axis=1),[.3,.7]) and eq(table.sum(axis=0),[.4,.6]) and not eq(abs(rows[0].sum())**2,.3))
    out=C@np.kron(H,I)@basis[:,1]
    check(112,eq(out,(basis[:,1]+basis[:,2])/np.sqrt(2)) and eq(abs(out)**2,[0,.5,.5,0]))
    # Module 9: entanglement calculations plus operational classical-mixture contrast.
    phi_plus=(basis[:,0]+basis[:,3])/np.sqrt(2);phi_minus=(basis[:,0]-basis[:,3])/np.sqrt(2)
    psi_plus=(basis[:,1]+basis[:,2])/np.sqrt(2);psi_minus=(basis[:,1]-basis[:,2])/np.sqrt(2)
    bells=(phi_plus,phi_minus,psi_plus,psi_minus)
    check(113,eq(C@np.kron(H,I)@basis[:,0],phi_plus) and eq(abs(phi_plus)**2,[.5,0,0,.5]))
    bellmatrix=np.column_stack(bells)
    check(115,eq(bellmatrix.conj().T@bellmatrix,np.eye(4)))
    product=np.ones(4)/2;t=np.array([1,1j,2,2j])/np.sqrt(10)
    check(116,eq([np.linalg.det(v.reshape(2,2)) for v in (product,phi_plus,t)],[0,.5,0]) and eq(t,np.kron([1,2],[1,1j])/np.sqrt(10)))
    B=C@np.kron(H,I);expected=np.column_stack([phi_plus,psi_plus,phi_minus,psi_minus])
    check(117,eq(B,expected) and is_unitary(B) and all(eq(B.conj().T@expected[:,j],basis[:,j]) for j in range(4)))
    rows=psi_minus.reshape(2,2)
    check(118,eq([norm2(r) for r in rows],[.5,.5]) and eq(normalize(rows[0]),e1) and eq(normalize(rows[1]),-e0))
    check(120,eq(np.kron(H,H)@phi_plus,phi_plus) and eq(abs(np.kron(H,H)@phi_plus)**2,[.5,0,0,.5]))
    mix_probs=(abs(np.kron(H,H)@basis[:,0])**2+abs(np.kron(H,H)@basis[:,3])**2)/2
    signs=np.array([1,-1,-1,1])
    check(121,eq(mix_probs,[.25]*4) and eq(mix_probs@signs,0) and eq(abs(np.kron(H,H)@phi_plus)**2@signs,1))
    correlations=np.array([[np.vdot(v,np.kron(Z,Z)@v),np.vdot(v,np.kron(X,X)@v)] for v in bells])
    check(123,eq(correlations,[[1,1],[1,-1],[-1,1],[-1,-1]]) and np.max(abs(correlations.imag))<1e-12)
    theta=np.pi/6;state=np.cos(theta)*basis[:,0]+np.sin(theta)*basis[:,3]
    check(124,eq(np.linalg.det(state.reshape(2,2)),np.sqrt(3)/4) and eq(abs(state)**2,[.75,0,0,.25]))
    marginals=[]
    for remote_basis in (I,H):
        local_probs=np.zeros(2)
        branch_probs=[]
        for k in range(2):
            b=remote_basis[:,k];branch=b.conj()@phi_plus.reshape(2,2)
            probability=norm2(branch);branch_probs.append(probability)
            local_probs+=probability*abs(branch/np.sqrt(probability))**2
        assert eq(branch_probs,[.5,.5]);marginals.append(local_probs)
    check(125,eq(marginals,[[.5,.5],[.5,.5]]))
    final=np.kron(I,Z)@C@np.kron(H,I)@basis[:,0]
    check(126,eq(final,phi_minus) and eq(abs(final)**2,[.5,0,0,.5]) and eq(np.vdot(final,np.kron(X,X)@final),-1))
    modules=json.loads((Path(__file__).parent/'foundations.json').read_text())
    python_ids={14*m+i+1 for m,module in enumerate(modules) for i,e in enumerate(module['exercises']) if e['mode']=='P'}
    assert python_ids<=verified,python_ids-verified
    return {'numerically_checked_exercises':sorted(verified),'count':len(verified),'python_count':len(python_ids),'stochastic_results':sampled,'limitation':'Numerical assertions cover listed calculations; they do not mechanically certify the remaining written proofs, interpretations, or external video playback.'}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
