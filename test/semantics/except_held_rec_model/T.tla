---- MODULE T ----
\* The variable is a number at first, so generated code holds its values. TLC refuses a model value as the argument of a record.
EXTENDS Integers, TLC
CONSTANTS m1, A_t
VARIABLES x, n
Init == x = 0 /\ n = 0
Next == n < 4 /\ n' = n + 1 /\ x' = IF n = 0 THEN [a |-> 1] ELSE IF n = 2 THEN [x EXCEPT ![m1] = 7] ELSE x
====
