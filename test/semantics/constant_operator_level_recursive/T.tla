---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANTS F(_), F2(_, _)
RECURSIVE G(_)
G(a) == IF a = 1 THEN (F(a))' ELSE G(a)
Id(a) == a
Id2(a, b) == a
Init == x = 0
Next == UNCHANGED x
Bad == G(x)
Inv == TRUE
====
