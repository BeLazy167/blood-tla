---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
Foo == a
P == []<>(ENABLED (Foo' = 1))
====
