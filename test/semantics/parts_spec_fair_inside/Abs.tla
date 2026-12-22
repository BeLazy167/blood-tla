---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Init == a = 0
Next == a' = 1 - a
F(p) == p => WF_a(Next)
S == Init /\ [][Next]_a /\ F(TRUE)
====
