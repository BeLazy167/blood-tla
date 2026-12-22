---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Init == a = 0
Next == a' = (a + 1) % 2
Spec == Init /\ [][Next]_a /\ WF_a(Next)
SSpec == Init /\ [][Next]_a /\ SF_a(Next)
Fair == SF_a(Next)
====
