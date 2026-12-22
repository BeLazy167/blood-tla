---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
Init == a = 0
Next == a' = 1 - a
S == a = K /\ [][Next]_a /\ WF_a(Next)
====
