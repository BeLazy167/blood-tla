---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
Init == a = 0
Next == a' = 1 - a
Q == a = K
B == [][Next]_a
S == Q /\ B /\ WF_a(Next)
====
