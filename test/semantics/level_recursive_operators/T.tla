---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE A(_), B(_)
A(n) == IF n = 0 THEN x ELSE B(n - 1)
B(n) == IF n = 0 THEN 0 ELSE A(n - 1)
C == B(1)
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == A(0) = x /\ C = 1
====
