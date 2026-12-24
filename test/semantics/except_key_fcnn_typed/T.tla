---- MODULE T ----
EXTENDS Integers, Sequences, TLC
CONSTANTS m1, A_t
VARIABLE x
Init == x = 0
Next == x' = IF [[i \in {1} |-> i] EXCEPT ![A_t] = 7] = [i \in {1} |-> i] THEN 1 ELSE 2
====
