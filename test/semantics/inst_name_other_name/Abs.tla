---- MODULE Abs ----
EXTENDS Integers
VARIABLES x, z
Can(p) == ENABLED (z' = 1 /\ p' = 2)
====
