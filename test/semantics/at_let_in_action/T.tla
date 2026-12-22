---- MODULE T ----
EXTENDS Integers
VARIABLES f, r
Init == f = [i \in 1..2 |-> i] /\ r = 0
Put(h(_)) == \E i \in 1..2 : f' = [f EXCEPT ![i] = (h(1) + @) % 5] /\ r' = f[i]
Next == LET up(k) == f[1] + k IN Put(up)
Inv == f[1] + f[2] # 7
====
