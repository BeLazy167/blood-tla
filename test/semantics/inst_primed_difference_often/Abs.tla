---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
N == []<>(ENABLED (b < 5 /\ a' = 1 /\ ({0, 1} \ {a})' = {0}))
====
