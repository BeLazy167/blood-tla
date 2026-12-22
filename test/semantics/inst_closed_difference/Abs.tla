---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ ({0, 1} \ {a})' = {0}))
Q == [](~ENABLED (a' = 0 /\ ({0, 1} \ {a})' = {0}))
====
