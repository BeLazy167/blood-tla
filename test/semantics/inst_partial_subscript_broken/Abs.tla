---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Init == a = 0 /\ b = 0
Both == a' = 1 /\ b' = 0
A1 == a' = 1 - a /\ UNCHANGED b
B1 == b' = 1 - b /\ UNCHANGED a
w == <<a, b>>
P == WF_a(A1) /\ WF_b(B1)
====
