---- MODULE Abs ----
EXTENDS Integers
VARIABLE f
N(i) == f' = [f EXCEPT ![i] = 1 - @]
w == f
P == \A i \in 1..2 : WF_w(N(i))
====
