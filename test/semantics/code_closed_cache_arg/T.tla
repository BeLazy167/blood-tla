---- MODULE T ----
EXTENDS Integers
VARIABLE x
F(k) == LET s == {j \in 1..3 : j # k} IN x \in s
Init == x = 1
Next == (F(1) /\ x' = 2) \/ (F(2) /\ x' = 3)
====
