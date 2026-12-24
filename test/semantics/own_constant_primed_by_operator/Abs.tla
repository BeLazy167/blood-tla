---- MODULE Abs ----
EXTENDS Integers, TLC
VARIABLE a
G(p) == p'
Step == a' = 1 /\ 1 \in DOMAIN (G(a) :> 1)
Spec == a = 0 /\ [][Step]_a /\ WF_a(Step)
====
