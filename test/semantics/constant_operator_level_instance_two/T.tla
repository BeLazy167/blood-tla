---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Id(a) == a
Id2(a, b) == a
I == INSTANCE Cl WITH F <- Id, F2 <- Id2
Init == x = 0
Next == UNCHANGED x
Bad == I!G(x')
Inv == TRUE
====
