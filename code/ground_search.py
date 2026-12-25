"""Цепочки разрешений с основанием (r -> p, r -> q) на битовых масках:
состояние графа, один шаг, воспроизведение контролей, траектории и случайный поиск. Только стандартная библиотека."""
import sys, json, random, itertools, argparse
import controls as ctl

def closure(E,n,removed=-1):
    R=[0]*n
    for a,b in E:
        if a!=removed and b!=removed: R[a]|=1<<b
    for k in range(n):
        for a in range(n):
            if R[a]>>k&1: R[a]|=R[k]
    return R

def state(E,n):
    R=closure(E,n); A={}
    for p in range(n):
        S=closure(E,n,p)
        A[p]={x for x in range(n) if x!=p and (R[x]&~S[x]&~(1<<p)&~(1<<x))}
    I=[p for p in range(n) if A[p]]
    P=[(p,q) for p,q in itertools.combinations(I,2) if not(R[p]>>q&1 or R[q]>>p&1) and R[p]&R[q] and R[p]&~R[q] and R[q]&~R[p]]
    return R,A,P

def step(E,n,p,q,ground=True,st=None):
    R,A,_=st or state(E,n)
    D=R[p]|R[q]
    F=E|{(x,n) for x in A[p]|A[q]}|{(n,y) for y in range(n) if D>>y&1}
    if ground: F|={(n,p),(n,q)}
    return F

def controls():
    rows=[]
    accepted={'transition_weak': {'P1','P2','B1','N3','N4','N5','N7','N10','N11'},
              'transition_strong': {'P1','P2','B1','N4','N5','N7','N10','N11'},
              'strengthened': {'P1','P2'}}
    for key,title,E,N,H,M,r,opts,expected in ctl.cases():
        row={'key':key,'title':title,'before':sorted(E),'nodes':N,'r':r,'variants':{}}
        for variant,F in [('min',H),('ground',H|{(r,ctl.p),(r,ctl.q)})]:
            result=ctl.check(E,N,F,M,r,**opts)
            for predicate,yes in accepted.items():
                assert result[predicate] == (key in yes), (key,variant,predicate)
            result['ground_edges_present']={(r,ctl.p),(r,ctl.q)} <= F
            row['variants'][variant]={'edges':sorted(F),**result}
        rows.append(row)
    return rows

def trajectory(E,n,rng):
    start=n; history=[]; used=set(); reuse=0
    while True:
        st=state(E,n); P=st[2]
        if not P: break
        p,q=rng.choice(P)
        reuse+=bool({p,q}&used); used|={p,q}
        history.append([p,q]); E=step(E,n,p,q,st=st); n+=1
        if len(history)>start: break
    return history,reuse

def search(seed,tries):
    rng=random.Random(seed); best=[]; maxlen=0; reuse=0
    for trial in range(tries):
        n=rng.randint(7,16); density=rng.uniform(.12,.5)
        E={(a,b) for a,b in itertools.combinations(range(n),2) if rng.random()<density}
        hist,r=trajectory(E,n,rng)
        for it in range(30):
            F=E.copy(); F.symmetric_difference_update({tuple(sorted(rng.sample(range(n),2)))})
            h,r=trajectory(F,n,rng)
            reuse+=r
            if len(h)>=len(hist): E,hist=F,h
        if len(hist)>maxlen:
            maxlen=len(hist); best.append({'n':n,'edges':sorted(E),'chain':hist})
            print('best',n,len(hist),'reuse',reuse,flush=True)
        if len(hist)>n: break
    return {'seed':seed,'tries':tries,'candidate_trajectories':tries*31,'max_length':maxlen,'pole_reuse_events':reuse,'records':best}

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--tries',type=int,default=100); args=parser.parse_args()
    for row in controls():
        print(row['key'],[(k,[v[x] for x in ['transition_weak','transition_strong','strengthened']], [f for f,b in v['flags'].items() if not b]) for k,v in row['variants'].items()])
    print(json.dumps(search(20261013,args.tries)))
