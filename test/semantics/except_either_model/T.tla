---- MODULE T ----
\* An argument that is a field in one step and a model value in another, for a record that generated code does not hold.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = [a |-> 1, b |-> 2] /\ n = 0
Next == n < 5 /\ n' = n + 1 /\ x' = [x EXCEPT ![IF n < 3 THEN "a" ELSE m1] = n]
====
