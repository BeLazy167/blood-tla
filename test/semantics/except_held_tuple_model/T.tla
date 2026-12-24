---- MODULE T ----
\* A tuple refuses it as well.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ x' = IF n = 0 THEN <<3, 4>> ELSE IF n = 2 THEN [x EXCEPT ![m1] = 7] ELSE x
====
