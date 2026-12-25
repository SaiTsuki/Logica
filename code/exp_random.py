"""Один шаг графового разрешения на случайных парах незаменимых полюсов: что происходит с p, q, Ind и свидетелями."""
import random
from graphcore import ind, resolve, wcount

random.seed(1)
bad_ind=bad_w=fail=tot=0; ex=None
for _ in range(20000):
    n=random.randint(4,8); N=list(range(n))
    E={(a,b) for a in N for b in N if a!=b and random.random()<0.25}
    I=ind(E,N)
    if len(I)<2: continue
    p,q=random.sample(sorted(I),2)
    # свидетели с концом в p или q нельзя обойти без самих полюсов; по определению они исключены
    E2,N2,r=resolve(E,N,p,q); tot+=1
    I2=ind(E2,N2)
    if p in I2 or q in I2: fail+=1; ex=ex or (E,p,q,E2)
    if len(I2)>len(I): bad_ind+=1
    if wcount(E2,N2)>wcount(E,N): bad_w+=1
print("trials",tot,"p or q still indispensable:",fail,"| |Ind| grew:",bad_ind,"| total witnesses grew:",bad_w)
print(ex)
