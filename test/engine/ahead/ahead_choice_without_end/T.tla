---- MODULE T ----
\* A disjunction that holds itself twice. The first violation ends the run before TLC gets to the second one.
EXTENDS Naturals
VARIABLE x
RECURSIVE A(_)
A(n) == (x = 0 /\ x' = 0) \/ A(n + 1) \/ A(n + 1)
Init == x = 0
Next == A(0)
Inv == x # 0
====
