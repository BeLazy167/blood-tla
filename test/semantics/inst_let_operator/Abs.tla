---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
P == [](LET t(q) == a + q IN ENABLED (a' = 3 /\ t(1)' = 4))
====
