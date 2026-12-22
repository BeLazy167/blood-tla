---- MODULE Abs ----
EXTENDS Integers
CONSTANT K
VARIABLE a
Q == K = 1
Init == a = 0
Next == a' = 1 - a
S == Q /\ Init /\ [][Next]_a
====
