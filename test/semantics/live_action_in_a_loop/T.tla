---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES f, s
vars == <<f, s>>
N == 1..14
Init == f = [i \in N |-> 0] /\ s = N
Move(i) == /\ f[i] < 1 /\ Cardinality(s) > 11
           /\ f' = [f EXCEPT ![i] = @ + 1]
           /\ s' = s \ {i}
           /\ \A j \in N : \A k \in N : j # k => f[j] + f[k] < 5
Next == \E i \in s : Move(i)
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
P == <>(Cardinality(s) = 11)
Q == [][Cardinality(s') < Cardinality(s)]_s
====
