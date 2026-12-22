---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
F == [s \in SUBSET {1} |-> s]
G(k) == [s \in SUBSET {1} |-> k]
R[n \in 0..2] == IF n = 0 THEN 1 ELSE 2 * R[n - 1]
S == {s \in SUBSET {1, 2} : s # {}}
Init == x = R /\ y = 1 \div 0
Next == UNCHANGED x
Inv == TRUE
====
