---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES x, y
RECURSIVE F(_, _)
Big == CHOOSE k \in 0..1 : \E a \in 1..50, b \in 1..50, c \in 1..150 : (a + b + c + x) % 2 = k
H(n) == {k \in 0..5 : k = n}
F(n, z) == IF n <= 0 THEN z + 10 ELSE IF n >= 2 /\ z >= 1 THEN F(n - 1, 1..Cardinality(H(n))) ELSE F(n - 1, z)
Init == x = 0 /\ y \in 0..2
Next ==
  /\ Big >= 0
  /\ ( \/ (x >= 1 /\ x <= 4 /\ y >= 1 /\ x' = x + F(x, y) /\ y' = 0)
       \/ (x >= 1 /\ x < 3 /\ y <= 1 /\ x' = x + 1 + F(x, y) - 10 /\ y' = 0)
       \/ (x = 0 /\ y = 0 /\ x' = 1 /\ y' = 0) )
Inv == (x >= 1 => F(x, y) >= 0) /\ x \in 0..1
====
