---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == {} \in {t \in {s \in SUBSET {1} : s = {} \/ 1 \div 0 = 0} : TRUE}
====
