---- MODULE Pm ----
EXTENDS TLC, Naturals
VARIABLE v
P == PrintT(<<v>>)
Q == v + v
====
