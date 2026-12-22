---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE f
Init == f \in [{"u", "v", "w"} -> 0..4]
Next == \E k \in DOMAIN f : f[k] > 0 /\ f' = [f EXCEPT ![k] = @ - 1]
Spec == Init /\ [][Next]_f /\ WF_f(Next)
P == <>(f = [k \in {"u", "v", "w"} |-> 0])
I == f["u"] + f["v"] < 8
====
