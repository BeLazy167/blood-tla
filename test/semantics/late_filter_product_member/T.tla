---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == <<0, 1>> \in {p \in (0..1) \X {1} : p[1] = 0 \/ 1 \div 0 = 0}
====
