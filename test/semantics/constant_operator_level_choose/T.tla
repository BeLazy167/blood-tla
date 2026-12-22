---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANTS F(_), F2(_, _)
G(a) == CHOOSE q \in {1} : F(a)
Id(a) == a
Id2(a, b) == a
Init == x = 0
Next == UNCHANGED x
Bad == G([](x = 0))
Inv == TRUE
====
