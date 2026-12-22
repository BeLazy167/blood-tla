---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH c <- 1, v <- x
Init == x = 0
Next == x' = (x + 1) % 4
R == 7
R1(a) == 7
Inv == x < 9
V == I!P
W == I!Use
J(k) == INSTANCE Part WITH c <- k, v <- x
K == I!Sh(1) = 7
====
