---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Q == a = 0
W == a = 1
N == a' = 1 - a
P == \A i \in {0} : (a = i) ~> Q
====
