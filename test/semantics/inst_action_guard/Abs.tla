---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Go == ENABLED (a' = a + 1 /\ a < 1)
====
