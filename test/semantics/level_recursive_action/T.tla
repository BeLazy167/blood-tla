---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE A(_), B(_)
A(n) == IF n = 0 THEN x = 1 ELSE B(n - 1)
B(n) == IF n = 0 THEN TRUE ELSE A(n - 1)
P == A(0)
C == B(1)
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == C
====
