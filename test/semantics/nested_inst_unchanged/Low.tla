---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Init == (c = 0) \/ (c = 1)
N == (c = 1 /\ c' = 0) \/ (c = 1 /\ UNCHANGED c)
M == (c = 0 /\ c' = 0) \/ (c = 1 /\ c' = 0) \/ (c = 1 /\ UNCHANGED c)
Next == N \/ M
====
