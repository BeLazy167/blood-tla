---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<SUBSET {s \in SUBSET {1, 2} : s # {}}, {s \in SUBSET {1} : TRUE} \X {7}>>)
====
