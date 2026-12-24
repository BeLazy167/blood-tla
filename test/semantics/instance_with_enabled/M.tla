---- MODULE M ----
EXTENDS Naturals
VARIABLE v, w
Inner == ENABLED (v = 1 /\ v' = 2 /\ w = 1)
Step == v = 0 /\ v' = w + w
====
