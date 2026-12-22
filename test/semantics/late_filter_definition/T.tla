---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == {s \in SUBSET {1} : s = {} \/ 1 \div 0 = 0}
Init == x = 0
Next == UNCHANGED x
Inv == {} \in S
====
