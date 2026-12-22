---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH v <- x
M == INSTANCE Mid
Un(a) == UNCHANGED a
Init == x = 0
Next == LET IL == INSTANCE Part WITH v <- x q == IL!vs IN UNCHANGED q
Inv == x = 0
====
