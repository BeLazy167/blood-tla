---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANTS F(_), F2(_, _)
G(O(_), a) == (O(a))'
Id(a) == a
Id2(a, b) == a
Init == x = 0
Next == UNCHANGED x
Bad == G(F, x')
Inv == TRUE
====
