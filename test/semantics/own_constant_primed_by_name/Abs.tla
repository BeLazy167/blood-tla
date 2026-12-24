---- MODULE Abs ----
EXTENDS Integers, TLC
VARIABLE a
H(q) == 1 \in DOMAIN (q' :> 1)
Step == a' = 1 /\ H(a)
Spec == a = 0 /\ [][Step]_a /\ WF_a(Step)
====
