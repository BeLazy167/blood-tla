---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = (CHOOSE v \in {3, 1, 2} : TRUE) /\ y' = (CHOOSE s \in SUBSET {1, 2} : s # {})
Inv == x = 0 \/ PrintT(<<"chosen", x, y>>)
====
