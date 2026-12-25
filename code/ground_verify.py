"""Независимая перепроверка цепочек с основанием: воспроизведение цепочки по исходным определениям,
точная длина цепочки полным перебором, исчерпывающий перебор малых DAG. Только стандартная библиотека."""
import json,itertools,argparse
from functools import lru_cache
from ground_search import ctl, closure,state,step,controls,search

def exact(E,n,ground=True):
    @lru_cache(None)
    def visit(edges,n):
        F=set(edges); st=state(F,n)
        if not st[2]: return 0,()
        best=(0,())
        for p,q in st[2]:
            H=step(F,n,p,q,ground,st)
            length,seq=visit(tuple(sorted(H)),n+1)
            if length+1>best[0]: best=(length+1,((p,q),)+seq)
        return best
    result=visit(tuple(sorted(E)),n)
    return {'length':result[0],'chain':result[1],'states':visit.cache_info().currsize}

def replay(E,n,chain):
    initial=n; used=set(); rows=[]
    for p,q in chain:
        N=list(range(n)); R=ctl.reach(E,N)
        I={s for s in N if ctl.W(E,N,s)}
        assert p in I and q in I
        assert q not in R[p] and p not in R[q] and R[p]&R[q] and R[p]-R[q] and R[q]-R[p]
        st=state(E,n); assert (min(p,q),max(p,q)) in st[2]
        H,M,r=ctl.resolve(E,N,p,q); H|={(r,p),(r,q)}
        assert H==step(E,n,p,q)
        R2=ctl.reach(H,M)
        assert all(v not in R2[v] for v in M)
        assert not ctl.W(H,M,p) and not ctl.W(H,M,q)
        I2={s for s in M if ctl.W(H,M,s)}
        rows.append({'pair':[p,q],'r':r,'ind_before':sorted(I),'ind_after':sorted(I2),
                     'reused':sorted({p,q}&used),'old_reach_gain':sum(len((R2[s]-R[s])&set(range(initial))) for s in range(initial))})
        used|={p,q}; E=H; n+=1
    return rows

def exhaustive(n=6):
    edges=list(itertools.combinations(range(n),2)); count=0; graphs=0; maxlen={'ground':0,'min':0}
    for mask in range(1<<len(edges)):
        E={edge for j,edge in enumerate(edges) if mask>>j&1}; st=state(E,n)
        if not st[2]: continue
        graphs+=1; count+=len(st[2])
        # Каждая необходимая пара сверяется с исходными (неоптимизированными) определениями.
        for p,q in st[2]: replay(E,n,[(p,q)])
        for ground in (True,False):
            name='ground' if ground else 'min'
            maxlen[name]=max(maxlen[name],exact(E,n,ground)['length'])
    return {'ordered_DAGs':1<<len(edges),'graphs_with_necessary_pairs':graphs,'necessary_pairs':count,
            'max_length':maxlen['ground'],'max_length_min':maxlen['min']}

def examples():
    # Рост Ind: граф с двумя добавленными частными листьями (старые входы уже обходят эти листья);
    # застой охвата старых вершин: малый граф
    E={(0,1),(0,2),(0,6),(0,7),(1,2),(2,6),(2,7),
       (3,4),(3,5),(3,8),(3,7),(4,5),(5,8),(5,7),
       (1,9),(0,9),(4,10),(3,10)}
    small={(0,1),(0,2),(1,3),(1,5),(2,4),(2,5)}
    result={}
    for name,F,n,ch in [('ind_growth',E,11,[(2,5),(1,4)]),('old_reach_stagnates',small,6,[(1,2)])]:
        result[name]={'n':n,'edges':sorted(F),'replay':replay(F,n,ch),'exact_ground':exact(F,n)}
    E13={(0,3),(0,5),(0,7),(0,8),(0,9),(1,2),(1,4),(1,6),(1,10),(1,11),(1,12),(2,5),(2,9),(2,11),(3,4),(4,9),(5,8),(5,10),(5,11),(5,12),(6,8),(6,12),(7,9),(7,11),(8,10),(8,12),(9,10),(10,11)}
    result['13_vertex']={'n':13,'edges':sorted(E13),'exact_ground':exact(E13,13),'exact_min':exact(E13,13,False)}
    return result

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--exhaustive-n',type=int,default=6)
    parser.add_argument('--tries',type=int,default=100)
    args=parser.parse_args()
    if args.exhaustive_n != 6:
        print(exhaustive(args.exhaustive_n)); return
    saved=search(20261013,args.tries)
    verified=[]
    for rec in saved['records']:
        E=set(map(tuple,rec['edges'])); n=rec['n']
        best=exact(E,n)
        verified.append({**rec,'replay':replay(E,n,rec['chain']),'exact_ground':best,
                         'exact_replay':replay(E,n,best['chain'])})
    out={'exhaustive':exhaustive(),'search_records':verified,'examples':examples()}
    print(json.dumps(out['exhaustive']))
    for rec in verified: print('search record',rec['n'],rec['exact_ground'])
    for k,v in out['examples'].items(): print(k,v)

if __name__=='__main__': main()
