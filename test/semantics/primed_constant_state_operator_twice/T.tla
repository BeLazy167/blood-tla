---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
St(a) == a = x
I(G(_)) == INSTANCE Part WITH Op <- G, v <- x
Go(a) == a
Init == x = 0
Next == I(Go)!A /\ I(Go)!B
Inv == x < 1
====
