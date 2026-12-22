---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLES n, m, x, s, q, h
V == <<Cardinality({p \in P : s[p] > 0}), n>>
Init == n = 0 /\ m = 0 /\ x = none /\ s = [p \in P |-> 0] /\ q = <<>> /\ h = 0
Next == \E p \in P : n < 3 /\ n' = n + 1 /\ m' \in {m, 1} /\ x' = p /\ s' = [s EXCEPT ![p] = n] /\ q' = (IF Len(q) < 2 THEN Append(q, p) ELSE Tail(q)) /\ h' = (IF n = 1 THEN <<h>> ELSE {p})
====
