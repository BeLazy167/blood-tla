---- MODULE T ----
EXTENDS Integers
VARIABLES r, x
RECURSIVE R(_, _, _)
R(Op(_), a, n) == IF n = 0 THEN Op(0) ELSE R(LAMBDA z : z + a, a + 10, n - 1)
Init == r = 0 /\ x = 0
Next == x' = (x + 1) % 4 /\ r' = R(LAMBDA z : z, x, x)
Inv == r # 22
====
