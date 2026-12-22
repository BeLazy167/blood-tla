---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
St(a) == a = x
Pr(a) == a'
I(z) == INSTANCE Part WITH c <- x, v <- x
Inv == TRUE
====
