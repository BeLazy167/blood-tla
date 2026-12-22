---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
CONSTANT F(_)
VARIABLE x
G(a) == (F(a))'
Bad == G(x')
Id(a) == a
Init == x = 0
Next == UNCHANGED x
====
