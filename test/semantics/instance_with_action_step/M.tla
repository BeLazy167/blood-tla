---- MODULE M ----
EXTENDS Naturals
VARIABLE v, u
CONSTANT w
I == v \in {w, w + 1}
Act == u > 0 /\ v' = u + u
====
