---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == ((-2147483647 - 1) \div (-1)) = -2147483648
====
