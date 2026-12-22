---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES n, f
Init == n = 0 /\ f = [i \in {} |-> 0]
Next == n < 3 /\ n' = n + 1 /\ f' = f
Inv == PrintT(n) /\ n # 3
\* The spec has printed, so the ALIAS gets the next state as it was stored. EXCEPT refuses "a" for <<>>
A == [n |-> n, g |-> [f EXCEPT !["a"] = 1], h |-> [f' EXCEPT !["a"] = 1]]
====
