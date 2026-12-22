---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE F(_), H(_)
F(n) == IF n = 0 THEN 0 ELSE 1 + H(n - 1)
H(n) == IF n = 0 THEN 0 ELSE 1 + F(n - 1)
G(n) == n * 10
Gf == [n \in 0..5 |-> n * 10]
C1 == 1
Init == x = 0
Next == UNCHANGED x
Inv == H(3) = 21
====
