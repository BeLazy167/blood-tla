---- MODULE Abs ----
EXTENDS Integers
VARIABLES x, z
Can(p) == ENABLED (p' = 2 /\ x' = 1)
====
