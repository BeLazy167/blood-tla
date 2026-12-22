---- MODULE Abs ----
EXTENDS Integers
VARIABLES x, z
Can(p) == ENABLED (x' = 1 /\ p' = 2)
====
