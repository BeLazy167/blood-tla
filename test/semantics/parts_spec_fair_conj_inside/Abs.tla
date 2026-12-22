---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Init == a = 0
Next == a' = 1 - a
F(p) == WF_a(Next) /\ []<>(a = p)
S == Init /\ [][Next]_a /\ F(1)
====
