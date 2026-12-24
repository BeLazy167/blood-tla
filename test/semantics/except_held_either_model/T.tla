---- MODULE T ----
\* The same with an argument that is a field in one step and a model value in the next.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == n < 5 /\ n' = n + 1 /\ x' = IF n = 0 THEN [a |-> 1, b |-> 2] ELSE [x EXCEPT ![IF n < 3 THEN "a" ELSE m1] = n]
====
