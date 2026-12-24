---- MODULE M ----
EXTENDS Integers
VARIABLE c
One(a) == a + c
App(F(_), a) == F(a) + F(c)
Self(a) == App(One, a) + c
====
