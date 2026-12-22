---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Init == a = 0
Next == a' = 1 - a
R(p) == a = p
S == R(0) /\ [][Next]_a /\ WF_a(Next)
====
