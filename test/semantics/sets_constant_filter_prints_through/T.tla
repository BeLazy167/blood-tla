---- MODULE T ----
\* The filter stands behind an operator, a LET and another set.
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
F(k) == {n \in Int : PrintT(<<n, k>>) /\ n < k}
Inv == LET G == F(5) IN x \in G /\ y \in F(7) \cup {9}
Next == (x' = x /\ y' = 1 - y) \/ (x' = 1 - x /\ y' = y)
====
