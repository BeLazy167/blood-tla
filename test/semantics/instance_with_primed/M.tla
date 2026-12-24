---- MODULE M ----
EXTENDS Naturals
VARIABLE v
Check == v # v' /\ v' = v + 1
====
