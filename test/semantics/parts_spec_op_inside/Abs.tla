---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Init == a = 0
Next == a' = 1 - a
R(p) == (a = p) /\ [][Next]_a
S == R(0)
====
