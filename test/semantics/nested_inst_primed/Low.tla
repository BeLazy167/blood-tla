---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Val == c
Step == (c = 1 /\ c' = 0) \/ (c = 0 /\ (c + 1)' = 2) \/ UNCHANGED c
====
