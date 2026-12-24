---- MODULE M ----
EXTENDS Naturals
VARIABLE w, x
Step(a) == x < 3 /\ x' = x + a + (w[1] - w[1])
====
