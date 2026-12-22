---- MODULE T ----
EXTENDS Integers
VARIABLES x, n
Init == x \in -2..3 /\ n = 0
Next == \/ n = 0 /\ x \in Nat \ {2} /\ n' = 1 /\ x' = x
        \/ n = 0 /\ x \in Int \ Nat /\ n' = 2 /\ x' = x
        \/ n = 0 /\ x \notin Nat \ {2} /\ n' = 3 /\ x' = x
====
