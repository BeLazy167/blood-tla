---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == [](ENABLED (a' = 1 /\ LET z == Foo IN z' = 1))
Q == [](~ENABLED (a' = 0 /\ LET z == Foo IN z' = 1))
====
