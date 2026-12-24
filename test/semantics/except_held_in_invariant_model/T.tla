---- MODULE T ----
\* The same in an invariant, which reads the variable of a state that is known.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ x' = IF n = 0 THEN [a |-> 1] ELSE x
Inv == n < 2 \/ [x EXCEPT ![m1] = 7] # 5
====
