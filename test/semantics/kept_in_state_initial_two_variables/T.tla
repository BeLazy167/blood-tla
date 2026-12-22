---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == LET a == x IN x \in {1, 2} /\ ENABLED (a = 2 /\ x' = 5) /\ y \in {a, 7}
Next == UNCHANGED <<x, y>>
Inv == y # 7
====
