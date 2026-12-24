---- MODULE Low ----
EXTENDS Integers
VARIABLE c
Step == (c = 1 /\ c' = 0) \/ (c = 0 /\ UNCHANGED c)
====
