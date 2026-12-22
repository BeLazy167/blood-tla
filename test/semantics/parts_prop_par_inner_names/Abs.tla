---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
Init == a = 0
Next == a' = 1 - a
Q == a = K
B == [][Next]_a
J == [](a \in 0..1)
P == Q /\ B /\ J /\ WF_a(Next)
====
