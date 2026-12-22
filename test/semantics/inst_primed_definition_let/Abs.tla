---- MODULE Abs ----
EXTENDS Integers
VARIABLES a, b
Foo == a
P == [](ENABLED (b < 5 /\ a' = 1 /\ LET z == Foo IN z' = 1))
Q == [](~ENABLED (b < 5 /\ a' = 0 /\ LET z == Foo IN z' = 1))
====
