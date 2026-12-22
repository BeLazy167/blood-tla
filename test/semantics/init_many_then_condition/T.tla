---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES f, g
Ok == \A i \in 1..3 : f[i] = 0 => g[i] \in {0, 1}
Init == f \in [1..3 -> 0..3] /\ g \in [1..3 -> 0..3] /\ Ok
Next == \E i \in 1..3 : f[i] > 0 /\ f' = [f EXCEPT ![i] = 0] /\ g' = [g EXCEPT ![i] = 0]
Inv == Ok
====
