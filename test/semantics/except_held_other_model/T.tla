---- MODULE T ----
\* A function on model values stays as it is when the argument is another one, also when generated code holds it.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ x' = IF n = 0 THEN (A_t :> 1) ELSE IF n = 2 THEN [x EXCEPT ![m1] = 7] ELSE x
====
