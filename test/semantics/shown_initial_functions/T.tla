---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [s \in SUBSET {1} |-> s]
G(k) == [s \in SUBSET {1} |-> k]
R[n \in 0..2] == IF n = 0 THEN 1 ELSE 2 * R[n - 1]
S == {s \in SUBSET {1, 2} : s # {}}
Init == x = [{1} -> {2, 3}]
Next == UNCHANGED x
Inv == x = <<>>
====
