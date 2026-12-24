---- MODULE T ----
\* The record that is refused stands inside another one.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ x' = IF n = 0 THEN [a |-> [c |-> 1]] ELSE IF n = 1 THEN [x EXCEPT !.a[m1] = 7] ELSE x
====
