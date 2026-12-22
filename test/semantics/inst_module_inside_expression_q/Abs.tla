---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
---- MODULE In ----
VARIABLE c
N == c' = 1 /\ a' = 1
P == [](ENABLED N)
Q == [](~ENABLED N)
R == []<>(ENABLED (a' = 1 - a /\ c' = a'))
F == WF_<<a, c>>(N)
====
L == INSTANCE In WITH c <- 1 - a
P == L!Q
====
